"""Measure and bind local layout trials, deletions and independent objections.

Read-only. This code cannot authenticate a reviewer or determine scientific
meaning. A clean record still requires a real human/agent inspection.
"""
from collections import Counter
from functools import lru_cache
import json
import math
from pathlib import Path
import re

from text_policy import caption_body, contribution_observation, normalized, substantive
from workflow_common import inspect_pptx, png_size, resolve_path, sha256
from space_gate import check_space


def inventory(info):
    """All visible native labels, including unnamed-in-plan items and data."""
    result = {}
    for o in info['objects']:
        if not o['hidden'] and o['text'].strip():
            if not substantive(o['name']) or o['name'] in result:
                raise ValueError('Give visible text objects unique names: ' + str(o['name']))
            result[o['name']] = o
    return result


@lru_cache(maxsize=6)
def _mask(path, digest):
    # Always use the supplied real render. In particular, do not rasterize
    # PPT objects ourselves or infer white space from their bounding boxes.
    from PIL import Image, ImageChops
    with Image.open(path) as src:
        rgba = src.convert('RGBA')
        page = Image.new('RGB', src.size, 'white')
        page.paste(rgba, mask=rgba.getchannel('A'))
        r, g, b = page.split()
        ink = ImageChops.darker(ImageChops.darker(r, g), b)
        return ink.point(lambda value: 255 if value < 234 else 0)


def _find_gaps(png, window, width_mm, axis='y'):
    """Return fully bounded runs of blank rows (or columns) in a chosen ROI."""
    if (axis not in ('x', 'y') or len(window) != 4 or
            any(type(x) not in (int, float) or not 0 <= x <= 1 for x in window)):
        raise ValueError('Specify axis x or y and normalized [x0,y0,x1,y1]')
    page = _mask(Path(png), sha256(png))
    w, h = page.size
    x, y, r, b = (round(q*n) for q, n in zip(window, (w, h, w, h)))
    if x >= r or y >= b or (r-x if axis == 'y' else b-y)*width_mm/w < 1:
        raise ValueError('Empty/reversed gap window or span below 1 mm')
    columns, rows = page.crop((x, y, r, b)).getprojection()
    occupied, offset = (rows, y) if axis == 'y' else (columns, x)
    runs = []
    last = None
    for i, used in enumerate(occupied):
        if not used:
            continue
        if last is not None and i > last+1:
            runs.append({'start_px': last+1+offset, 'end_px': i+offset,
                         'mm': (i-last-1)*width_mm/w})
        last = i
    return sorted(runs, key=lambda v: -v['mm'])


def measure_gap(png, window, width_mm, axis='y'):
    """Largest bounded gap in mm. Include both facing ink contours in window."""
    runs = _find_gaps(png, window, width_mm, axis)
    if not runs:
        raise ValueError('No measurable bounded gap. Check endpoints, axis, frames and clipping.')
    return runs[0]['mm']


LIMITS = {'title': 4, 'subheading': 3, 'label': 3, 'action': 4, 'takeaway': 4, 'condition': 4,
          'metric': 4, 'legend': 4, 'value': 4, 'axis': 4}
SHARED = re.compile(
    r'\bsame (?:question|input|model|article|prompt|budget|protocol|settings?|config|setup|seed|dataset)\b|'
    r'\b(?:no|without) (?:reasoning|thinking) tokens?\b|\bper (?:model|question|prompt)\b|'
    r'\b(?:setup|settings?|config|protocol|seed|budget)\s*[:=]|'
    r'相同(?:问题|设置|预算|模型|条件|提示)|(?:无|不使用)推理(?:词元|令牌)')
SENTENCE = re.compile(
    r'\b(?:is|are|was|were|can|could|will|would|should|does|did|has|have|uses|checks|'
    r'tests|moves|accepts|shows|hides|improves|reduces|fails|outperforms)\b|'
    r'^(?:how|why|when|we|our method|this method)\s|[。！？!?;；]|'
    r'(?:我们|本文|该方法|它们|因此|从而|可以|能够)')


def prose_reasons(text, role):
    """Catch common sentences and conditions regardless of position or name."""
    body = caption_body(text)
    words = [part for part in body.split() if re.search(r'\w', part)]
    limit = LIMITS[role]
    reasons = []
    if len(text.strip().splitlines()) != 1:
        reasons.append('multiple lines')
    if len(words) > limit or len(re.findall(r'[\u3400-\u9fff]', body)) > 3*limit:
        reasons.append(f'{role} exceeds {limit} words or {3*limit} Han characters')
    if SHARED.search(body):
        reasons.append('check setting against the plotted data. Move secondary setup to the paper caption')
    if (words and SENTENCE.search(body)) or (len(words) > 1 and body.endswith('.')):
        reasons.append('sentence or process explanation')
    return reasons


def _specific(value):
    return (substantive(value) and len(re.findall(r'\w', value)) >= 4
            and normalized(value) not in {'necessary', 'keep', 'clear', 'done', 'checked',
                                          'verified', 'no change', 'nothing', '需要保留',
                                          '不能删除', '保留标签', '影响理解', '已核验通过',
                                          '布局已优化', '空间已充分利用', '图标大小合理', '通过紧凑性检查',
                                          'optimized', 'looks good'})


def label_checks(info, evidence):
    errors = []
    labels = evidence['labels']
    if not isinstance(labels, dict):
        raise ValueError('labels must be an object keyed by actual text shape name')
    seen = inventory(info)
    if set(labels) != set(seen):
        errors.append('Review every visible text object exactly once. Missing: '
                      + str(sorted(set(seen)-set(labels))) + ' stale: ' + str(sorted(set(labels)-set(seen))))
    targets = {target for o in info['objects'] if not o['hidden'] and not o.get('graphic_invisible')
               and not o.get('off_canvas') and not o.get('text_only') and (not o['text'].strip() or o.get('points'))
               for target in o['parents'] + [o['name']]}
    if not seen and not targets:
        errors.append('No visible graphic carries this unit. Inspect the native shapes and their ownership.')
    # A repeated scale or set of ticks may share a single reason. Keep exact inventory binding.
    losses = set()
    for name in sorted(set(labels) & set(seen)):
        row, text = labels[name], seen[name]['text']
        if not isinstance(row, dict) or row.get('role') not in LIMITS:
            errors.append(name + ': supply the actual label role')
            continue
        if 'text' in row and row['text'] != text:
            errors.append(name + ': evidence wording does not match the actual saved text')
        if row.get('target') not in targets or (row.get('target') == name and not seen[name].get('points')):
            errors.append(name + ': bind to a visible nontext shape or group')
        if not _specific(row.get('loss')):
            errors.append(name + ': describe the specific information lost when deleted')
        else:
            losses.add(normalized(row['loss']))
        # Chart caches concatenate multiple labels. Check their rendered text as separate items.
        reasons = [] if seen[name].get('points') else prose_reasons(text, row['role'])
        exception = row.get('exception')
        if exception is not None:
            if (not isinstance(exception, dict) or exception.get('kind') not in ('sample', 'name', 'definition')
                    or not _specific(exception.get('source')) or not _specific(exception.get('reason'))):
                errors.append(name + ': cite a real sample, proper name or necessary scientific definition and why')
            definition = (isinstance(exception, dict) and exception.get('kind') == 'definition'
                          and row['role'] in ('condition', 'metric', 'legend', 'axis', 'value'))
            if SHARED.search(caption_body(text)) and not definition:
                errors.append(name + ': secondary settings belong in the caption. Cite a necessary data definition for independent review')
        elif reasons:
            # Length is a review prompt, not proof that a term can be shortened.
            hard = [r for r in reasons if ' exceeds ' not in r]
            if hard:
                errors.append(f'{name} ({text}): ' + ', '.join(hard))
    if len(seen) > 2 and len(losses) < 2 and len({(k[:1] if k[1:2] == '_' and k[:1] in 'abcd' else '', r.get('role'), str(r.get('target')))
            for k, r in labels.items() if isinstance(r, dict)}) > 1:
        errors.append('Explain distinct deletion risks for unrelated roles or targets')
    return errors


def evidence_path(run_path, artifact):
    return Path(run_path).parent / 'reviews' / f"{artifact['id']}-{artifact['version']}.evidence.json"


def _trial(run_path, trial, preview_width, register):
    """Rehash native input and real PNG against their original render receipt."""
    source = resolve_path(run_path, trial['pptx'])
    png = resolve_path(run_path, trial['png'])
    receipt_path = (resolve_path(run_path, trial['receipt']) if 'receipt' in trial
                    else png.parent / 'render_receipt.json')
    for label, path in [('pptx', source), ('png', png), ('receipt', receipt_path)]:
        register(label, path)
    receipt = json.loads(receipt_path.read_text(encoding='utf-8-sig'))
    info = inspect_pptx(source)
    current = receipt['input']
    if (receipt['schema_version'] != 1 or resolve_path(run_path, current['path']) != source
            or current['sha256'] != sha256(source) or not substantive(receipt['renderer']['name'])
            or not substantive(receipt['renderer']['version'])):
        raise ValueError('Trial source or renderer receipt is stale: ' + str(source))
    geometry = receipt['canvas']
    if (info['slide_count'] != 1 or geometry['slide_count'] != 1 or
            any(abs(geometry[k]-info[k]) > .1 for k in ('width_pt', 'height_pt')) or
            abs(info['width_pt']-preview_width) > .1):
        raise ValueError('Trial needs one slide at the registered width: ' + str(source))
    w, h = png_size(png)
    exports = [row for row in receipt['exports'] if resolve_path(run_path, row['path']) == png]
    if (len(exports) != 1 or exports[0]['slide'] != 1 or trial['sha256'] != sha256(png)
            or exports[0]['sha256'] != trial['sha256']
            or (exports[0]['width_px'], exports[0]['height_px']) != (w, h)
            or abs(w/h-info['width_pt']/info['height_pt']) > max(.005, 2./h)):
        raise ValueError('Trial PNG does not match source receipt: ' + str(png))
    return info, png


def compare_trials(standard, compact):
    """Allow different labels, including zero. Unchanged anchors may not be shrunk.

    Geometry and text differences are prompts for a side-by-side semantic review.
    """
    def signature(info):
        labels, graphics = {}, []
        for obj in info['objects']:
            if obj['hidden']:
                continue
            if obj['text'].strip():
                sizes = tuple(sorted({round(s*obj['group_scale']*obj['autofit_scale'], 2)
                                      for s in obj['run_sizes_pt'] if s and obj['group_scale']}))
                if not sizes or obj['auto_shrink'] or obj.get('invisible_runs'):
                    raise ValueError('Verify visible trial font sizes and remove automatic shrinking')
                labels[obj['name']] = (normalized(obj['text']), sizes)
            if (not obj.get('graphic_invisible') and not obj.get('text_only') and
                    (not obj['text'].strip() or obj.get('points'))):
                graphics.append(tuple(round(obj[k], 2) for k in ('left_pt', 'top_pt', 'right_pt', 'bottom_pt')))
        return labels, sorted(graphics)

    before, old_shapes = signature(standard)
    after, new_shapes = signature(compact)
    if not old_shapes or not new_shapes:
        raise ValueError('Both trials require visible objects and their real spatial footprint')
    for key in before.keys() & after.keys():
        if before[key][0] == after[key][0] and before[key][1] != after[key][1]:
            raise ValueError('Keep the same printed size for the retained anchor: ' + key)
    height_change = round(standard['height_pt'] - compact['height_pt'], 2)
    if old_shapes == new_shapes and not height_change:
        raise ValueError('Unchanged object layout: removing text alone does not reclaim its slot')
    return {'height_delta_pt': height_change,
            'before_only': sorted(k for k in before if before[k] != after.get(k)),
            'after_only': sorted(k for k in after if after[k] != before.get(k)),
            'check': 'Check retained facts, exceptions, sizes by role and each space reclaimed on both exports.'}


def gap_checks(gaps, aid, images, width_mm, h_mm):
    required = Counter('abcd') if aid == 'final' else Counter([aid])
    if aid == 'final':
        required['layout'] = 1  # Inspect actual seams, including a documented absence of seams.
    coverage, used = Counter(), set()
    errors, measures = [], []
    if not isinstance(gaps, list):
        raise ValueError('gaps requires a list of locations and measurements')
    for gap in gaps:
        label = gap['at']
        scope, _, location = label.partition(':')
        axis = gap.get('axis', 'y')
        visual = axis == 'visual'
        key = (axis, label if visual else tuple(gap['current']))
        if scope not in required or not substantive(location) or key in used:
            errors.append(label + ': identify a distinct local gap with a scope prefix')
            continue
        used.add(key)
        coverage[scope] += 1
        if visual:
            # No bounded orthogonal band, e.g. an eliminated row, angled path or full-bleed image.
            if (not _specific(gap.get('effect')) or not _specific(gap.get('reason'))
                    or gap['reason'] == gap['effect'] or any(gap.get(k) for k in images)):
                errors.append(label + ': give the observed effect and why a numeric window is inapplicable')
            measures.append({'at': label, 'axis': axis, 'manual_review': True,
                             'reason': gap.get('reason'), 'effect': gap.get('effect')})
            continue
        try:
            values = {name: measure_gap(png, gap[name], width_mm, axis) for name, png in images.items()}
        except ValueError as e:
            errors.append(label + ': ' + str(e))
            continue
        # Allow one raster sample of disagreement between different resolutions.
        tolerance = width_mm/min(png_size(path)[0] for path in images.values())
        flag = (max(values.values()) >= 2*h_mm or
                values['compact'] > values['standard'] + tolerance or
                values['current'] > min(values['standard'], values['compact']) + tolerance)
        measures.append({'at': label, 'axis': axis, 'mm': values, 'requires_reason': flag,
                         'current_h': round(values['current']/h_mm, 3)})
        if not _specific(gap.get('effect')):
            errors.append(label + ': explain the observed gain or loss in the rendered comparison')
        if flag and (not _specific(gap.get('reason')) or gap['reason'] == gap.get('effect')):
            errors.append(label + ': document the placement, clearance or visibility lost if reduced')
    if required-coverage:
        errors.append('Compare every applicable scope and the assembled layout: ' + str(dict(required-coverage)))
    return errors, measures


def validate_h(checker, data, aid, info, width):
    """A reference glyph is measured on an actual export, never inserted to make a test pass."""
    h, ref = data['h_mm'], data.get('h_reference')
    if (type(h) not in (int, float) or not math.isfinite(h) or h <= 0
            or h > 8*25.4/72 + .15 or not substantive(data['h_label'])):
        raise ValueError('Supply the visible ordinary glyph height in mm and the measured string')
    label = normalized(data['h_label'])
    current = inventory(info)
    if not ref:
        if not any(normalized(o['text']) == label and
                data['labels'].get(k, {}).get('role') == 'label' for k, o in current.items()):
            raise ValueError('Use an actual ordinary label or bind a separate measurement export in h_reference')
        # For a local panel without an ordinary label, bind the same-version full export below.
        return h

    def register(key, path):
        checker.require_file(aid + '.strict.height.' + key, str(path))
    ref_info, png = _trial(checker.run_path, ref, info['width_pt'], register)
    if ref.get('mode') not in ('sample', 'figure'):
        raise ValueError('h_reference.mode must be sample or figure')
    candidates = [o for o in inventory(ref_info).values() if normalized(o['text']) == label]
    if not candidates:
        raise ValueError('Reference string is missing from its bound native file')
    if ref['mode'] == 'figure':
        receipt = resolve_path(checker.run_path, ref['receipt']) if 'receipt' in ref else png.parent/'render_receipt.json'
        exported = json.loads(receipt.read_text(encoding='utf-8-sig'))
        if (aid == 'final' or not substantive(ref.get('version')) or exported.get('version') != ref['version']
                or sha256(resolve_path(checker.run_path, ref['pptx'])) == data['pptx_sha256']):
            raise ValueError('Use a versioned complete-figure reference only on local work pages')
        return h
    if (ref.get('pptx') and sha256(resolve_path(checker.run_path, ref['pptx'])) == data['pptx_sha256']
            or len(ref_info['objects']) != 1 or any(normalized(o['text']) == label for o in current.values())):
        raise ValueError('Use a separate reference-only file. Keep the measurement glyph out of the figure')
    obj = candidates[0]
    if (not substantive(ref.get('font')) or not substantive(ref.get('weight')) or obj.get('invisible_runs')
            or obj['auto_shrink'] or not obj['group_scale'] or not obj['run_sizes_pt']):
        raise ValueError('Record reference font and weight and use explicit visible type')
    if any(face and normalized(face) != normalized(ref['font']) for face in obj.get('run_fonts', [])):
        raise ValueError('The recorded font differs from the reference export source')
    weights = {'bold': True, '700': True, '粗体': True, 'regular': False, 'normal': False,
               '400': False, '常规': False, '常规体': False}
    weight = weights.get(normalized(ref['weight']))
    if any(b is not None and b != weight for b in obj.get('run_bold', [])):
        raise ValueError('The recorded weight differs from the reference export source')
    sizes = [s * obj['group_scale'] * obj['autofit_scale'] for s in obj['run_sizes_pt'] if s]
    planned = checker.run['style']['font_sizes_pt']['label']
    if not sizes or any(abs(s - planned) > .02 for s in sizes):
        raise ValueError('Use the planned ordinary label size and scale in the measurement copy')
    mask = _mask(png, sha256(png))
    bounds = mask.getbbox()
    if not bounds or abs((bounds[3]-bounds[1])*width/mask.width-h) > 1.5*width/mask.width:
        raise ValueError('Reference glyph height must match its isolated high-contrast export')
    return h


CONTRIBUTION_CHECKS = ('focus', 'without_name', 'trace', 'remove_restore')


def check_contribution_evidence(data):
    """Require four observations before review, never fill a missing observation."""
    checks = data.get('contribution_checks')
    if not isinstance(checks, dict):
        return ['Record contribution_checks on the actual paper-size export before independent review']
    errors = []
    observations = set()
    for key in CONTRIBUTION_CHECKS:
        value = checks.get(key)
        if not contribution_observation(value):
            errors.append('Describe the actual objects and reading in contribution_checks.' + key)
        elif normalized(value) in observations:
            errors.append('Record the distinct result of contribution_checks.' + key)
        else:
            observations.add(normalized(value))
    pending = data.get('open_must_ids')
    if not isinstance(pending, list) or pending:
        errors.append('Resolve and recheck mandatory self-review findings before submission: ' + str(pending))
    return errors


def check_evidence(checker, artifact, paths):
    """Run on every draft, review and delivery. Do not mutate a run on failure."""
    aid = artifact['id']
    name = aid + '.strict'
    path = evidence_path(checker.run_path, artifact)
    if not checker.require_file(name + '.evidence', str(path)):
        return
    try:
        data = json.loads(path.read_text(encoding='utf-8-sig'))
        info = checker.font_objects[aid]
        if not substantive(data['author']) or data['pptx_sha256'] != sha256(paths['pptx']):
            raise ValueError('Require a concrete author and current PPTX SHA256')
        if aid == 'final':
            check_space(checker, info, paths['previews'], data)
        findings = check_contribution_evidence(data)
        checker.add(name + '.contribution_checks', 'fail' if findings else 'pass',
                    'Check for four distinct self-review observations and outstanding issues. '
                    'Inspect the original export to judge actual coverage and salience.', findings)
        issues = label_checks(info, data)
        checker.add(name + '.labels', 'fail' if issues else 'pass',
                    'Checked every visible native label, target and deletion record. '
                    'Recheck semantics and generated or embedded labels on the paper render.', issues)
        images, trials = {}, {}
        for version in ('standard', 'compact'):
            def register(key, item):
                checker.require_file(name + '.' + version + '.' + key, str(item))
            trials[version], images[version] = _trial(
                checker.run_path, data[version], info['width_pt'], register)
        if data['standard']['sha256'] == data['compact']['sha256']:
            raise ValueError('Repeated render cannot serve as two layout trials')
        changes = compare_trials(trials['standard'], trials['compact'])
        images['current'] = max(paths['previews'], key=lambda p: png_size(p)[0])
        width = checker.run['canvas']['paper_width_mm']
        h = validate_h(checker, data, aid, info, width)
        issues, measures = gap_checks(data['gaps'], aid, images, width, h)
        report = {'h_label': data['h_label'], 'h_mm': h, 'gaps': measures, 'errors': issues,
                  'trial_changes': changes}
        prompts, rows = {}, inventory(info)
        for obj, row in data['labels'].items():
            if obj in rows and isinstance(row, dict) and row.get('role') in LIMITS:
                flags = prose_reasons(rows[obj]['text'], row['role'])
                if flags:
                    prompts[obj] = flags
        checker.add(name + '.visual', 'manual_required',
                    'Recheck contribution focus, name removal, both trace directions and restored meaning. '
                    'Check exact definitions, label replacements, released slots, boundaries and each '
                    'remaining layout issue against real exports. Review unmeasurable gaps by location.',
                    {'wording_prompts': prompts, 'trial_changes': changes,
                     'contribution_checks': data.get('contribution_checks'),
                     'visual_gaps': [m for m in measures if m.get('manual_review')],
                     'height_source': (data.get('h_reference') or {}).get('mode', 'ordinary label')},
                    manual=True)
        # Wider scan for omissions, independent of author-supplied windows.
        # A data domain, empty stimulus or frame can defeat this heuristic.
        # Always require the reviewer's separate visual inspection.
        broad = _find_gaps(images['current'], [.10, 0, .90, 1], width)
        report['check_other_bands'] = [dict(g, axis='y') for g in broad if g['mm'] >= 2*h]
        report['check_other_bands'].extend(dict(g, axis='x') for g in
                _find_gaps(images['current'], [0, .10, 1, .90], width, 'x') if g['mm'] >= 2*h)
        if aid == 'final':
            ink = _mask(images['current'], sha256(images['current']))
            bounds = ink.getbbox()
            if not bounds:
                raise ValueError('No usable contours found on the current export. Check the rendering and contrast.')
            x0, y0, x1, y1 = bounds
            report['outer_mm_top_right_bottom_left'] = [
                round(d*width/ink.width, 3) for d in (y0, ink.width-x1, ink.height-y1, x0)]
        checker.add(name + '.gaps', 'fail' if issues else 'pass',
                    'Checked the supplied windows or documented visual exceptions on the three exports. '
                    'Check locations, function, missed bands and crop safety independently.', report)
        checker.strict_evidence[aid] = data
    except ImportError as e:
        checker.add(name + '.gaps', 'not_run', 'Pillow required to measure exported bands: ' + str(e))
    except Exception as e:
        checker.add(name + '.evidence_binding', 'fail', 'Invalid or stale layout evidence: ' + str(e))


def _agent(value):
    """Accept a stable path even if followed by a human-readable role note."""
    if not substantive(value):
        raise ValueError('Missing concrete author, reader or independent reviewer')
    found = re.search(r'/root(?:/[\w.-]+)+', value)
    return normalized(found.group().rstrip('.') if found else value.strip().split()[0].rstrip('.,，。'))


def _readers(meta):
    return {_agent(meta['reviewer_agent_id']), _agent(meta['blind_read']['reader_id'])}


def review_checks(data, metadata, digest, report_body, panel_metadata=()):
    """Look for direct contradictions. Identity and judgment remain manual."""
    problems = []
    if metadata.get('evidence_sha256') != digest:
        problems.append('Independent review has no current layout-and-deletion evidence hash')
    readers = _readers(metadata)
    if readers.intersection({_agent(data['author']), *(_agent(name) for name in data.get('contributors', []))}):
        problems.append('Neither the blind reader nor the reviewer may be the author')
    verdict = metadata['verdict']
    statements = [verdict.get(k) for k in ('text', 'spacing')]
    if not all(_specific(s) for s in statements):
        problems.append('Give separate, concrete independent deletion and spacing judgments')
    else:
        prior = {normalized(v) for row in data['gaps'] for v in [row.get('effect'), row.get('reason')]
                 if substantive(v)}
        prior.update(normalized(row['loss']) for row in data['labels'].values())
        for s in statements:
            if normalized(s) in prior:
                problems.append('Independent text/spacing decisions must not repeat another check')
            prior.add(normalized(s))
    exceptions = {k for k, row in data['labels'].items() if 'exception' in row}
    checked = verdict.get('exceptions', {})
    if (not isinstance(checked, dict) or set(checked) != exceptions
            or not all(_specific(reason) for reason in checked.values())):
        problems.append('Independently verify every name/sample/definition exception against the cited source')
    issues = verdict.get('issues')
    ids = set()
    if not isinstance(issues, list):
        problems.append('Explicitly list issues, or [] after checking when none exist')
    else:
        for row in issues:
            if (not isinstance(row, dict) or not substantive(row.get('id')) or row['id'] in ids
                    or row.get('state') != 'closed' or not _specific(row.get('basis'))
                    or normalized(str(row.get('severity', 'must'))) not in ('must', 'blocker')):
                problems.append('Open, optional, repeated or unverified issue cannot pass')
                continue
            ids.add(row['id'])
    # Keep the old Markdown issue table from contradicting a clean JSON header.
    for line in report_body.splitlines():
        if line.lstrip().startswith('|'):
            cells = [cell.strip(' *') for cell in line.strip().strip('|').split('|')]
            if len(cells) > 1:
                if re.search(r'\b(?:optional|open|unresolved|pending)\b|可选|未关闭|待复核|待处理', cells[1], re.I):
                    problems.append('Resolve or verify the Markdown issue: ' + cells[0])
                if re.match(r'(?:must|blocker|closed|必改|已关闭)', cells[1], re.I) and cells[0] not in ids:
                    problems.append('Record the Markdown issue in verdict.issues: ' + cells[0])
    # The same unedited first response may cover several working panels.
    # It cannot serve as the new whole-page reading.
    previous = {normalized(t) for t in statements if substantive(t)}
    for panel in panel_metadata:
        if readers & _readers(panel):
            problems.append('Whole-page readers and reviewers must be independent from panel reviewers')
        for key in ('first_response', 'follow_up'):
            local, whole = panel['blind_read'].get(key), metadata['blind_read'].get(key)
            if substantive(local) and substantive(whole) and normalized(local) == normalized(whole):
                problems.append('A panel response cannot serve as the whole-page reading: ' + key)
        for key in ('text', 'spacing'):
            text = normalized(panel['verdict'][key])
            if text in previous:
                problems.append('Repeated independent verdict boilerplate for ' + panel['scope'] + '.' + key)
            previous.add(text)
    return problems


def _read_meta(file):
    text = file.read_text(encoding='utf-8-sig')
    block = re.search(r'```json\s*\n(.*?)\n\s*```', text, re.S | re.I)
    if not block:
        raise ValueError('No independent metadata block in ' + str(file))
    return json.loads(block.group(1))


def unresolved_history(folder, aid, version, current=None):
    """Do not clear an earlier explicit objection by emptying this version's list."""
    pending = set()
    numeric = re.fullmatch(r'v(\d+)', version)
    if not numeric:
        return pending  # nonnumeric version order must be reconciled by the reviewer
    history = []
    for file in folder.glob(aid + '-v*.md'):
        match = re.fullmatch(aid + r'-v(\d+)', file.stem)
        if match and int(match[1]) < int(numeric[1]):
            history.append((int(match[1]), file))
    for number, file in sorted(history):
        if '```json' not in file.read_text(encoding='utf-8-sig').lower():
            continue  # unfinished author-only notes carry no reviewer IDs
        past = _read_meta(file)
        if past.get('scope') != aid or past.get('version') != 'v' + str(number):
            raise ValueError('Unexpected scope or version in ' + str(file))
        if current:
            old_pngs = set((past.get('preview_sha256s') or {}).values())
            new_pngs = set((current.get('preview_sha256s') or {}).values())
            if old_pngs and new_pngs and old_pngs != new_pngs:
                reader = _agent(current['blind_read']['reader_id'])
                for who in (past.get('reviewer_agent_id'), (past.get('blind_read') or {}).get('reader_id')):
                    if substantive(who) and not who.startswith('__') and reader == _agent(who):
                        raise ValueError('Changed image needs a fresh blind reader outside prior review: ' + str(file))
        for issue in past.get('verdict', {}).get('issues', []):
            if issue.get('state') == 'closed' and _specific(issue.get('basis')):
                pending.discard(issue['id'])
            else:
                pending.add(issue['id'])
        pending.update(past.get('open_must_ids', []))
    return pending


def review_binding(checker, artifact, metadata, body):
    aid = artifact['id']
    try:
        panels = []
        if aid == 'final':
            for panel in checker.run['panels']:
                file = resolve_path(checker.run_path, panel['review_report_path'])
                row = _read_meta(file)
                if (row['scope'] != panel['id'] or row['version'] != panel['version']
                        or row['decision'] != 'pass' or row['open_must_ids']
                        or row['pptx_sha256'] != sha256(resolve_path(checker.run_path, panel['pptx_path']))
                        or row['evidence_sha256'] != sha256(evidence_path(checker.run_path, panel))):
                    raise ValueError('Current panel review is missing, stale or not closed: ' + panel['id'])
                panels.append(row)
        data = checker.strict_evidence[aid]
        digest = checker.fingerprints[aid+'.strict.evidence']['sha256']
        problems = review_checks(data, metadata, digest, body, panels)
        folder = evidence_path(checker.run_path, artifact).parent
        prior = unresolved_history(folder, aid, artifact['version'], metadata)
        closed = {i['id'] for i in metadata['verdict']['issues'] if i.get('state') == 'closed'}
        if prior-closed:
            problems.append('Explicitly re-evaluate prior open issues: ' + ', '.join(sorted(prior-closed)))
        return problems
    except Exception as e:
        return ['Cannot verify independent review and current evidence: ' + str(e)]
