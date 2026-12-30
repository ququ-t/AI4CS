"""Four mandatory drawing rules. No approval, inferred scientific data or visual scores."""
from collections import Counter
from contribution_policy import filled
from text_policy import (caption_candidates, check_plan, density_fields, edge_text_issues,
                         editable_text, module_captions, normalized, substantive, visible_characters, visible_label)
from grouping_policy import divider_candidates, layout_geometry, outcome_offsets
import hashlib
import json
import math
from pathlib import Path
import re
import unicodedata

from workflow_common import printed_fonts, inspect_pptx, is_placeholder, resolve_path, sha256, EMU_PER_PT

PANELS = ('a', 'b', 'c', 'd')
RULES = ('text', 'method', 'icons', 'performance')
# Unambiguous syntax and common rendered formula forms. A model name like
# "GPT-4" or a dimension such as "3D" alone must not require formula removal.
FORMULA = re.compile(
    r'\\(?:begin|end|frac|dfrac|tfrac|sqrt|sum|prod|int|lim|nabla|math\w*|arg\w*|'
    r'log|exp|theta|lambda|alpha|beta|sigma|cdot|times|leq|geq|partial)\b|'
    r'\$\$?[^$\n]+\$|\\[\[(]|[=＝≠≈≔≡≤≥∝∑∏∫∂∇√∞∈±⊗⊕∥]|'
    r'\b(?:arg\s*(?:max|min)|softmax|exp|log|sin|cos|max|min|loss|sqrt)\s*[\(_{]|'
    r'\b[a-zα-ω]\s*\([a-zα-ω][^()]*\)|\barg\s*(?:max|min)\b|[_^]\s*[{(]|[A-Za-zα-ω][_^][a-zA-Z0-9]|'
    r'[A-Za-zα-ω][₀-₉⁰¹²³⁴⁵⁶⁷⁸⁹]|(?<!\w)[a-zα-ω]\s*[+*/×÷−-]\s*[a-zα-ω](?!\w)', re.I)
SCOPE = re.compile(r'^(?:panel[_ -]?)?([abcd]|layout)(?:[_ .:/-]|$)', re.I)


def clean(value):
    return isinstance(value, str) and not is_placeholder(value) and value.strip().casefold() not in {
        'tbd', 'todo', 'pending', 'unknown', 'none', 'n/a', '...', '?', '待填写', '待补'}


def owner(o):
    for name in [*o['parents'], o['name']]:
        match = SCOPE.match(name)
        if match:
            return match.group(1).lower()
    return None


def split_scope(info, scope):
    buckets = {k: [] for k in (*PANELS, 'layout')}
    unknown = []
    for o in info['objects']:
        if o['hidden']:
            continue
        key = owner(o) if scope == 'final' else scope
        if key not in buckets:
            unknown.append(o['name'])
        else:
            buckets[key].append(o)
    return buckets, unknown


def extent(objects, canvas):
    if not objects:
        raise ValueError('Performance is missing. Name the enclosing group Panel_d or use d_ names.')
    width = max(o['right_pt'] for o in objects) - min(o['left_pt'] for o in objects)
    height = max(o['bottom_pt'] for o in objects) - min(o['top_pt'] for o in objects)
    if not (width > 0 and height > 0):
        raise ValueError('Performance region must have positive width and height')
    if not canvas.get('paper_width_mm'):
        raise ValueError('Verify the insertion width before checking the frozen region')
    scale = canvas['paper_width_mm'] / canvas['width_pt']
    return {'width_pt': width, 'height_pt': height, 'width_mm': width*scale,
            'height_mm': height*scale, 'area_mm2': width*height*scale*scale}


def measure_reference(path, canvas):
    info = inspect_pptx(path)
    if info['slide_count'] != 1 or info['unsupported'] or any(
            abs(info[k]-canvas[k]) > .1 for k in ('width_pt','height_pt')):
        raise ValueError('Use a measurable, single-slide baseline at the configured canvas size')
    # Reference must explicitly identify Performance even on a full-slide wireframe.
    items = [o for o in info['objects'] if owner(o) == 'd' and not o['hidden']]
    return extent(items, canvas)


def check_reference(checker, aid, perf, objects):
    canvas = checker.run['canvas']
    record = perf.get('baseline')
    errors, evidence = [], {}
    try:
        if not isinstance(record, dict):
            raise ValueError('Freeze the pre-expansion Performance region with freeze_performance.py first')
        path = checker.require_file(aid+'.performance_reference', record.get('path'))
        if not path or sha256(path) != record.get('sha256'):
            raise ValueError('Performance baseline file is missing or changed')
        base = measure_reference(path, canvas)
        if base != record.get('size') or record.get('canvas') != canvas:
            raise ValueError('Frozen dimensions or insertion scale changed. Restore the recorded reference.')
        evidence['baseline'] = base
        if objects is not None:
            actual = extent(objects, canvas)
            evidence['actual'] = actual
            # Allow only EMU conversion noise, not a visual percentage increase.
            eps = 2 / EMU_PER_PT * canvas['paper_width_mm'] / canvas['width_pt']
            for dim in ('width_mm', 'height_mm', 'area_mm2'):
                tol = eps if dim != 'area_mm2' else eps*(base['width_mm']+base['height_mm']+eps)
                if actual[dim] > base[dim]+tol:
                    errors.append('Performance expanded: '+dim)
    except Exception as exc:
        errors.append(str(exc))
    return errors, evidence


def drawable(o):
    return (not o['hidden'] and not o['text_only'] and not o['table']
            and not o.get('graphic_invisible') and not o.get('off_canvas')
            and o['right_pt'] > o['left_pt'] and o['bottom_pt'] > o['top_pt'])


def icon_checks(checker, scope, icons, buckets):
    errors = []
    if not isinstance(icons, list):
        return ['drawing.icons must list the semantic graphics'], []
    used = set()
    for icon in icons:
        if not isinstance(icon, dict) or icon.get('panel') not in PANELS:
            errors.append('Each icon needs a panel a-d')
            continue
        panel = icon['panel']
        if scope not in ('final', panel):
            continue
        if any(not clean(icon.get(k)) for k in ('object','meaning','source','license')):
            errors.append('Missing icon object name, meaning, source or license')
            continue
        if 'label' in icon:
            label = icon['label']
            if not visible_label(label):
                errors.append('Supply the visible icon label or omit label: '+icon['object'])
            elif buckets is not None and not any(
                    editable_text(o) and normalized(o['text']) == normalized(label) for o in buckets[panel]):
                errors.append('Missing editable icon label in '+panel+': '+label)
        name = icon['object']
        if (panel,name) in used:
            errors.append('Duplicate icon registration: '+name)
        used.add((panel,name))
        origin = icon.get('origin')
        if origin == 'library':
            lib = resolve_path(checker.run_path, checker.run['library_path'])
            src = resolve_path(checker.run_path, icon['source'], library=True)
            if not src.is_relative_to(lib) or not src.is_file() or not src.stat().st_size:
                errors.append('Missing local library icon: '+name)
            else:
                checker.fingerprints[scope+'.icon.'+panel+'.'+name] = {'path': str(src), 'sha256':sha256(src)}
        else:
            if origin not in ('web','native') or not clean(icon.get('library_search')):
                errors.append('Record library search and native/web fallback for '+name)
            if origin == 'web' and not re.match(r'https?://[^\s/]+/', icon['source']):
                errors.append('Missing web source URL for '+name)
        if buckets is not None:
            matches = [o for o in buckets[panel] if (name == o['name'] or name in o['parents'])
                       and o['kind'] in ('sp','pic','cxnSp') and drawable(o) and not o['text'].strip()]
            if not matches:
                errors.append('No corresponding nontext graphic for icon: '+name)
    if scope in ('b', 'final') and not any(panel == 'b' for panel, name in used):
        errors.append('Identify the semantic graphics explaining the method in drawing.icons')
    return errors, sorted(used)


def performance_checks(perf, objects):
    groups = perf.get('groups')
    if not isinstance(groups, list):
        return ['performance.groups must be a list'], {}
    errors, conditions, used = [], set(), set()
    if len(groups) not in (4,5):
        errors.append(f'Need 4–5 distinct comparable conditions, registered {len(groups)}')
    if len(groups) < 4 and not clean(perf.get('shortfall')):
        errors.append('Report verified count, manuscript location and missing comparison(s) in performance.shortfall')
    if perf.get('shortfall'):
        errors.append('Insufficient comparable evidence: '+str(perf['shortfall']))
    if objects is not None and any(o['table'] for o in objects):
        errors.append('Replace the Performance table with a readable graphical comparison')
    for i, g in enumerate(groups, 1):
        if not isinstance(g, dict) or any(not clean(g.get(k)) for k in
                ('condition','source','metric','ours_mark','baseline_mark')):
            errors.append(f'Group {i} needs a condition, manuscript locator, metric and two mark references')
            continue
        cond = ' '.join(unicodedata.normalize('NFKC', g['condition']).casefold().split())
        if cond in conditions:
            errors.append('Repeated condition: '+cond)
        conditions.add(cond)
        for ref in (g['ours_mark'], g['baseline_mark']):
            name, sep, point = ref.strip().partition('#')
            if not name or (sep and not re.fullmatch(r'(?:0|[1-9]\d*):(?:0|[1-9]\d*)',point)):
                errors.append('Invalid mark reference: '+ref)
            if ref.strip() in used:
                errors.append('Repeated data mark: '+ref)
            used.add(ref.strip())
            if objects is None:
                continue
            matches = [o for o in objects if o['name'] == name and drawable(o)]
            if len(matches) != 1:
                errors.append('Missing or ambiguous Performance mark: '+ref)
                continue
            mark = matches[0]
            if sep:
                if point not in (mark['points'] or []):
                    errors.append('Chart point missing a numeric cache entry: '+ref)
            elif mark['kind'] != 'sp' or mark['text'].strip():
                errors.append('Use separate native data shapes or chart#series:point, not labels or pictures: '+ref)
    return errors, {'conditions': sorted(conditions), 'registered':len(groups), 'distinct':len(conditions),
                    'references':sorted(used), 'shortfall':perf.get('shortfall')}


def applicable(scope, icons, local_panels=()):
    checks = ['text']
    if scope in ('b','final'):
        checks.append('method')
    if scope == 'final' or any(isinstance(i,dict) and i.get('panel')==scope for i in icons):
        checks.append('icons')
    if scope in ('d','final') or scope in local_panels:
        checks.append('performance')
    return checks


def visibility_issues(objects):
    """Refuse explicit fake text. Opacity, occlusion and contrast still need the export."""
    issues = []
    for o in objects:
        loc = ' / '.join([*o['parents'], o['name']])
        if o.get('invisible_runs') or (o['hidden'] and o['text'].strip()):
            issues.append(loc + ': hidden or fully transparent text. Remove it and reflow')
        elif o['text'].strip() and (o.get('off_canvas') or o['right_pt'] <= o['left_pt']
                                    or o['bottom_pt'] <= o['top_pt']):
            issues.append(loc + ': text lies outside the canvas or has no usable bounds')
        elif not visible_characters(o['text']) and (o.get('textbox') or o.get('empty_run')
                                                    or (o['text'] and o['text_only'])):
            issues.append(loc + ': empty text slot. Remove the placeholder and recover its space')
    return issues


def contribution_anchors(cfg, aid, buckets, canvas):
    """Resolve named shapes or native groups at each scope, again after assembly."""
    problems, local, positions = [], {}, {}
    records = cfg.get('contributions')
    if not isinstance(records, dict) or not records:
        return ['Missing selected contribution records'], {}, {}
    for cid, row in records.items():
        visual = row.get('visual') if isinstance(row, dict) else None
        if not isinstance(visual, dict) or not visual:
            problems.append(f'{cid}: specify visual carriers in drawing.contributions')
            continue
        relevant = {}
        for panel, names in visual.items():
            if panel not in (*PANELS, 'layout'):
                problems.append(f'{cid}: unknown visual scope {panel}')
                continue
            if aid != 'final' and panel != aid:
                continue
            if not isinstance(names, list) or not names or not all(filled(n) for n in names):
                problems.append(f'{cid}: provide the actual object or native group names for {panel}')
                continue
            relevant[panel] = names
            if buckets is None:
                continue
            plan = cfg.get('text_plan', {}).get(panel, {})
            headings = {normalized(plan[k]) for k in ('title', 'parent_title')
                        if isinstance(plan, dict) and substantive(plan.get(k))}
            for name in names:
                direct = [o for o in buckets[panel] if name == o['name']]
                members = [o for o in buckets[panel] if name in o['parents']]
                # Distinguish two native groups with the same display name, including siblings.
                paths = {(o['slide'], tuple(o.get('group_ids', [])[:index+1]), tuple(o['parents'][:index+1]))
                         for o in members for index, label in enumerate(o['parents']) if label == name}
                if len(direct) + len(paths) > 1:
                    problems.append(f'{cid}: ambiguous contribution anchor {panel}/{name}')
                    continue
                leaves = [o for o in direct + members if not o.get('off_canvas') and not o['hidden']
                          and (o['right_pt'] > o['left_pt'] or o['bottom_pt'] > o['top_pt'])
                          and (editable_text(o) or not o.get('graphic_invisible'))]
                if not leaves or any(owner(o) not in (None, panel) for o in leaves):
                    problems.append(f'{cid}: missing, invisible or misplaced contribution anchor {panel}/{name}')
                    continue
                # An actual extent is a reading aid. No minimum size or graphic count proves merit.
                box = [fn(o[k + '_pt'] for o in leaves)
                       for fn, k in ((min, 'left'), (min, 'top'), (max, 'right'), (max, 'bottom'))]
                positions.setdefault(cid, []).append({
                    'panel': panel, 'object': name, 'bounds_pt': box,
                    'size_mm': [round((box[i+2]-box[i])*canvas['paper_width_mm']/canvas['width_pt'], 3)
                                for i in (0, 1)] if canvas.get('paper_width_mm') else None,
                    'graphic': any(not o.get('graphic_invisible') and not o.get('text_only')
                                   and normalized(o.get('text', '')) not in headings for o in leaves)})
        if relevant:
            local[cid] = dict(row, visual=relevant)
            if aid == 'final' and buckets is not None and not any(
                    pos['graphic'] for pos in positions.get(cid, [])):
                problems.append(f'{cid}: link the graphic or evidence supporting the words in the assembled figure')
    return problems, local, positions


def check_policy(checker, aid, info=None):
    run = checker.run
    cfg = run.get('drawing')
    if not isinstance(cfg,dict):
        cfg = {}
    icons, perf = cfg.get('icons'), cfg.get('performance')
    if not isinstance(perf,dict):
        perf = {}
    local_panels = perf.get('local_panels', [])
    if (not isinstance(local_panels, list) or any(a not in PANELS[:3] for a in local_panels)
            or len(local_panels) != len(set(local_panels))):
        checker.add(aid+'.policy.local_panels', 'fail', 'Use distinct a/b/c IDs for local evidence outside d')
        local_panels = []
    buckets = None
    candidates_for_review = []
    def report(key, errors, label, data):
        checker.add(aid+'.policy.'+key, 'fail' if errors else 'pass',
                    ' / '.join(errors) if errors else label, data)
    if info is not None:
        buckets, unknown = split_scope(info, aid)
        errors = ['Unassigned objects: '+', '.join(unknown)] if unknown else []
        for k in (PANELS if aid=='final' else [aid]):
            if not buckets[k]:
                errors.append('Missing visible objects for '+k)
        report('scope', errors, 'Panel ownership resolved from the saved PPTX',
               {k:len(v) for k,v in buckets.items()})
        canvas = run['canvas']
        metrics = printed_fonts(info, canvas, run['style'])
        minimum, scale = metrics['minimum_pt'], metrics['scale']
        issues = list(metrics['violations']) + visibility_issues(info['objects'])
        words = Counter(' '.join(o['text'].split()).casefold() for o in info['objects']
                        if o['text'].strip() and not o['hidden'])
        review = []
        for objects in buckets.values():
            problems, candidates = edge_text_issues(objects)
            issues.extend(problems)
            review.extend(candidates)
        report('text', issues, 'Checked measurable printed sizes and edge notes. See effective_font_sizes for unresolved runs.',
               {'min_printed_pt':minimum, 'max_printed_pt':metrics['maximum_pt'], 'edge_text_for_review':review,
                'repeated_strings_for_review':[s for s,n in words.items() if n>1]})
        # Include layout objects and unassigned leaves, not just the individual panel buckets.
        for i, candidate in enumerate(divider_candidates(info['objects'], canvas), 1):
            candidates_for_review.append(dict(candidate, id=f'L{i:03d}'))
        checker.add(aid+'.policy.grouping', 'manual_required',
                    'Hide optional inner boundaries, verify outputs, line functions and actual ownership. '
                    'Candidates and bounding-box distances are prompts, not violations or approvals.',
                    {'divider_candidates': candidates_for_review,
                     'layout_geometry': layout_geometry(info['objects'], canvas, aid, icons),
                     'outcome_offsets': outcome_offsets(info['objects'], scale) if scale is not None else []}, manual=True)
    scopes = list(PANELS) if aid == 'final' else [aid]
    issues, contributions, positions = contribution_anchors(cfg, aid, buckets, run['canvas'])
    report('contributions', issues, 'Contribution references checked. Review actual meaning at paper size.',
           {'ids': sorted(contributions), 'positions_for_review': positions})
    navigation = []
    issues, plan = check_plan(cfg, scopes, buckets, navigation)
    report('text_plan', issues, 'Checked visual plan, declared text and carriers. Verify meaning on the export.', scopes)
    captions = module_captions(plan)
    checker.add(aid+'.policy.module_layout', 'manual_required',
                'At print size trace each unit, including untitled graphics, to its visual carriers. '
                'Check title ownership, deletion, visual alternatives, shared definitions and actual '
                'reflow after removing labels or frames. Inspect object gaps, arrow paths and margins.',
                {'module_captions': captions, 'caption_candidates': caption_candidates(captions, buckets),
                 'navigation_for_review': navigation},
                manual=True)
    errors, data = icon_checks(checker, aid, icons, buckets)
    report('icons', errors, 'Icon plan and applicable object references checked', data)
    if aid in ('b','final'):
        steps = cfg.get('method_steps')
        errors = []
        if not isinstance(steps,list) or not steps or not all(clean(k) for k in steps):
            errors.append('Specify the substantive method operations in short phrases')
        else:
            errors.extend('Formula in method plan: '+step for step in steps if FORMULA.search(step))
        suspects = []
        if buckets is not None:
            for o in buckets['b']:
                if o['math'] or FORMULA.search(o['text']):
                    errors.append('Formula in Method: '+o['name'])
                if o['kind'] in ('pic','graphicFrame') or re.search(r'[+/*<>^]|[A-Za-z]\(.+\)',o['text']):
                    suspects.append(o['name'])
        report('method', errors, 'No recognized formula syntax in checked method content',
               {'inspect_visually':suspects})
    if aid in ('d','final'):
        objects = buckets['d'] if buckets is not None else None
        errors, data = performance_checks(perf, objects)
        report('groups', errors, 'Distinct evidence records and applicable mark bindings checked', data)
        errors, data = check_reference(checker,aid,perf,objects)
        report('bounds', errors, 'Frozen Performance dimensions and available geometry checked', data)
    selected = [i for i in icons if isinstance(i,dict) and (aid=='final' or i.get('panel')==aid)] if isinstance(icons,list) else []
    requirements = applicable(aid,selected,local_panels)
    evidence_plan = None
    if 'performance' in requirements:
        # A different panel's new evidence must not invalidate unrelated local reviews.
        evidence_plan = (perf if aid == 'final' else
                         {k:v for k,v in perf.items() if k != 'local_panels'} if aid == 'd' else
                         {'local_panels': [aid]})
        checker.add(aid+'.policy.performance_evidence', 'manual_required',
                    'Trace claims and exceptions both ways, inspect actual chart alternatives, trials, '
                    'encoding, readability, effective sizes and paper-size export. Repeat at assembly.',
                    {'local_panels': sorted(set(scopes) & set(local_panels)),
                     'check_comparison_budget': aid in ('d','final'),
                     'review_rule': 'policy_checks.performance'}, manual=True)
    payload = {'revision':10,'text_plan':plan,'scope':aid,'canvas':run['canvas'],'style':run['style'],'icons':selected,
               'contributions': contributions,
               'framework':{k: run['framework'].get(k) for k in ('category', 'variant', 'selection_sha256', 'basis_sha256')},
               'divider_candidates':candidates_for_review,
               'method_steps':cfg.get('method_steps') if 'method' in requirements else None,
               'performance':evidence_plan,
               'inputs':{key: item for key,item in checker.fingerprints.items()
                         if key.startswith(('paper.',aid+'.source.',aid+'.icon.'))}}
    digest = hashlib.sha256(json.dumps(payload,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
    checker.policy_reviews[aid] = {'policy_sha256':digest,'required':requirements,'text_scopes':scopes,
                                   'contribution_ids': sorted(contributions),
                                   'lead_ids': sorted(k for k,r in contributions.items() if r.get('priority') == 'lead'),
                                   'module_captions':captions, 'density_fields':density_fields(aid == 'final')}
    if info is not None:
        checker.policy_reviews[aid]['divider_ids'] = [c['id'] for c in candidates_for_review]
    if 'icons' in requirements:
        checker.policy_reviews[aid]['objects'] = sorted(i['object'] for i in selected if clean(i.get('object')))
    if 'performance' in requirements:
        gs = perf.get('groups') if aid in ('d','final') else []
        checker.policy_reviews[aid]['conditions'] = sorted(g['condition'] for g in gs
            if isinstance(g,dict) and clean(g.get('condition'))) if isinstance(gs,list) else []
    checker.add(aid+'.policy.visual', 'manual_required',
                'Save the unprompted reading before blind_read.follow_up and density. Collect the '
                'independent paper claim before showing the design. Verify coverage and salience separately '
                'in text.contribution_review, then text.framework_review, text.visual_review '
                'and text.density_review. Check actual differences, evidence and receiver ownership.',
                checker.policy_reviews[aid], manual=True)
