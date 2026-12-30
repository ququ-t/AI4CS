"""Shared, standard-library helpers for the figure drawing workflow.

Paths in run.json are resolved against run.json's directory. Only library
references use library_path as a base. A digest identifies bytes, not quality.
"""
from __future__ import annotations
import hashlib
import json
import math
import os
import posixpath
import re
import struct
import tempfile
import time
import zipfile
from datetime import datetime, timezone
from pathlib import Path
import xml.etree.ElementTree as ET

NS = {'p': 'http://schemas.openxmlformats.org/presentationml/2006/main',
      'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
      'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
EMU_PER_PT = 12700.0


def utc_now():
    return datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z')


def sha256(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def save_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def replace_run(path, value, original_digest):
    """Commit a checked update. Retry only brief Windows sharing conflicts."""
    temp = None
    try:
        with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=path.parent,
                                         prefix='.run-', suffix='.tmp', delete=False) as handle:
            temp = Path(handle.name)
            json.dump(value, handle, ensure_ascii=False, indent=2, allow_nan=False)
            handle.write('\n')
        for attempt in range(4):
            if sha256(path) != original_digest:
                raise ValueError('run.json changed during validation. Reopen it and retry.')
            try:
                os.replace(temp, path)
                return
            except PermissionError:
                if attempt == 3:
                    raise
                time.sleep(.05 * (attempt + 1))
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)


def load_run(path):
    path = Path(path).expanduser().resolve()
    value = json.loads(path.read_text(encoding='utf-8-sig'))
    if not isinstance(value, dict):
        raise ValueError('run.json must contain a JSON object')
    return value, path


def is_placeholder(value):
    return value is None or not isinstance(value, str) or not value.strip() or bool(re.fullmatch(r'__[A-Z][A-Z0-9_]*__', value.strip()))


def resolve_path(run_path, value, library=False):
    if is_placeholder(value):
        raise ValueError('A concrete path is required')
    path = Path(value).expanduser()
    if path.is_absolute():
        return path.resolve()
    run_path = Path(run_path).resolve()
    base = run_path.parent
    if library:
        data, _ = load_run(run_path)
        base = resolve_path(run_path, data.get('library_path'))
    return (base / path).resolve()


def get_artifact(run, artifact_id):
    if artifact_id == 'final':
        artifact = run.get('final')
        if not isinstance(artifact, dict) or artifact.get('id') != 'final':
            raise ValueError('final must be an artifact with id final')
        return artifact
    panels = run.get('panels', [])
    if not isinstance(panels, list):
        raise ValueError('panels must be a list')
    matches = [a for a in panels if isinstance(a, dict) and a.get('id') == artifact_id]
    if len(matches) != 1:
        raise ValueError('Expected exactly one artifact with id ' + artifact_id)
    return matches[0]


def png_size(path):
    with Path(path).open('rb') as stream:
        head = stream.read(24)
    if len(head) != 24 or head[:8] != b'\x89PNG\r\n\x1a\n' or head[12:16] != b'IHDR':
        raise ValueError('Not a PNG image: ' + str(path))
    width, height = struct.unpack('>II', head[16:24])
    if width < 1 or height < 1:
        raise ValueError('Invalid PNG dimensions')
    return width, height


# Affine matrices map column vectors; composition follows parent * child.
_IDENTITY = (1., 0., 0., 1., 0., 0.)


def _mul(a, b):
    return (a[0]*b[0]+a[2]*b[1], a[1]*b[0]+a[3]*b[1],
            a[0]*b[2]+a[2]*b[3], a[1]*b[2]+a[3]*b[3],
            a[0]*b[4]+a[2]*b[5]+a[4], a[1]*b[4]+a[3]*b[5]+a[5])


def _point(m, x, y):
    return (m[0]*x+m[2]*y+m[4], m[1]*x+m[3]*y+m[5])


def _polyline_pt(shape, matrix, width, height):
    """One explicit DrawingML polyline as used by native_helpers.arrow.

    Leave formulas, curves, disconnected strokes and unknown coordinate
    systems for actual inspection. Never infer a path from its bounding box.
    """
    paths = shape.findall('p:spPr/a:custGeom/a:pathLst/a:path', NS)
    if len(paths) != 1 or len(paths[0]) < 2:
        return None
    path = paths[0]
    try:
        w, h = (float(path.get(k)) for k in ('w', 'h'))
        if not (math.isfinite(w) and math.isfinite(h) and min(w, h) > 0):
            return None
        points = []
        for i, command in enumerate(path):
            if command.tag != '{'+NS['a']+'}'+('moveTo' if i == 0 else 'lnTo'):
                return None
            pt = command.find('a:pt', NS)
            if pt is None:
                return None
            x, y = _point(matrix, float(pt.get('x'))*width/w, float(pt.get('y'))*height/h)
            if not (math.isfinite(x) and math.isfinite(y)):
                return None
            points.append((x / EMU_PER_PT, y / EMU_PER_PT))
        return points
    except (TypeError, ValueError):
        return None


def _translate(x, y):
    return (1., 0., 0., 1., x, y)


def _around(xfrm, x, y):
    angle = math.radians(float(xfrm.get('rot', 0)) / 60000.)
    c, s = math.cos(angle), math.sin(angle)
    fx = -1. if xfrm.get('flipH') in ('1', 'true') else 1.
    fy = -1. if xfrm.get('flipV') in ('1', 'true') else 1.
    return _mul(_translate(x, y), _mul((c*fx, s*fx, -s*fy, c*fy, 0., 0.), _translate(-x, -y)))


def _dimensions(xfrm):
    off, ext = xfrm.find('a:off', NS), xfrm.find('a:ext', NS)
    if off is None or ext is None:
        raise ValueError('Missing offset or extent')
    values = tuple(float(v) for v in (off.get('x'), off.get('y'), ext.get('cx'), ext.get('cy')))
    if not all(math.isfinite(n) for n in values) or values[2] < 0 or values[3] < 0:
        raise ValueError('Nonfinite or negative object extents')
    return values


def font_limits(style):
    """A submission can narrow, but never widen, the inclusive 5–8 pt interval."""
    return max(5., style.get('min_font_pt', 5.)), min(8., style.get('max_font_pt', 8.))


def _uniform_scale(matrix):
    # Norms ignore rotations and reflections. Anisotropic scaling or shear
    # has no single font ratio. Do not certify it using only one dimension.
    a, b, c, d = matrix[:4]
    x, y = math.hypot(a,b), math.hypot(c,d)
    if (min(x, y) > 0 and math.isclose(x, y, rel_tol=1e-7)
            and abs(a*c+b*d) <= 1e-7*x*y):
        return y
    return None


def _fully_transparent(color):
    """Conservative handling of explicit, ordered DrawingML alpha transforms."""
    transparent = False
    for op in color:
        name = op.tag.rsplit('}', 1)[-1]
        value = op.get('val', '').rstrip('%')
        if name == 'alpha':
            transparent = bool(re.fullmatch(r'0+(?:\.0+)?', value))
        elif name == 'alphaMod' and re.fullmatch(r'0+(?:\.0+)?', value):
            transparent = True
        elif name == 'alphaOff' and not value.startswith('-') and value != '0':
            transparent = False
    return transparent


def _paint_visible(properties):
    """Only explicit DrawingML paint can be classified without the theme."""
    if properties is None:
        return None
    if properties.find('a:noFill', NS) is not None:
        return False
    solid = properties.find('a:solidFill', NS)
    if solid is not None and len(solid):
        return not _fully_transparent(solid[0])
    stops = properties.findall('a:gradFill/a:gsLst/a:gs', NS)
    if stops and all(len(stop) and _fully_transparent(stop[0]) for stop in stops):
        return False
    if any(properties.find('a:'+k, NS) is not None for k in ('gradFill','blipFill','pattFill','grpFill')):
        return True  # May need actual rendering; never infer from white pixels.
    return None


def _transparent_text(prop, default):
    # Own run properties override local paragraph defaults. A visible outline
    # can still make unfilled glyphs readable. Other inheritance needs review.
    for style in (prop, default):
        visible = _paint_visible(style)
        if visible is not None:
            return not visible and _paint_visible(style.find('a:ln', NS)) is not True
    return False


def printed_fonts(info, canvas, style):
    """Check visible runs at the saved page's physical insertion width.

    Template role sizes are design starting points. No floor/ceiling is
    applied to the unscaled source. Font inheritance and generated content
    outside this subset must be resolved before reporting a finished size.
    """
    paper = canvas.get('paper_width_mm')
    lo, hi = font_limits(style)
    scale = paper * 72 / (25.4 * info['width_pt']) if paper else None
    values, failures, unresolved, scaled = [], [], [], []
    if scale is None:
        unresolved.append('Unknown final insertion width in mm')
    for issue in info['unsupported']:
        unresolved.append(issue['name'] + ': ' + issue['reason'])
    for obj in info['objects']:
        if obj['hidden']:
            continue
        key = f"slide {obj['slide']} / " + ' / '.join([*obj['parents'],obj['name']])
        runs = obj['run_sizes_pt']
        if obj['generated_labels']:
            unresolved.append(key + ': generated chart labels require rendered type-size verification')
        if not runs:
            if obj['text'].strip() or obj['math']:
                unresolved.append(key + ': no measurable text runs')
            continue
        group = obj['group_scale']
        if group is None:
            unresolved.append(key + ': non-uniform group transform')
        if obj['shifted_text']:
            unresolved.append(key + ': verify rendered subscript/superscript sizes')
        if obj['auto_shrink']:
            failures.append(key + ': automatic text shrinking is not allowed')
        if any(s is None for s in runs):
            unresolved.append(key + ': inherited size with no local definition')
        if scale is None or group is None or obj['autofit_scale'] is None:
            continue
        for i, source in enumerate(runs, 1):
            if source is None:
                continue
            pt = source * group * obj['autofit_scale'] * scale
            if not math.isfinite(pt) or pt <= 0:
                raise ValueError('Invalid effective font size at ' + key)
            values.append(pt)
            if group != 1 or obj['auto_shrink']:
                scaled.append(dict(location=key, run=i, source_pt=source, group_scale=group,
                                   autofit_scale=obj['autofit_scale'], printed_pt=pt))
            # Absorb binary roundoff at exact endpoints only. Do not round
            # to two decimals before checking a borderline size.
            if pt < lo - 1e-9 or pt > hi + 1e-9:
                failures.append(f'{key} run {i}: {pt:.9g} pt outside [{lo:g}, {hi:g}] pt')
    # An intentionally text-free local panel has no native type to measure.
    # Never invent zero-point extrema. Unknown/inherited/generated text still blocks.
    applicable = any(not o['hidden'] and (o['text'].strip() or o['math'] or o['generated_labels'])
                     for o in info['objects'])
    return dict(status='fail' if failures else 'manual_required' if unresolved else 'pass',
                applicable=applicable,
                paper_width_mm=paper, saved_width_pt=info['width_pt'], scale=scale,
                allowed_pt=[lo,hi], measured_runs=len(values), minimum_pt=min(values,default=None),
                maximum_pt=max(values,default=None), scaled_runs=scaled,
                violations=failures, unverified=unresolved)


def inspect_pptx(path):
    """Inspect actual OOXML, including nested group scaling/flips/rotation.

    Bounds conservatively enclose transformed rectangle corners. They do not
    measure rendered text, shadows, strokes, or prove visual quality/editability.
    Inherited/unsupported geometry is reported instead of silently passing.
    """
    result = {'slide_count': 0, 'width_pt': None, 'height_pt': None,
              'slides': [], 'objects': [], 'root_groups': [], 'unsupported': [], 'font_sizes_pt': [],
              'font_families': [], 'picture_count': 0, 'group_count': 0}
    with zipfile.ZipFile(path) as archive:
        if sum(i.file_size for i in archive.infolist()) > 250 * 1024 * 1024:
            raise ValueError('PPTX expanded content exceeds 250 MiB inspection limit')
        def xml(name):
            blob = archive.read(name)
            if len(blob) > 20 * 1024 * 1024:
                raise ValueError('XML member exceeds inspection limit: ' + name)
            return ET.fromstring(blob)
        presentation = xml('ppt/presentation.xml')
        size = presentation.find('p:sldSz', NS)
        if size is None:
            raise ValueError('Missing presentation slide size')
        result['width_pt'] = float(size.get('cx')) / EMU_PER_PT
        result['height_pt'] = float(size.get('cy')) / EMU_PER_PT
        if any(not math.isfinite(result[k]) or result[k] <= 0 for k in ('width_pt','height_pt')):
            raise ValueError('Invalid saved slide size')
        rels = xml('ppt/_rels/presentation.xml.rels')
        targets = {r.get('Id'): r for r in rels}
        slide_ids = presentation.findall('p:sldIdLst/p:sldId', NS)
        result['slide_count'] = len(slide_ids)
        for slide_index, slide_id in enumerate(slide_ids, 1):
            rel = targets.get(slide_id.get('{' + NS['r'] + '}id'))
            if rel is None or rel.get('TargetMode') == 'External':
                raise ValueError('Missing or external slide relationship')
            target = rel.get('Target', '')
            name = target.lstrip('/') if target.startswith('/') else posixpath.normpath('ppt/' + target)
            root = xml(name)
            result['slides'].append({'slide': slide_index, 'member': name})
            tree = root.find('p:cSld/p:spTree', NS)
            if tree is None:
                raise ValueError('Missing slide shape tree')
            # Retain the owner chain, visible text and native content types for policy checks.
            def chart_points(element):
                c = '{http://schemas.openxmlformats.org/drawingml/2006/chart}'
                chart = element.find('.//' + c + 'chart')
                if chart is None:
                    return None
                rp = posixpath.join(posixpath.dirname(name), '_rels', posixpath.basename(name)+'.rels')
                chart_rel = next((r for r in xml(rp) if r.get('Id') == chart.get('{'+NS['r']+'}id')), None)
                if chart_rel is None or chart_rel.get('TargetMode') == 'External':
                    return []
                target = chart_rel.get('Target', '')
                member = target[1:] if target.startswith('/') else posixpath.normpath(
                    posixpath.join(posixpath.dirname(name), target))
                # Attach to the in-memory inspection tree only. Include chart
                # labels, math and typography without treating c:f cell references
                # or numeric cache values as on-canvas expressions.
                content = xml(member)
                chart.append(content)
                points = []
                for i, series in enumerate(content.iter(c+'ser')):
                    for kind in ('val', 'yVal'):
                        for pt in series.findall(c+kind+'//'+c+'pt'):
                            value = pt.findtext(c+'v')
                            try:
                                if math.isfinite(float(value)):
                                    points.append(str(i)+':'+str(int(pt.get('idx'))))
                            except (TypeError, ValueError):
                                continue
                return points

            def walk(container, parent_matrix=_IDENTITY, parents=(), hidden=False, group_ids=()):

                for element in container:
                    kind = element.tag.rsplit('}', 1)[-1]
                    if kind == 'AlternateContent':
                        # Prefer the editable branch; do not count the fallback twice.
                        children = list(element)
                        if children:
                            walk(children[0], parent_matrix, parents, hidden, group_ids)
                        continue
                    if kind not in ('sp', 'pic', 'grpSp', 'cxnSp', 'graphicFrame', 'contentPart'):
                        continue
                    props = element.find('.//p:cNvPr', NS)
                    label = props.get('name', '(unnamed)') if props is not None else '(unnamed)'
                    invisible = hidden or (props is not None and props.get('hidden') in ('true','1'))
                    if kind == 'grpSp':
                        result['group_count'] += 1
                        xfrm = element.find('p:grpSpPr/a:xfrm', NS)
                    elif kind == 'graphicFrame':
                        xfrm = element.find('p:xfrm', NS)
                    else:
                        xfrm = element.find('p:spPr/a:xfrm', NS)
                    try:
                        if xfrm is None:
                            raise ValueError('Transform missing; may inherit from layout/master')
                        x, y, w, h = _dimensions(xfrm)
                        rotation_flip = _around(xfrm, x+w/2., y+h/2.)
                        if kind == 'grpSp':
                            child_off, child_ext = xfrm.find('a:chOff', NS), xfrm.find('a:chExt', NS)
                            if child_off is None or child_ext is None:
                                raise ValueError('Missing group child coordinate system')
                            cx, cy = float(child_ext.get('cx')), float(child_ext.get('cy'))
                            if cx <= 0 or cy <= 0:
                                raise ValueError('Zero or negative group child extent')
                            if not parents and not invisible:
                                # Keep native panel envelopes separate from visible ink bounds.
                                corners = [_point(rotation_flip, x+u, y+v)
                                           for u, v in ((0, 0), (w, 0), (w, h), (0, h))]
                                xs, ys = zip(*corners)
                                result['root_groups'].append(dict(
                                    name=label, slide=slide_index,
                                    left=min(xs)/EMU_PER_PT, top=min(ys)/EMU_PER_PT,
                                    right=max(xs)/EMU_PER_PT, bottom=max(ys)/EMU_PER_PT))
                            sx, sy = w/cx, h/cy
                            child_map = (sx, 0., 0., sy, x-sx*float(child_off.get('x')), y-sy*float(child_off.get('y')))
                            walk(element, _mul(parent_matrix, _mul(rotation_flip, child_map)), parents + (label,),
                                 invisible, group_ids + (result['group_count'],))
                            continue
                        matrix = _mul(parent_matrix, _mul(rotation_flip, _translate(x, y)))
                        corners = [_point(matrix, px, py) for px, py in ((0, 0), (w, 0), (w, h), (0, h))]
                        xs, ys = [q[0]/EMU_PER_PT for q in corners], [q[1]/EMU_PER_PT for q in corners]
                        points = chart_points(element) if kind == 'graphicFrame' else None
                        text = '\n'.join(''.join(t.text or '' for t in p.iter('{'+NS['a']+'}t'))
                                         for p in element.findall('.//a:p', NS))
                        if points is not None:
                            c = '{http://schemas.openxmlformats.org/drawingml/2006/chart}'
                            labels = [v.text for cache in element.iter() if cache.tag in (c+'strCache', c+'strLit')
                                      for v in cache.iter(c+'v') if v.text]
                            text = '\n'.join([text, *labels]).strip()
                        # Count visible text runs only. Paragraph ends can duplicate a run's size.
                        run_sizes, shifted, invisible_runs = [], False, []
                        run_fonts, run_bold = [], []
                        if not invisible:
                            for paragraph in element.findall('.//a:p', NS):
                                default = paragraph.find('a:pPr/a:defRPr', NS)
                                for node in paragraph:
                                    if not (node.findtext('a:t', '', NS) or '').strip():
                                        continue
                                    prop = node.find('a:rPr', NS)
                                    if _transparent_text(prop, default):
                                        invisible_runs.append(node.findtext('a:t', '', NS))
                                        continue
                                    attrs = dict(default.attrib) if default is not None else {}
                                    if prop is not None:
                                        attrs.update(prop.attrib)
                                    sz = attrs.get('sz')
                                    run_sizes.append(float(sz)/100 if sz else None)
                                    # Keep the same indices as run_sizes_pt. Do not guess a font
                                    # or weight inherited from a theme, slide master or layout.
                                    face = next((latin.get('typeface') for style in (prop, default)
                                                 if style is not None for latin in style.findall('a:latin', NS)
                                                 if latin.get('typeface')), None)
                                    run_fonts.append(face if face and not face.startswith('+') else None)
                                    run_bold.append({'0': False, '1': True, 'false': False,
                                                     'true': True}.get(attrs.get('b')))
                                    shifted |= attrs.get('baseline','0') not in ('0','0%')
                        fits = element.findall('.//a:bodyPr/a:normAutofit', NS)
                        shrink = 1.
                        if fits:
                            # Different cells/text bodies may shrink by different amounts.
                            raw = fits[0].get('fontScale') if len(element.findall('.//a:bodyPr', NS)) == 1 else None
                            shrink = (float(raw[:-1])/100 if raw.endswith('%') else float(raw)/100000) if raw else None
                        chart_ns = '{http://schemas.openxmlformats.org/drawingml/2006/chart}'
                        generated = points is not None and any(element.find('.//'+chart_ns+k) is not None
                            for k in ('catAx','valAx','dateAx','serAx','legend','dLbls','dTable'))
                        # OMML can be wrapped in a14:m, including split text runs.
                        math_object = any('officedocument/2006/math' in n.tag.lower() or
                                          n.tag.rsplit('}', 1)[-1] in ('oMath', 'oMathPara') or
                                          'equation' in n.get('progId', '').lower()
                                          for n in element.iter())
                        sp = element.find('p:spPr', NS)
                        preset = element.find('p:spPr/a:prstGeom', NS)
                        prst = preset.get('prst') if preset is not None else None
                        endpoints = None
                        # Transform the axis of a native block arrow, including group flips and rotation.
                        arrow = {
                            'rightArrow': ((0,h/2), (w,h/2)), 'leftArrow': ((w,h/2), (0,h/2)),
                            'upArrow': ((w/2,h), (w/2,0)), 'downArrow': ((w/2,0), (w/2,h)),
                            'leftRightArrow': ((0,h/2), (w,h/2)), 'upDownArrow': ((w/2,0), (w/2,h)),
                        }.get(prst)
                        if arrow:
                            endpoints = [tuple(x/EMU_PER_PT for x in _point(matrix, *p)) for p in arrow]
                        if prst in ('line', 'straightConnector1'):
                            endpoints = [(px / EMU_PER_PT, py / EMU_PER_PT)
                                         for px, py in (corners[0], corners[2])]
                        fill = _paint_visible(sp)
                        stroke = _paint_visible(element.find('p:spPr/a:ln', NS))
                        no_graphic = ((kind in ('sp', 'cxnSp') and fill is False and stroke is False)
                                      or (kind == 'pic' and element.find(
                                          'p:blipFill/a:blip/a:alphaModFix[@amt="0"]', NS) is not None))
                        tx = element.find('p:nvSpPr/p:cNvSpPr', NS)
                        textbox = tx is not None and tx.get('txBox') in ('1', 'true')
                        # Some producers leave txBox unset on an empty text run.
                        # Native geometric shapes often have only an empty paragraph.
                        empty_run = (kind == 'sp' and not text and no_graphic and
                                     element.find('p:txBody/a:p/a:r', NS) is not None)
                        result['objects'].append({'slide': slide_index, 'name': label, 'kind': kind,
                            'parents': list(parents), 'group_ids': list(group_ids), 'hidden': invisible, 'text': text,
                            'prst': prst, 'line_endpoints_pt': endpoints, 'invisible_runs': invisible_runs,
                            'line_path_pt': _polyline_pt(element, matrix, w, h),
                            'graphic_invisible': no_graphic, 'textbox': textbox, 'empty_run': empty_run,
                            'off_canvas': max(xs) < 0 or max(ys) < 0 or
                                          min(xs) > result['width_pt'] or min(ys) > result['height_pt'] or
                                          (min(xs) < max(xs) and (max(xs) == 0 or min(xs) == result['width_pt'])) or
                                          (min(ys) < max(ys) and (max(ys) == 0 or min(ys) == result['height_pt'])),
                            'run_fonts': run_fonts, 'run_bold': run_bold,
                            'run_sizes_pt': run_sizes, 'group_scale': _uniform_scale(parent_matrix),
                            'shifted_text': shifted, 'generated_labels': generated,
                            'has_arrow': bool(arrow) or any(end.get('type', 'none') != 'none'
                                for tag in ('headEnd', 'tailEnd')
                                for end in element.findall('p:spPr/a:ln/a:'+tag, NS)),
                            'attached': any(element.find('p:nvCxnSpPr/p:cNvCxnSpPr/a:'+tag, NS) is not None
                                for tag in ('stCxn', 'endCxn')),
                            'auto_shrink': bool(fits), 'autofit_scale': shrink,
                            'math': math_object, 'table': element.find('.//a:tbl', NS) is not None,
                            'points': points,
                            'text_only': kind == 'sp' and (textbox or (fill is False and stroke is not True)),
                            'left_pt': min(xs), 'top_pt': min(ys), 'right_pt': max(xs), 'bottom_pt': max(ys),
                            'rotation_deg': float(xfrm.get('rot', 0))/60000.})
                        if kind == 'pic':
                            result['picture_count'] += 1
                        if kind == 'contentPart':
                            result['unsupported'].append({'slide': slide_index, 'name': label, 'reason': 'contentPart needs rendered inspection'})
                    except (ValueError, TypeError, AttributeError) as exc:
                        result['unsupported'].append({'slide': slide_index, 'name': label, 'reason': str(exc)})
            walk(tree)
            for prop in root.iter():
                if prop.tag.rsplit('}', 1)[-1] in ('rPr', 'defRPr', 'endParaRPr') and prop.get('sz'):
                    value = float(prop.get('sz')) / 100.
                    if not math.isfinite(value) or value <= 0:
                        raise ValueError('Invalid font size')
                    result['font_sizes_pt'].append(value)
                if prop.tag == '{' + NS['a'] + '}latin' and prop.get('typeface'):
                    result['font_families'].append(prop.get('typeface'))
    result['font_families'] = sorted(set(result['font_families']))
    return result
