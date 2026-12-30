"""Synthetic selection records for temporary tests only. No review or approval."""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from contribution_policy import checkpoint

FAMILIES = ('A_system_overview', 'B_method_comparison', 'C_problem_solution', 'D_capability_expansion')
CORE = {
    'Core Contribution': 'The example retains the selected records and separates them from the other candidates.',
    'Main Visual Question': 'Which input objects reach the receiver and which are left behind?',
    'Required Visual Relationships': 'Trace the same objects through selection into the smaller output.',
    'Required Evidence': 'Synthetic example, input and output lists, no throughput measurements.',
    'Selection rationale': 'Retained identity matters more than the flow direction. A speed claim lacks measurements.',
}
COMPARISONS = (
    ('Follow retained identities from source to output', 'The example supports the receiver path',
     'The source could eclipse selection', 'Show interfaces together at the cost of less direct comparison'),
    ('Align the two candidate sets', 'No measured baseline for competing routes',
     'A repeated route risks implying a second method', 'Side by side sets help tracking but repeat setup'),
    ('Locate the excluded objects', 'Only an example, no failure rate',
     'A failure icon could imply incorrect output', 'Focuses exceptions but obscures successful transfer'),
    ('Reuse one filter for each case', 'Only one task is supplied',
     'Repeated inputs may dominate', 'Could expose reuse but a second use case would be invented'),
)


def record(visual):
    return dict(priority='lead', reference='Initial candidates in the synthetic example',
                problem='Selected objects need to remain identifiable at the output',
                change='Retain the indicated records and separate them from the others',
                effect='The receiver retains the selected records in this example',
                reason='The reader needs to identify which objects survived',
                evidence=[dict(kind='example', scope='case', source='Synthetic example, input and output',
                               limits='This example does not establish a speed difference')], visual=visual)


def design_text(fw=None):
    lines = ['## Framework Selection Analysis', '### Core message']
    lines += [f'- {k} — {v}' for k, v in CORE.items()]
    lines += ['### Framework choice', '| Candidate | Focus | Evidence | Cost | Decision |', '|---|---|---|---|---|']
    for name, row in zip(FAMILIES, COMPARISONS):
        lines.append('| ' + ' | '.join([name, *(row if fw else ['']*4)]) + ' |')
    if fw:
        lines += [f"- Selected Framework — {fw['category']} / {fw['variant']} — track retained inputs to the output",
                  '- Closest Alternative — the repeated path suggests a second competing method',
                  '- Layout Adaptation — place the compared sets close to the transfer point',
                  '- Panel Mapping — source at a, transfer at b, scope at c, comparisons at d']
    return '\n'.join(lines + ['## Panel plan', 'Trace the input objects to the receiver.'])


def bind(path, run, visual=None):
    design = path.parent/'design.md'
    run['design_path'] = design.name
    fw = run['framework']
    if visual is not None:
        run['drawing']['contributions'] = {'retain': record({})}
        run['framework'] = dict(category=None, variant=None, scheme_paths=[], reference_paths=[],
                                selection_sha256=None, basis_sha256=None)
        design.write_text(design_text(), encoding='utf-8')
        path.write_text(json.dumps(run), encoding='utf-8')
        fw.update(checkpoint(path, 'selection'))
        run['framework'] = fw
    design.write_text(design_text(fw), encoding='utf-8')
    path.write_text(json.dumps(run), encoding='utf-8')
    fw.update(checkpoint(path, 'framework'))
    if visual is not None:
        run['drawing']['contributions']['retain']['visual'] = visual
        path.write_text(json.dumps(run), encoding='utf-8')
