"""Test the final, bound, paper-scale render. Never average panel percentages."""
import itertools
import math
from workflow_common import png_size, sha256


def stacked_regions(info):
    """Detect unambiguous horizontal main bands, leaving all seams in the sample."""
    groups = info.get('root_groups', [])
    names = {g['name']: g for g in groups}
    if (len(groups) != len(names) or info.get('slide_count') != 1 or
            any(g['slide'] != 1 for g in groups)):
        return None
    order = ['Panel_a', 'Panel_b', 'Panel_c', 'Panel_d']
    if set(names) == set(order + ['Panel_layout']):
        # An inline b+c shares a frame. Do not collapse two distinct framed panels.
        frame, b, c = (names[n] for n in ('Panel_layout', 'Panel_b', 'Panel_c'))
        if not (b['top'] <= frame['top'] < b['bottom'] and
                frame['top'] <= c['top'] < c['bottom'] <= frame['bottom']
                and frame['left'] <= c['left'] < c['right'] <= frame['right']):
            return None
        names['Panel_bc'] = dict(top=min(b['top'], c['top']), bottom=max(frame['bottom'], b['bottom']))
        order = ['Panel_a', 'Panel_bc', 'Panel_d']
    elif set(names) == set(order[:3]):
        order = order[:3]
    elif set(names) != set(order):
        return None
    boxes, height = [names[n] for n in order], info['height_pt']
    if any(not 0 <= g['top'] < g['bottom'] <= height for g in boxes):
        return None
    if any(a['bottom'] > b['top'] for a, b in zip(boxes, boxes[1:])):
        return None
    mids = [(a['bottom'] + b['top'])/(2*height) for a, b in zip(boxes, boxes[1:])]
    return {name[6:]: [0, top, 1, bottom]
            for name, top, bottom in zip(order, [0] + mids, mids + [1])}


def regions_for(info, declared=None):
    auto = stacked_regions(info)
    if auto is not None:
        if declared is not None and declared != auto:
            raise ValueError('main_regions differs from native stacked panel boundaries. Regenerate the evidence.')
        return auto, 'native group midpoints'
    if not isinstance(declared, dict) or len(declared) < 2:
        raise ValueError('Provide main_regions for every visible main section in final evidence.')
    area = 0
    for name, box in declared.items():
        if (not isinstance(name, str) or not name.strip() or not isinstance(box, list) or len(box) != 4
                or any(type(x) not in (float, int) or not 0 <= x <= 1 for x in box)):
            raise ValueError('Expected a name and normalized [x0,y0,x1,y1] for each main region')
        x0, y0, x1, y1 = box
        if x1 <= x0 or y1 <= y0:
            raise ValueError('Every main region must have positive area')
        area += (x1-x0)*(y1-y0)
    for a, b in itertools.combinations(declared.values(), 2):
        if max(a[0], b[0]) < min(a[2], b[2]) and max(a[1], b[1]) < min(a[3], b[3]):
            raise ValueError('Overlapping main regions')
    if not math.isclose(area, 1., abs_tol=1e-10, rel_tol=0):
        raise ValueError('Include all margins and seams. main_regions must cover the entire canvas.')
    return declared, 'explicit main_regions'


def measure_figure(info, png, width_mm, declared=None):
    from white_space import analyze, LIMITS
    regions, source = regions_for(info, declared)
    result = analyze(png, width_mm, regions)
    if sum(r['pixels'] for r in result['regions'].values()) != result['whole']['pixels']:
        raise ValueError('Main regions must account for all pixels exactly once')
    result.update(geometry=regions, geometry_source=source, limits_pct=dict(LIMITS),
                  paper_width_mm=width_mm, png_sha256=sha256(png), size_px=list(png_size(png)))
    return result


def check_space(checker, info, previews, data):
    key = 'final.strict.whitespace'
    try:
        png = max(previews, key=lambda p: png_size(p)[0])
        result = measure_figure(info, png, checker.run['canvas']['paper_width_mm'],
                                data.get('main_regions'))
    except ImportError as exc:
        checker.add(key, 'not_run', 'Install NumPy and Pillow for clear-space checks. ' + str(exc))
        return
    except (ValueError, TypeError, OSError, KeyError, AttributeError) as exc:
        checker.add(key, 'fail', 'Cannot verify main-region clear space. ' + str(exc))
        return
    warnings = result['warnings']
    checker.add(key, 'fail' if warnings else 'pass',
                ' | '.join(warnings) if warnings else
                'Within clear-space limits. Separate visual review of local gaps and legibility remains mandatory.',
                result)
    checker.add(key + '.visual', 'manual_required',
                'Verify the main regions against the paper render. Inspect the widest internal voids, '
                'legitimate empty stimuli and any attempts to mask space with decoration or added text.',
                {'geometry': result['geometry'], 'warnings': warnings}, manual=True)
