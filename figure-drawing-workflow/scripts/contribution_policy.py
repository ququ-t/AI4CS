"""Bind paper selection before framework choice. Never infer scientific merit from a score."""
import argparse
import hashlib
import json
from pathlib import Path
import re
from zipfile import BadZipFile
from xml.etree.ElementTree import ParseError

from text_policy import substantive, normalized
from workflow_common import inspect_pptx, load_run, replace_run, resolve_path, sha256


ANALYSIS = ('Core Contribution', 'Main Visual Question', 'Required Visual Relationships',
            'Required Evidence', 'Selection rationale')
CHOICE = ('Selected Framework', 'Closest Alternative', 'Layout Adaptation', 'Panel Mapping')
SCOPE = {'structure': 'design', 'proof': 'conditional', 'example': 'case',
         'controlled': 'local', 'end_to_end': 'system', 'observation': 'observed',
         'motivation': 'hypothesis'}
# Old init_run.py filled in instructions as if they were answers.
STUBS = ('one sentence that the reader', 'one question for the complete figure',
         'for each claim, identify a reader', 'manuscript locators, conditions, results',
         'family, variant and manuscript', 'specific relation, evidence or reading',
         'reading order, area by complexity', 'map work ids to visual regions')


def filled(value):
    if not substantive(value):
        return False
    v = normalized(value).strip(' .。')
    return (any(ch.isalnum() for ch in v) and not v.startswith(STUBS)
            and not re.search(r'__\w+__|^(?:todo|tbd|待填|待补|占位|<.*>)', v)
            and v not in {'null', 'unknown', 'true', 'false', '待定', '略', '同上', '适合',
                          '该框架适合本文', '结构清晰', '视觉效果较好', 'placeholder', '本文方法是什么'})


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                     allow_nan=False).encode('utf-8')).hexdigest()


def answers(section, keys, required=True):
    result = {}
    for name in keys:
        matches = re.findall(r'(?m)^-\s*' + re.escape(name) + r'[ \t]*—[ \t]*(.*)$', section)
        if required and (len(matches) != 1 or not filled(matches[0])):
            raise ValueError(f'design.md: supply one actual answer for "{name} —"')
        if matches and any(s.strip() for s in matches):
            result[name] = matches[0].strip()
    if required and any(re.fullmatch(r'[a-z0-9]|[-_]+', normalized(s)) for s in result.values()):
        raise ValueError('design.md: replace stub answers with actual decisions')
    if required and len({normalized(s) for s in result.values()}) != len(keys):
        raise ValueError('design.md: replace duplicated answers with the specific decisions')
    return result


def sections(run, path):
    doc = resolve_path(path, run.get('design_path')).read_text(encoding='utf-8-sig')
    if any(doc.count(h) != 1 for h in ('## Framework Selection Analysis', '### Framework choice', '## Panel plan')):
        raise ValueError('Locate or restore the three analysis, choice and panel headings in design.md')
    before, choice = doc.split('### Framework choice')
    return before.split('## Framework Selection Analysis')[-1], choice.split('## Panel plan')[0]


def selection(run, path, analysis):
    paper = run['paper']
    sources = [resolve_path(path, x) for x in [paper['draft'], *paper['supplements']]]
    if not filled(paper['id']) or any(not f.is_file() or not f.stat().st_size for f in sources):
        raise ValueError('Check paper identity, manuscript and supplements')
    core = answers(analysis, ANALYSIS)
    records = run['drawing'].get('contributions')
    if not isinstance(records, dict) or not records:
        raise ValueError('Record the selected relationships in drawing.contributions before choosing a framework')
    facts = {}
    for cid, row in records.items():
        if not filled(cid) or not isinstance(row, dict) or row.get('priority') not in ('lead', 'support'):
            raise ValueError(f'{cid}: supply a stable ID and priority lead or support')
        for key in ('reference', 'problem', 'change', 'effect', 'reason'):
            if not filled(row.get(key)):
                raise ValueError(f'{cid}: missing contribution decision {key}')
        refs = row.get('evidence')
        if not isinstance(refs, list) or not refs:
            raise ValueError(f'{cid}: locate the evidence in the paper')
        for ref in refs:
            if not isinstance(ref, dict) or not all(filled(ref.get(k)) for k in ('source', 'limits')):
                raise ValueError(f'{cid}: record actual source location and limits')
            kind = ref.get('kind')
            if kind not in SCOPE or ref.get('scope') != SCOPE[kind]:
                raise ValueError(f'{cid}: unsupported evidence attribution. Check kind and scope against the paper')
        if row['priority'] == 'lead' and all(r['kind'] == 'motivation' for r in refs):
            raise ValueError(f'{cid}: motivation alone cannot establish the main finding')
        facts[cid] = {k: v for k, v in row.items() if k != 'visual'}
    if not any(r['priority'] == 'lead' for r in facts.values()):
        raise ValueError('Identify the main claim with lead. There is no quota on supporting issues.')
    # Include the candidate table, deliberations and any continuation lines.
    return digest([paper['id'], [sha256(p) for p in sources], analysis.strip(), core, facts])


def comparisons(choice):
    rows = [s.strip().strip('|').split('|') for s in choice.splitlines() if s.strip().startswith('|')]
    if len(rows) < 3 or rows[0][0].strip() != 'Candidate':
        raise ValueError('design.md: supply the comparison table of current library families')
    return [[s.strip() for s in row] for row in rows[2:]]


def framework_basis(run, path, selected, choice):
    fw = run['framework']
    if selected != fw.get('selection_sha256'):
        raise ValueError('Missing or stale selection. Recheck paper and priorities before comparing frameworks.')
    decisions = answers(choice, CHOICE)
    rows = comparisons(choice)
    if not all(filled(fw.get(k)) for k in ('category', 'variant')) or not fw.get('scheme_paths'):
        raise ValueError('Choose framework.category, variant and scheme_paths after paper selection')
    families = set()
    for row in rows:
        if len(row) != 5 or not all(filled(v) for v in row) or row[0] in families:
            raise ValueError('Assess each active family once with specific links, costs, evidence and risks')
        families.add(row[0])
    active = fw.get('active_families', ['A_system_overview', 'B_method_comparison',
                                        'C_problem_solution', 'D_capability_expansion'])
    if (not isinstance(active, list) or not all(filled(x) for x in active)
            or set(active) != families or fw['category'] not in families):
        raise ValueError('Check all current family IDs, including the chosen one, against the active library guide')
    if not decisions['Selected Framework'].startswith(fw['category'] + ' / ' + fw['variant'] + ' — '):
        raise ValueError('Selected Framework must start with the actual category / variant — and give a reason')
    rationale = decisions['Selected Framework'].split(' — ', 1)[-1]
    if not filled(rationale):
        raise ValueError('Give the paper-specific reason for the selected framework')
    library = resolve_path(path, run['library_path'])
    if 'active_families' in fw:
        if not filled(fw.get('guide_path')) or fw['guide_path'] not in fw['scheme_paths']:
            raise ValueError('List the actual guide_path in scheme_paths for an updated family catalog')
    resources = []
    for key in ('scheme_paths', 'reference_paths'):
        if not isinstance(fw.get(key), list):
            raise ValueError('Expect an array for framework.' + key)
        for item in fw[key]:
            source = resolve_path(path, item, library=True)
            if not source.is_relative_to(library) or not source.is_file() or not source.stat().st_size:
                raise ValueError('Use a real, nonempty file in the current library for ' + key)
            resources.append([key, item, sha256(source)])
    return digest([selected, decisions, rows, choice.strip(), fw.get('guide_path'), resources])


def verify_framework(run, path):
    analysis, choice = sections(run, path)
    selected = selection(run, path, analysis)
    basis = framework_basis(run, path, selected, choice)
    if basis != run['framework'].get('basis_sha256'):
        raise ValueError('Missing or stale framework comparison. Reassess and run --stage framework')
    return {'selection_sha256': selected, 'basis_sha256': basis}


def legacy_artifact(run, path):
    for artifact in [*run['panels'], run['final']]:
        if not artifact.get('pptx_path'):
            continue
        source = resolve_path(path, artifact['pptx_path'])
        if source.suffix.lower() == '.pptx' and source.is_file():
            try:
                if inspect_pptx(source)['objects']:
                    return True
            except (OSError, ValueError, KeyError, BadZipFile, ParseError):
                continue
    return False


def checkpoint(path, stage, resume=False):
    original = sha256(Path(path).expanduser())
    run, path = load_run(path)
    fw = run['framework']
    analysis, choice = sections(run, path)
    selected = selection(run, path, analysis)
    if stage == 'selection':
        previous = fw.get('selection_sha256')
        legacy = (resume and previous is None and fw.get('basis_sha256') is None
                  and legacy_artifact(run, path))
        if resume and not (legacy or re.fullmatch('[a-f0-9]{64}', str(previous))):
            raise ValueError('Resume requires a prior selection or existing legacy work. Start with blank choice fields.')
        if not resume and (any(fw.get(k) for k in ('category', 'variant', 'scheme_paths', 'reference_paths',
                                                  'active_families', 'guide_path', 'basis_sha256'))
                           or any(r.get('visual') for r in run['drawing']['contributions'].values())
                           or answers(choice, CHOICE, False)
                           or any(any(r[1:]) for r in comparisons(choice))):
            raise ValueError('Framework choice or visual plan filled before selection. Clear choices and reassess the paper first.')
        if selected != previous or not resume:
            fw['basis_sha256'] = None
        fw['selection_sha256'] = selected
    elif stage == 'framework' and not resume:
        fw['basis_sha256'] = framework_basis(run, path, selected, choice)
    else:
        raise ValueError('Use --resume only to reassess a previous selection')
    replace_run(path, run, original)
    return {key: fw.get(key) for key in ('selection_sha256', 'basis_sha256')}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', required=True)
    parser.add_argument('--stage', choices=('selection', 'framework'), required=True)
    parser.add_argument('--resume', action='store_true')
    args = parser.parse_args()
    try:
        print(json.dumps(checkpoint(args.run, args.stage, args.resume)))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        parser.exit(1, f'{exc}\n')
