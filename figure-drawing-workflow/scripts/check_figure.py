"""Check actual figure files and version-bound receipts; never grant approval.

Exit 0: required checks pass; exit 1: fail/not_run/manual_required; exit 2: bad input.
A draft pass concerns objective files only. Human review is reported separately.
"""
from __future__ import annotations
import argparse
from datetime import datetime
import json
import math
from pathlib import Path
import re
import sys
from drawing_policy import check_policy, clean
from grouping_policy import layout_geometry
from strict_review import check_evidence, evidence_path, review_binding
from text_policy import check_module_review, check_reading, check_contribution_review
from contribution_policy import verify_framework
from workflow_common import (font_limits, get_artifact, inspect_pptx, is_placeholder, load_run,
    png_size, printed_fonts, resolve_path, save_json, sha256, utc_now)

PURPOSES = {'a': 'problem', 'b': 'method', 'c': 'capabilities', 'd': 'results'}
ARTIFACT_KEYS = ('id', 'purpose', 'version', 'source_files', 'pptx_path', 'preview_paths',
    'caption_path', 'render_receipt_path', 'check_report_path', 'review_report_path', 'user_confirmation')


def status_of(checks):
    statuses = {c['status'] for c in checks}
    for status in ('fail', 'not_run', 'manual_required'):
        if status in statuses:
            return status
    return 'pass'


def valid_time(value):
    if not isinstance(value, str):
        return False
    try:
        return datetime.fromisoformat(value.replace('Z', '+00:00')).tzinfo is not None
    except ValueError:
        return False


def finite_positive(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value) and value > 0


class Checker:
    def __init__(self, run, run_path, artifact_id, stage):
        self.run, self.run_path, self.artifact_id, self.stage = run, run_path, artifact_id, stage
        self.policy_reviews = {}
        self.font_objects = {}
        self.strict_evidence = {}
        self.checks, self.manual_checks, self.fingerprints, self.review_provenance = [], [], {}, []

    def add(self, identifier, status, message, evidence=None, manual=False):
        item = {'id': identifier, 'status': status, 'message': message}
        if evidence is not None:
            item['evidence'] = evidence
        (self.manual_checks if manual else self.checks).append(item)

    def configure(self):
        r, errors = self.run, []
        required = ('schema_version', 'paper', 'library_path', 'output_dir', 'design_path',
            'current_version', 'stage', 'canvas', 'style', 'framework', 'panels', 'final', 'unresolved_issues')
        errors.extend('Missing top-level field: ' + k for k in required if k not in r)
        if r.get('schema_version') != 1:
            errors.append('schema_version must be 1')
        if is_placeholder(r.get('current_version')):
            errors.append('current_version must be concrete')
        if is_placeholder(r.get('stage')):
            errors.append('stage must be a concrete workflow stage label')
        paper = r.get('paper')
        if not isinstance(paper, dict) or any(k not in paper for k in ('id', 'draft', 'supplements')):
            errors.append('paper requires id, draft, and supplements')
        elif is_placeholder(paper.get('id')) or not isinstance(paper.get('supplements'), list):
            errors.append('paper.id must be concrete and supplements must be a list')
        canvas = r.get('canvas', {})
        if not isinstance(canvas, dict):
            errors.append('canvas must be an object')
        else:
            for key in ('width_pt', 'height_pt'):
                if not finite_positive(canvas.get(key)):
                    errors.append('canvas.' + key + ' must be a positive finite number')
            if canvas.get('paper_width_mm') is not None and not finite_positive(canvas['paper_width_mm']):
                errors.append('canvas.paper_width_mm must be positive or null for unverified trial layouts')
            if canvas.get('expected_slides') != 1:
                errors.append('canvas.expected_slides must be 1')
        style = r.get('style', {})
        if not isinstance(style, dict) or is_placeholder(style.get('font_family')) or not finite_positive(style.get('min_font_pt')):
            errors.append('style requires a font_family and positive min_font_pt')
        elif not finite_positive(style.get('max_font_pt', 8)) or font_limits(style)[0] > font_limits(style)[1]:
            errors.append('Requested type limits must overlap the inclusive 5–8 pt interval')
        elif 'font_sizes_pt' in style:
            sizes = style['font_sizes_pt']
            if (not isinstance(sizes, dict) or not {'detail', 'label', 'caption'} <= sizes.keys()
                    or not all(finite_positive(v) for v in sizes.values())):
                errors.append('style.font_sizes_pt requires positive source sizes including detail, label and caption')
        framework = r.get('framework', {})
        if not isinstance(framework, dict) or any(k not in framework for k in ('category', 'variant', 'scheme_paths', 'reference_paths')):
            errors.append('framework requires category, variant, scheme_paths, and reference_paths')
        elif not all(isinstance(framework.get(k), list) for k in ('scheme_paths', 'reference_paths')):
            errors.append('framework paths must be lists')
        panels = r.get('panels')
        if not isinstance(panels, list) or len(panels) != 4 or any(not isinstance(a, dict) for a in panels):
            errors.append('panels must contain four artifacts a, b, c, d')
        elif {a.get('id') for a in panels} != set(PURPOSES):
            errors.append('panels must contain each id a, b, c, d exactly once')
        else:
            for artifact in panels:
                if artifact.get('purpose') != PURPOSES[artifact['id']]:
                    errors.append('Incorrect purpose for panel ' + artifact['id'])
        artifacts = (panels if isinstance(panels, list) else []) + [r.get('final')]
        for artifact in artifacts:
            if not isinstance(artifact, dict):
                errors.append('Each artifact must be an object')
                continue
            missing = [k for k in ARTIFACT_KEYS if k not in artifact]
            if missing:
                errors.append(str(artifact.get('id')) + ': missing fields ' + ', '.join(missing))
            if not isinstance(artifact.get('source_files'), list) or not isinstance(artifact.get('preview_paths'), list):
                errors.append(str(artifact.get('id')) + ': sources and previews must be lists')
            confirmation = artifact.get('user_confirmation')
            if not isinstance(confirmation, dict) or any(k not in confirmation for k in ('status', 'version', 'pptx_sha256', 'caption_sha256', 'feedback', 'recorded_at')):
                errors.append(str(artifact.get('id')) + ': invalid user_confirmation structure')
            elif confirmation.get('status') not in ('pending', 'confirmed', 'changes_requested'):
                errors.append(str(artifact.get('id')) + ': invalid confirmation status')
        if not isinstance(r.get('final'), dict) or r['final'].get('id') != 'final':
            errors.append('final artifact id must be final')
        if not isinstance(r.get('unresolved_issues'), list):
            errors.append('unresolved_issues must be a list')
        self.add('config.schema', 'fail' if errors else 'pass', 'Configuration schema checked', errors)
        if errors:
            return False
        if canvas.get('paper_width_mm') is None:
            self.add('config.paper_width_mm', 'manual_required',
                     'Trial layout only. Confirm the insertion width and check the saved figure again.')
        for key in ('library_path', 'output_dir'):
            try:
                path = resolve_path(self.run_path, r.get(key))
                self.add('config.' + key, 'pass' if path.is_dir() else 'fail', 'Directory exists', str(path))
            except (OSError, ValueError) as exc:
                self.add('config.' + key, 'not_run', str(exc))
        self.require_file('paper.draft', paper.get('draft'))
        self.require_file('design', r.get('design_path'))
        for i, supplement in enumerate(paper['supplements']):
            self.require_file('paper.supplement.' + str(i), supplement)
        try:
            bindings = verify_framework(r, self.run_path)
            self.add('framework.selection', 'pass', 'Paper selection and framework comparison are current', bindings)
        except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
            self.add('framework.selection', 'fail', str(exc))
        self.add('framework.analysis', 'manual_required',
                 'Inspect design.md for paper analysis before framework selection, comparison of all '
                 'available frameworks and why the closest alternative was rejected. Open the actual '
                 'Standard Layout and Compact Layout previews at equal insertion width for new or '
                 'restructured figures, or compare the affected area for local edits. Verify how every '
                 'material issue was resolved, retained for readability, or left open. Separately inspect '
                 'Performance chart alternatives and trials within the frozen comparison region.',
                 manual=True)
        for key in ('scheme_paths', 'reference_paths'):
            for i, value in enumerate(framework[key]):
                self.require_file('framework.' + key + '.' + str(i), value, library=True)
        # Unknown/legacy entries stay global. Only explicit single-panel issues
        # may be deferred during unrelated, non-delivery panel work.
        issues = r['unresolved_issues']
        if self.artifact_id != 'final' and self.stage != 'delivery':
            issues = [i for i in issues if not (isinstance(i,dict) and
                      i.get('scope') in ('a','b','c','d') and i['scope'] != self.artifact_id
                      and clean(i.get('issue')))]
        self.add('unresolved_issues', 'manual_required' if issues else 'pass',
            'Resolve issues in scope; final and delivery always check every recorded issue', issues)
        return True

    def require_file(self, key, value, library=False):
        if is_placeholder(value):
            self.add(key, 'not_run', 'Required path is not set')
            return None
        try:
            path = resolve_path(self.run_path, value, library=library)
            if not path.is_file() or path.stat().st_size == 0:
                self.add(key, 'fail', 'Configured file is missing or empty', str(path))
                return None
            self.fingerprints[key] = {'path': str(path), 'sha256': sha256(path)}
            self.add(key, 'pass', 'File exists and is fingerprinted', self.fingerprints[key])
            return path
        except (OSError, ValueError) as exc:
            self.add(key, 'fail', str(exc))
            return None

    def artifact_files(self, artifact, full=True):
        aid = artifact['id']
        current = not is_placeholder(artifact.get('version'))
        self.add(aid + '.version', 'pass' if current else 'fail', 'Artifact has its own concrete version; run iteration does not invalidate unchanged panels',
            {'artifact_version': artifact.get('version'), 'current_version': self.run['current_version']})
        paths = {'pptx': self.require_file(aid + '.pptx', artifact.get('pptx_path')),
                 'caption': self.require_file(aid + '.caption', artifact.get('caption_path'))}
        sources = artifact.get('source_files', [])
        if not sources:
            self.add(aid + '.source_files', 'not_run', 'Register at least one reproducible editable source')
        paths['sources'] = [self.require_file(aid + '.source.' + str(i), value) for i, value in enumerate(sources)]
        if not full:
            return paths
        previews = artifact.get('preview_paths', [])
        if not previews:
            self.add(aid + '.preview_paths', 'not_run', 'Register at least one actual rendered PNG')
        paths['previews'] = [self.require_file(aid + '.preview.' + str(i), value) for i, value in enumerate(previews)]
        for i, preview in enumerate(paths['previews']):
            if preview:
                try:
                    width, height = png_size(preview)
                    self.add(aid + '.png.' + str(i), 'pass', 'Actual PNG header read', {'width_px': width, 'height_px': height})
                except (OSError, ValueError) as exc:
                    self.add(aid + '.png.' + str(i), 'fail', str(exc))
        paths['receipt'] = self.require_file(aid + '.render_receipt', artifact.get('render_receipt_path'))
        return paths

    def policy(self, aid, info=None):
        try:
            check_policy(self, aid, info)
        except Exception as exc:
            self.add(aid+'.policy.input', 'fail', 'Invalid drawing configuration or evidence: ' + str(exc))

    def inspect(self, artifact, paths):
        aid = artifact['id']
        if aid == 'final':
            self.add('final.complete_composition', 'manual_required',
                'Inspect the actual single-slide editable figure. Verify the a–d responsibilities, '
                'shared headings and definitions, and local visual carriers. Region count is content-dependent.',
                {'pptx_path': str(paths['pptx']) if paths['pptx'] else None,
                 'expected_panels': ['a', 'b', 'c', 'd']}, manual=True)
        if not paths['pptx']:
            self.policy(aid)
            self.add(aid + '.pptx_geometry', 'not_run', 'PPTX is required before geometry inspection')
            return
        try:
            info, canvas = inspect_pptx(paths['pptx']), self.run['canvas']
            self.policy(aid, info)
            match = abs(info['width_pt']-canvas['width_pt']) <= .1 and abs(info['height_pt']-canvas['height_pt']) <= .1
            self.add(aid + '.canvas', 'pass' if match else 'fail', 'Actual PPTX canvas compared to run.json',
                {'actual_pt': [info['width_pt'], info['height_pt']], 'configured_pt': [canvas['width_pt'], canvas['height_pt']]})
            self.add(aid + '.slide_count', 'pass' if info['slide_count'] == canvas['expected_slides'] else 'fail',
                ('Final delivery must be exactly one slide containing the complete figure; semantic coverage requires rendered review' if aid == 'final' else 'Actual presentation slide relationships counted'), {'actual': info['slide_count'], 'expected': canvas['expected_slides']})
            violations = [o for o in info['objects'] if o['left_pt'] < -.1 or o['top_pt'] < -.1 or
                o['right_pt'] > info['width_pt']+.1 or o['bottom_pt'] > info['height_pt']+.1]
            self.add(aid + '.bounds', 'fail' if violations else ('manual_required' if info['unsupported'] else 'pass'),
                'Conservative nested group/rotation bounds; text overflow, strokes, effects require rendered inspection',
                {'violations': violations, 'unsupported': info['unsupported'], 'object_count': len(info['objects']), 'group_count': info['group_count']})
            # Use visible runs only: empty paragraph ends and hidden text are
            # not paper labels. Keep source sizes as a separate diagnostic.
            runs = [(o['name'], size) for o in info['objects'] for size in o['run_sizes_pt']]
            explicit = [(name, pt) for name, pt in runs if pt is not None]
            metrics = printed_fonts(info, canvas, self.run['style'])
            text_free = not metrics['applicable'] and not info['unsupported']
            self.add(aid + '.explicit_font_sizes', 'pass' if explicit or text_free else 'manual_required',
                ('No visible native text to size. Verify any embedded text independently on the export.'
                 if text_free else 'Source inventory. The hard bounds apply after group and page scaling.'),
                {'applicable': not text_free,
                 'explicit_minimum_pt': min((pt for _,pt in explicit), default=None),
                 'explicit_maximum_pt': max((pt for _,pt in explicit), default=None)})
            roles = self.run['style'].get('font_sizes_pt')
            if roles and not text_free:
                lo, hi = min(roles.values()), max(roles.values())
                outside = [(name, pt) for name, pt in explicit if not lo <= pt <= hi]
                self.add(aid + '.source_font_range', 'pass' if explicit else 'manual_required',
                         'Recorded deviations from source role examples for reference. Check final sizes separately.',
                         {'source_range_pt': [lo, hi], 'explicit_runs': len(explicit), 'outside': outside,
                          'inherited': sorted({name for name, pt in runs if pt is None})},
                         manual=not explicit)
            self.add(aid + '.effective_font_sizes', metrics['status'],
                     'Visible run size × group scale × local fit × paper width / saved page width. '
                     'Inspect generated labels, embedded assets and font substitution on the actual export.',
                     metrics)
            self.font_objects[aid] = info
            self.add(aid + '.paper_width_legibility', 'manual_required', 'Inspect the actual export at paper width; font size scales with reproduction size',
                {'paper_width_mm': canvas.get('paper_width_mm'), 'scale': metrics['scale'],
                 'minimum_explicit_printed_font_pt': metrics['minimum_pt'],
                 'maximum_explicit_printed_font_pt': metrics['maximum_pt']}, manual=True)
            self.add(aid + '.editability', 'manual_required', 'Inspect editable objects and intentional raster assets; object presence cannot establish full editability',
                {'picture_count': info['picture_count'], 'group_count': info['group_count']}, manual=True)
        except Exception as exc:
            self.add(aid + '.pptx_geometry', 'fail', 'Cannot inspect PPTX: ' + str(exc))

    def receipt(self, artifact, paths):
        aid = artifact['id']
        if not paths.get('receipt'):
            self.add(aid + '.render_binding', 'not_run', 'A renderer receipt is required; previews alone cannot establish source correspondence')
            return
        problems = []
        def binding(record, expected_path, label):
            if not isinstance(record, dict) or not expected_path:
                problems.append(label + ': missing record or current file')
                return False
            try:
                if resolve_path(self.run_path, record.get('path')) != expected_path:
                    problems.append(label + ': path differs from current artifact')
                if record.get('sha256') != sha256(expected_path):
                    problems.append(label + ': SHA256 mismatch (stale or changed file)')
                return True
            except (OSError, ValueError) as exc:
                problems.append(label + ': ' + str(exc))
                return False
        try:
            receipt = json.loads(paths['receipt'].read_text(encoding='utf-8-sig'))
            if not isinstance(receipt, dict):
                raise ValueError('Renderer receipt must be a JSON object')
            if receipt.get('schema_version') != 1 or receipt.get('artifact_id') != aid or receipt.get('version') != artifact['version']:
                problems.append('Receipt schema, artifact id, or version differs from run.json')
            binding(receipt.get('input'), paths['pptx'], 'PPTX')
            binding(receipt.get('caption'), paths['caption'], 'caption')
            source_records = receipt.get('source_files')
            if not isinstance(source_records, list):
                problems.append('source_files must be a list')
                source_records = []
            current_sources = {str(p): p for p in paths.get('sources', []) if p}
            recorded_sources = {}
            for record in source_records:
                if not isinstance(record, dict):
                    problems.append('Invalid source record')
                    continue
                try:
                    key = str(resolve_path(self.run_path, record.get('path')))
                    if key in recorded_sources:
                        problems.append('Duplicate source receipt path: ' + key)
                    recorded_sources[key] = record
                except ValueError as exc:
                    problems.append(str(exc))
            if set(current_sources) != set(recorded_sources):
                problems.append('Receipt source file set differs from run.json')
            for key, path in current_sources.items():
                binding(recorded_sources.get(key), path, 'source ' + key)
            renderer = receipt.get('renderer')
            if not isinstance(renderer, dict) or is_placeholder(renderer.get('name')) or is_placeholder(renderer.get('version')):
                problems.append('Renderer name and version must be recorded')
            canvas = receipt.get('canvas', {})
            if not isinstance(canvas, dict) or any(not finite_positive(canvas.get(k)) for k in ('width_pt', 'height_pt')):
                problems.append('Receipt canvas is invalid')
            elif abs(canvas['width_pt']-self.run['canvas']['width_pt']) > .1 or abs(canvas['height_pt']-self.run['canvas']['height_pt']) > .1 or canvas.get('slide_count') != self.run['canvas']['expected_slides']:
                problems.append('Receipt canvas/slide count differs from run.json')
            exports = receipt.get('exports')
            if not isinstance(exports, list) or not exports:
                problems.append('Receipt must list actual exports')
                exports = []
            current_previews = {str(p): p for p in paths.get('previews', []) if p}
            recorded_previews = {}
            for export in exports:
                if not isinstance(export, dict):
                    problems.append('Invalid export record')
                    continue
                try:
                    key = str(resolve_path(self.run_path, export.get('path')))
                    if key in recorded_previews:
                        problems.append('Duplicate preview receipt path: ' + key)
                    recorded_previews[key] = export
                    slide = export.get('slide')
                    if not isinstance(slide, int) or isinstance(slide, bool) or not 1 <= slide <= self.run['canvas']['expected_slides']:
                        problems.append('Export slide index is invalid')
                    if key in current_previews:
                        path = current_previews[key]
                        binding(export, path, 'preview ' + key)
                        width, height = png_size(path)
                        if (export.get('width_px'), export.get('height_px')) != (width, height):
                            problems.append('Export dimensions differ from PNG header: ' + key)
                        aspect = self.run['canvas']['width_pt']/self.run['canvas']['height_pt']
                        if abs(width/height-aspect) > max(.005, 2./height):
                            problems.append('Export aspect differs from canvas: ' + key)
                except (ValueError, OSError) as exc:
                    problems.append('Export: ' + str(exc))
            if set(current_previews) != set(recorded_previews):
                problems.append('Receipt export file set differs from run.json preview_paths')
            for key in ('pdf', 'object_report'):
                record = receipt.get(key)
                if key not in receipt:
                    problems.append('Missing receipt key: ' + key)
                if record is not None:
                    if not isinstance(record, dict):
                        problems.append(key + ': invalid record')
                    else:
                        try:
                            path = resolve_path(self.run_path, record.get('path'))
                            if not path.is_file():
                                problems.append(key + ': file is missing')
                            else:
                                self.fingerprints[aid + '.' + key] = {'path': str(path), 'sha256': sha256(path)}
                                if binding(record, path, key) and key == 'object_report':
                                    self.object_report(artifact, path, paths['pptx'])
                        except (ValueError, OSError) as exc:
                            problems.append(key + ': ' + str(exc))
                elif key == 'object_report':
                    self.add(aid + '.rendered_object_metrics', 'manual_required',
                             'Renderer provided no object report. Re-export or verify text fit, fonts, and boundaries manually.')
            self.add(aid + '.render_binding', 'fail' if problems else 'pass', 'Receipt identity and current source/PPTX/caption/PNG hashes checked', problems)
        except (ValueError, OSError, KeyError, TypeError) as exc:
            self.add(aid + '.render_binding', 'fail', 'Invalid render receipt: ' + str(exc))

    def object_report(self, artifact, report_path, pptx_path):
        aid = artifact['id']
        try:
            report = json.loads(report_path.read_text(encoding='utf-8-sig'))
            if not isinstance(report, dict):
                raise ValueError('Object report must be a JSON object')
            if not pptx_path or report.get('input', {}).get('sha256') != sha256(pptx_path):
                raise ValueError('Object report is not bound to current PPTX hash')
            canvas = report.get('canvas', {})
            if any(not finite_positive(canvas.get(k)) or abs(canvas[k]-self.run['canvas'][k]) > .1 for k in ('width_pt', 'height_pt')) or canvas.get('slide_count') != self.run['canvas']['expected_slides']:
                raise ValueError('Object report canvas differs from configured canvas')
            problems, unknown, printed = [], [], []
            info = self.font_objects.get(aid) or inspect_pptx(pptx_path)
            paper = self.run['canvas'].get('paper_width_mm')
            scale = paper * 72 / (25.4 * info['width_pt']) if paper else None
            lo, hi = font_limits(self.run['style'])
            objects, by_name, seen = {}, {}, set()
            for obj in info['objects']:
                key = (obj['slide'], *obj['parents'], obj['name'])
                # PowerPoint can repeat names even inside one group.
                objects[key] = obj if key not in objects else None
                name_key = (obj['slide'], obj['name'])
                by_name[name_key] = key if name_key not in by_name else None

            def inspect_shape(shape, parents, parent_object=None):
                if not isinstance(shape, dict):
                    raise ValueError('Invalid object report shape')
                label = shape.get('name', '(unnamed)')
                key = (*parents, label)
                native = objects.get(key, parent_object)
                # PowerPoint sometimes flattens nested GroupItems on opening.
                # Recover only a unique, same-slide label under the reported
                # parent prefix, retaining *all* transforms from the saved file.
                if key not in objects and parent_object is None and shape.get('text'):
                    match = by_name.get((parents[0], label))
                    if (match and len(match) > len(key) and match[:len(parents)] == parents
                            and match not in seen and objects[match]['kind'] == 'sp'
                            and ' '.join(objects[match]['text'].split()) == ' '.join(shape['text'].split())):
                        key, native = match, objects[match]
                if native and native['hidden']:
                    return
                if (shape.get('text') or '').strip():
                    seen.add(key)
                    for bound, box in (('boundWidth', 'width'), ('boundHeight', 'height')):
                        if finite_positive(shape.get(bound)) and finite_positive(shape.get(box)):
                            if shape[bound] > shape[box] + .5:
                                problems.append(label + ': text ' + bound + ' exceeds ' + box)
                        else:
                            unknown.append(label + ': missing ' + bound)
                    size = shape.get('fontSize')
                    if shape.get('autoSize') == 2:
                        problems.append(label + ': automatic text shrinking enabled on export')
                    if not finite_positive(size):
                        unknown.append(label + ': mixed or unavailable font size')
                    elif not native or scale is None or native['group_scale'] is None:
                        unknown.append(label + ': final insertion width or matching group transform unavailable')
                    else:
                        group = native['group_scale']
                        if not math.isclose(group, 1., rel_tol=1e-7):
                            # A renderer can expose either the local font or
                            # its group-scaled page size. Count the group once.
                            local = {s for s in native['run_sizes_pt'] if s is not None}
                            candidates = {s*group for s in local if
                                math.isclose(size, s, abs_tol=1e-5) or math.isclose(size, s*group, abs_tol=1e-5)}
                            if len(candidates) == 1:
                                size = candidates.pop()
                            else:
                                unknown.append(label + ': cannot reconcile grouped source and renderer size')
                                size = None
                        if size is not None:
                            pt = size * scale
                            printed.append(pt)
                            # COM returns single-precision points, unlike saved hundredths.
                            if pt < lo - 1e-6 or pt > hi + 1e-6:
                                problems.append(f'{label}: rendered {pt:.8g} pt outside [{lo:g}, {hi:g}] pt')
                    if shape.get('font') and shape['font'] != self.run['style']['font_family']:
                        problems.append(label + ': rendered font differs from configured font_family')
                    elif not shape.get('font'):
                        unknown.append(label + ': mixed or unavailable font family')
                for child in shape.get('children', []):
                    inspect_shape(child, key, native if native and native['table'] else None)
            slides = report.get('slides')
            if not isinstance(slides, list) or len(slides) != self.run['canvas']['expected_slides']:
                raise ValueError('Object report slide list is missing or mismatched')
            for index, slide in enumerate(slides, 1):
                if not isinstance(slide, dict) or not isinstance(slide.get('shapes'), list):
                    raise ValueError('Invalid object report slide/shape list')
                for shape in slide['shapes']:
                    inspect_shape(shape, (index,))
            for key, obj in objects.items():
                # Native chart labels and table cells have their own hierarchies.
                if (obj and not obj['hidden'] and obj['kind'] == 'sp' and obj['run_sizes_pt'] and key not in seen):
                    unknown.append(obj['name'] + ': saved visible label missing from the object report')
            text_free = (not printed and not info['unsupported'] and
                         not printed_fonts(info, self.run['canvas'], self.run['style'])['applicable'])
            self.add(aid + '.rendered_text_metrics', 'fail' if problems else
                     'manual_required' if unknown or (not printed and not text_free) else 'pass',
                     ('No visible native text metrics apply. Check any image content at paper size.'
                      if text_free else 'Reconciled renderer metrics with saved group and insertion scales.'),
                     {'applicable': not text_free, 'violations':problems, 'unverified':unknown, 'scale':scale, 'allowed_pt':[lo,hi],
                      'minimum_pt':min(printed, default=None), 'maximum_pt':max(printed, default=None)})
            if unknown:
                self.add(aid + '.unknown_rendered_text_metrics', 'manual_required', 'Missing or mixed text metrics need visual inspection', unknown, manual=True)
        except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
            self.add(aid + '.object_report', 'fail', 'Invalid object report: ' + str(exc))

    def review(self, artifact, paths):
        aid = artifact['id']
        path = self.require_file(aid + '.review_report', artifact.get('review_report_path'))
        if not path:
            self.add(aid + '.review_binding', 'not_run', 'Independent review of the actual current artifact is required')
            return
        try:
            text = path.read_text(encoding='utf-8-sig')
            match = re.search(r'```json\s*\n(.*?)\n\s*```', text, re.DOTALL | re.IGNORECASE)
            if not match:
                raise ValueError('Review must include a fenced JSON metadata block')
            meta = json.loads(match.group(1))
            keys = ('scope', 'version', 'pptx_sha256', 'caption_sha256', 'preview_sha256s',
                    'reviewer_agent_id', 'invocation_ref', 'decision', 'open_must_ids', 'reviewed_at')
            if not isinstance(meta, dict) or any(k not in meta for k in keys):
                raise ValueError('Review metadata is missing required fields')
            problems = []
            if meta['scope'] != aid or meta['version'] != artifact['version']:
                problems.append('Review scope/version differs from requested artifact')
            for key in ('pptx', 'caption'):
                if not paths.get(key) or meta.get(key + '_sha256') != sha256(paths[key]):
                    problems.append('Review ' + key + ' hash differs from current file')
            previews = meta.get('preview_sha256s')
            if not isinstance(previews, dict) or not previews:
                problems.append('preview_sha256s must be a nonempty path-to-hash mapping')
            else:
                normalized = {str(resolve_path(self.run_path, p)): digest for p, digest in previews.items()}
                actual = {str(p): sha256(p) for p in paths.get('previews', []) if p}
                if normalized != actual:
                    problems.append('Review preview hashes differ from registered current PNG files')
            if any(is_placeholder(meta.get(k)) for k in ('reviewer_agent_id', 'invocation_ref')):
                problems.append('Reviewer id and invocation reference must be concrete')
            if not valid_time(meta.get('reviewed_at')):
                problems.append('reviewed_at requires an ISO timestamp with timezone')
            if meta['decision'] not in ('pass', 'changes_required', 'blocked'):
                problems.append('Invalid review decision')
            if not isinstance(meta['open_must_ids'], list):
                problems.append('open_must_ids must be a list')
            elif meta['open_must_ids']:
                problems.append('Mandatory review findings remain open')
            required = self.policy_reviews.get(aid)
            observations = meta.get('policy_checks')
            rule_problems = check_reading(meta, (required or {}).get('text_scopes', [aid]),
                                          (required or {}).get('divider_ids', []))
            rule_problems.extend(check_module_review(meta, (required or {}).get('module_captions', {}), aid == 'final'))
            rule_problems.extend(check_contribution_review(meta, required or {}, aid))
            rule_problems.extend(review_binding(self, artifact, meta, text[match.end():]))
            if not required or meta.get('policy_sha256') != required['policy_sha256']:
                rule_problems.append('Drawing policy, source draft, dimensions or evidence changed or was not reviewed')
            if not isinstance(observations, dict):
                rule_problems.append('Missing per-rule independent observations')
            else:
                for key in set((required or {}).get('required', [])) | set(observations):
                    entry = observations.get(key)
                    if (not isinstance(entry, dict) or entry.get('status') != 'pass'
                            or not clean(entry.get('observation'))
                            or entry['observation'].strip().casefold() in ('pass','ok','通过','已检查','无','无问题','不适用')):
                        rule_problems.append('Review each applicable rule on the current export: ' + key)
                for rule, field in (('icons','objects'),('performance','conditions')):
                    if required and rule in required['required']:
                        item = observations.get(rule)
                        observed = item.get(field) if isinstance(item,dict) else None
                        if not isinstance(observed,list) or not all(clean(o) for o in observed) or sorted(observed) != required[field]:
                            rule_problems.append('Reviewer must identify the actual '+field+' in the current '+rule+' scope')
            self.add(aid+'.policy.review', 'fail' if rule_problems else 'pass',
                     'Per-rule observations and policy fingerprint checked. Actual independence requires verification.',
                     rule_problems)
            problems.extend(rule_problems)
            if meta['decision'] == 'changes_required':
                problems.append('Reviewer requested changes')
            status = 'fail' if problems else ('manual_required' if meta['decision'] == 'blocked' else 'pass')
            self.add(aid + '.review_binding', status, 'Review provenance, decision, and file fingerprints checked', problems)
            provenance = {k: meta[k] for k in ('scope', 'version', 'reviewer_agent_id', 'invocation_ref', 'reviewed_at', 'decision')}
            self.review_provenance.append(provenance)
            self.add(aid + '.review_independence', 'manual_required',
                'Verify independent invocation and actual inspection of these files; JSON metadata cannot prove an agent invocation', provenance)
        except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
            self.add(aid + '.review_binding', 'fail', 'Invalid review report: ' + str(exc))

    def confirmation(self, artifact, paths, required=True):
        aid, confirmation = artifact['id'], artifact['user_confirmation']
        problems = []
        if confirmation.get('status') != 'confirmed':
            self.add(aid + '.user_confirmation', 'manual_required', 'Real user feedback confirming this panel version is required', confirmation, manual=not required)
            return
        if confirmation.get('version') != artifact['version']:
            problems.append('Confirmation version is stale')
        for key in ('pptx', 'caption'):
            if not paths.get(key) or confirmation.get(key + '_sha256') != sha256(paths[key]):
                problems.append('Confirmation ' + key + ' fingerprint is stale or missing')
        if is_placeholder(confirmation.get('feedback')):
            problems.append('Confirmation must record actual user feedback')
        if not valid_time(confirmation.get('recorded_at')):
            problems.append('recorded_at requires an ISO timestamp with timezone')
        self.add(aid + '.user_confirmation', 'fail' if problems else 'pass',
            'Feedback/version/file fingerprints checked; the checker never creates confirmation', problems, manual=not required)

    def complete_geometry(self):
        """Apply verified per-artifact glyph measurements, never a guessed point size."""
        grouping = {row['id']: row['evidence'] for row in self.manual_checks
                    if row['id'].endswith('.policy.grouping')}
        for aid, evidence in self.strict_evidence.items():
            report = grouping.get(aid + '.policy.grouping')
            if not report or not finite_positive(evidence.get('h_mm')):
                continue
            report['layout_geometry'] = layout_geometry(
                self.font_objects[aid]['objects'], self.run['canvas'], aid,
                self.run['drawing'].get('icons'), evidence['h_mm'])

    def run_checks(self):
        artifact_version = None
        if self.configure():
            artifact = get_artifact(self.run, self.artifact_id)
            artifact_version = artifact.get('version')
            if self.stage == 'design':
                self.policy(self.artifact_id)
            else:
                paths = self.artifact_files(artifact, full=self.stage != 'build')
                self.inspect(artifact, paths)
                if self.stage != 'build':
                    self.receipt(artifact, paths)
                    check_evidence(self, artifact, paths)
            if self.stage in ('review', 'delivery'):
                self.review(artifact, paths)
            else:
                self.add(artifact['id'] + '.independent_review', 'not_run', 'Independent review is required at review/delivery stage', manual=True)
            if self.stage == 'delivery':
                for panel_id in ('a', 'b', 'c', 'd'):
                    panel = get_artifact(self.run, panel_id)
                    if panel_id == self.artifact_id:
                        panel_paths = paths
                    else:
                        panel_paths = self.artifact_files(panel)
                        self.inspect(panel, panel_paths)
                        self.receipt(panel, panel_paths)
                        check_evidence(self, panel, panel_paths)
                        self.review(panel, panel_paths)
                    self.confirmation(panel, panel_paths)
                final = get_artifact(self.run, 'final')
                if self.artifact_id != 'final':
                    final_paths = self.artifact_files(final)
                    self.inspect(final, final_paths)
                    self.receipt(final, final_paths)
                    check_evidence(self, final, final_paths)
                    self.review(final, final_paths)
                else:
                    final_paths = paths
                self.confirmation(final, final_paths, required=False)
            self.complete_geometry()
            self.add('scientific_and_visual_review', 'manual_required',
                'Read the paper and captions. Inspect the actual exports for scientific scope, definitions, '
                'evidence, visual alternatives to text, boundary necessity, reflow, readability and editability. '
                'File checks do not establish these judgments.', manual=True)
        return {'schema_version': 1, 'artifact_id': self.artifact_id, 'version': artifact_version, 'run_version': self.run.get('current_version'),
            'stage': self.stage, 'checked_at': utc_now(), 'run_path': str(self.run_path),
            'status': status_of(self.checks), 'meaning': 'Required objective/stage checks only; never automatic scientific, visual, reviewer-independence, or user approval',
            'checks': self.checks, 'manual_checks': self.manual_checks, 'fingerprints': self.fingerprints,
            'review_provenance': self.review_provenance, 'policy_reviews': self.policy_reviews}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', help='run.json path')
    parser.add_argument('--artifact', choices=('a', 'b', 'c', 'd', 'final'))
    parser.add_argument('--stage', choices=('design', 'build', 'draft', 'review', 'delivery'), default='draft')
    parser.add_argument('--output', help='Explicit report path relative to current working directory; configured check_report_path remains relative to run.json')
    parser.add_argument('--fingerprint', help='Standalone SHA256 of an existing file; changes no state')
    args = parser.parse_args(argv)
    try:
        if args.fingerprint:
            if args.run or args.artifact or args.output:
                raise ValueError('--fingerprint is standalone; omit --run, --artifact, and --output')
            path = Path(args.fingerprint).expanduser().resolve()
            print(json.dumps({'path': str(path), 'sha256': sha256(path), 'size_bytes': path.stat().st_size}, ensure_ascii=False))
            return 0
        if not args.run or not args.artifact:
            raise ValueError('--run and --artifact are required unless using --fingerprint')
        run, run_path = load_run(args.run)
        checker = Checker(run, run_path, args.artifact, args.stage)
        report = checker.run_checks()
        if args.output:
            output_path = Path(args.output).expanduser().resolve()
        else:
            artifact = get_artifact(run, args.artifact)
            configured = artifact.get('check_report_path')
            if not is_placeholder(configured):
                output_path = resolve_path(run_path, configured)
            else:
                output_root = resolve_path(run_path, run.get('output_dir', '.'))
                output_path = output_root / ('final' if args.artifact == 'final' else 'panels/' + args.artifact) / 'check_report.json'
        protected = {run_path}
        drawing = run.get('drawing')
        if isinstance(drawing, dict) and isinstance(drawing.get('performance'), dict):
            record = drawing['performance'].get('baseline')
            if isinstance(record, dict) and not is_placeholder(record.get('path')):
                protected.add(resolve_path(run_path,record['path']))
        # Early stages have not opened every registered file. Protect them too.
        for part in (run['panels'] if isinstance(run.get('panels'), list) else []) + [run.get('final')]:
            if not isinstance(part, dict):
                continue
            if part.get('id') and part.get('version'):
                protected.add(evidence_path(run_path, part).resolve())
            refs = [part.get(k) for k in ('pptx_path','caption_path','render_receipt_path','review_report_path')]
            for key in ('preview_paths','source_files'):
                if isinstance(part.get(key),list):
                    refs.extend(part[key])
            protected.update(resolve_path(run_path,p) for p in refs if not is_placeholder(p))
        protected.update(Path(f['path']) for f in checker.fingerprints.values())
        if output_path.resolve() in protected:
            raise ValueError('Report output would overwrite a source, evidence file, or run.json')
        save_json(output_path, report)
        print(json.dumps({'status': report['status'], 'artifact_id': args.artifact, 'stage': args.stage,
            'report_path': str(output_path), 'check_count': len(report['checks']), 'manual_checks': len(report['manual_checks']),
            'non_pass_checks': [{'id': c['id'], 'status': c['status'], 'message': c['message']} for c in report['checks'] if c['status'] != 'pass']}, ensure_ascii=False))
        return 0 if report['status'] == 'pass' else 1
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        print(json.dumps({'status': 'fail', 'error': str(exc)}, ensure_ascii=False))
        return 2


if __name__ == '__main__':
    sys.exit(main())
