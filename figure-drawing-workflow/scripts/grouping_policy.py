"""Locate marks and measure native layout for visual inspection. Never infer meaning."""
import math
import re


# Do not exclude "Line" or "Straight Connector", common generated names for
# unattached PowerPoint lines. Role tokens are hints only for reducing noise.
_ROLE = re.compile(
    r'(?:^|[_. -])(?:[xy]?axis|ticks?|grid(?:line)?|arrow|bracket|border|frame)(?:[_. -]|\d|$)'
    r'|坐标轴|网格线|刻度线|箭头|边框|括线', re.I)
_NUMBER = re.compile(r'[+\-−]?\d+(?:[.,]\d+)?%?')


def _bounds(obj):
    # inspect_pptx has already applied all group transforms. A zero dimension
    # is common for lines, even when the rendered stroke has visible width.
    box = tuple(obj.get(k) for k in ('left_pt', 'top_pt', 'right_pt', 'bottom_pt'))
    if all(isinstance(x, (int, float)) and math.isfinite(x) for x in box):
        return box


def _along(box, vertical):
    left, top, right, bottom = box
    return (top, left, bottom, right) if vertical else box


def _likely_detail(obj, box, vertical, neighbors, tol):
    """Reduce bracket, connector, grid, axis and repeated icon strokes."""
    start, low, end, high = _along(box, vertical)
    mid = (low + high) / 2
    at_start = at_end = False
    for other, bounds in neighbors:
        if other is obj:
            continue
        a, b, c, d = _along(bounds, vertical)
        # Close, parallel strokes with a shared edge inside the same group.
        if (obj.get('parents') and obj['parents'] == other.get('parents')
                and other.get('kind') == 'sp' and not other.get('text')
                and c - a >= max(8 * (d - b), (end - start) / 2)
                and min(abs(a - start), abs(c - end)) <= tol
                and 0 < abs(mid - (b + d) / 2) <= 4 * tol):
            return True
        if not b - tol <= mid <= d + tol:
            continue
        # A number aligned with a line end suggests a tick label.
        if min(abs(start - c), abs(end - a)) <= 4 * tol and _NUMBER.fullmatch(
                (other.get('text') or '').strip()):
            return True
        # Perpendicular axes often extend just past their intersection.
        crossing = (a + c) / 2
        if (c - a <= 2 * tol and d - b >= 6 * (c - a)
                and b + tol < mid < d - tol and start < crossing < end
                and min(crossing - start, end - crossing) < (end - start) / 5):
            return True
        # Two distinct neighbors abutting the ends suggest a path or a frame.
        # A single enclosing box can itself contain a full-length divider.
        near_start = min(abs(a - start), abs(c - start)) <= tol
        near_end = min(abs(a - end), abs(c - end)) <= tol
        if near_start != near_end:
            at_start |= near_start
            at_end |= near_end
            if at_start and at_end:
                return True
    return False


def divider_candidates(objects, canvas):
    """Return JSON-ready review prompts in input order for one scoped object set.

    Bounding boxes approximate the on-slide geometry. Fragmented, tilted or
    mislabeled marks can be missed. Always inspect the rendered scope as well.
    """
    short = min(canvas['width_pt'], canvas['height_pt'])
    min_length = min(10., short * .02)  # Keep short legend separators.
    max_thickness = max(2., short * .006)
    tolerance = max(.5, short * .0025)
    slides = {}
    visible = []
    for obj in objects:
        if obj.get('hidden'):
            continue
        box = _bounds(obj)
        if box is not None:
            visible.append((obj, box))
            slides.setdefault(obj.get('slide', 1), []).append((obj, box))

    result = []
    for obj, box in visible:
        name = obj.get('name') or '(unnamed)'
        if (obj.get('kind') not in ('sp', 'cxnSp') or (obj.get('text') or '').strip()
                or obj.get('math') or obj.get('table') or obj.get('has_arrow')
                or obj.get('attached') or _ROLE.search(name)):
            continue
        width, height = box[2] - box[0], box[3] - box[1]
        thin, length = sorted((width, height))
        if obj.get('text_only') and thin > 1e-6:
            continue
        if not 0 <= thin <= max_thickness or length < max(min_length, 8 * thin):
            continue
        slide = obj.get('slide', 1)
        vertical = height > width
        if _likely_detail(obj, box, vertical, slides[slide], tolerance):
            continue
        direction = 'vertical' if vertical else 'horizontal'
        result.append(dict(name=name, slide=slide, parents=list(obj.get('parents') or []),
                           bbox_pt=[round(x, 3) for x in box],
                           reason=f'Thin {direction} mark. Check whether it only separates content.'))
    return result


# The scene parser has already applied rotations, flips and group scales.
# Name hints locate frames and outputs, not their semantic meaning.
_FRAME = re.compile(r'(?:^|[_. -])(?:enclosure|frame|border|container|slot)(?:[_. -]?\d+)?$|边框$|容器$', re.I)
_TITLE = re.compile(r'(?:^|[_. -])(?:caption|title|heading)(?:[_. -]?\d+)?$|标题$', re.I)
_SIDE = ('top', 'right', 'bottom', 'left')


def _visible(objects):
    for obj in objects:
        box = _bounds(obj)
        if obj.get('hidden') or obj.get('off_canvas') or not box or box[0] > box[2] or box[1] > box[3]:
            continue
        if box[0] == box[2] and box[1] == box[3]:
            continue
        if (obj.get('text_only') or obj.get('graphic_invisible')) and (
                not (obj.get('text') or '').strip() or (obj.get('invisible_runs') and not obj.get('run_sizes_pt'))):
            continue
        yield obj, box


def _union(boxes):
    return (min(b[0] for b in boxes), min(b[1] for b in boxes),
            max(b[2] for b in boxes), max(b[3] for b in boxes))


def outcome_offsets(objects, printed_scale):
    """Only measure real named enclosure/outcome pairs, never synthetic empty rows."""
    if not printed_scale:
        return []
    frames, outcomes = {}, {}
    for obj, box in _visible(objects):
        if box[0] == box[2] or box[1] == box[3]:
            continue
        slide, name = obj.get('slide', 1), obj.get('name') or ''
        if name.endswith('_enclosure'):
            frames.setdefault((slide, name.removesuffix('_enclosure')), []).append(box)
        for tag in [*obj.get('parents', []), name]:
            if tag.endswith('_outcome'):
                outcomes.setdefault((slide, tag.removesuffix('_outcome')), []).append(box)
                break
    measurements = []
    for (slide, prefix), items in frames.items():
        parts = outcomes.get((slide, prefix))
        if len(items) != 1 or not parts:
            continue
        frame, result = items[0], _union(parts)
        delta = (result[0] + result[2] - frame[0] - frame[2]) / 2
        measurements.append({'slide': slide, 'route': prefix,
                             'center_dx_pt': round(delta * printed_scale, 3),
                             'gap_below_pt': round((result[1] - frame[3]) * printed_scale, 3),
                             'top_pt': round(result[1] * printed_scale, 3)})
    return measurements


def _within(inner, outer):
    return (outer[0] <= inner[0] and inner[2] <= outer[2] and
            outer[1] <= inner[1] and inner[3] <= outer[3])


def _insets(inner, outer):
    return inner[1]-outer[1], outer[2]-inner[2], outer[3]-inner[3], inner[0]-outer[0]


def _neighbors(boxes):
    """Nearest forward neighbor whose orthogonal projection overlaps.

    A tall vertical corridor separates left and right objects along x.
    Orthogonal extent never enters the gap calculation. Non-axis-aligned
    paths and irregular outlines require a rendered cross-section.
    """
    for axis in (0, 1):
        cross = 1 - axis
        ordered = sorted(boxes.items(), key=lambda item: item[1][axis])
        for name, box in ordered:
            for peer, other in ordered:
                gap = other[axis] - box[axis+2]
                span = min(box[cross+2], other[cross+2]) - max(box[cross], other[cross])
                if gap >= 0 and span > 0:
                    yield name, peer, axis, gap, span
                    break


def layout_geometry(objects, canvas, aid, icons, h_mm=None):
    """Advisory measurements for one saved slide. Never infer acceptance.

    Report transformed outer boxes in paper mm. These cannot see true glyph
    contours, transparent padding, occlusion, chart semantics or curved paths.
    Supply a measured glyph height only from the matching rendered evidence.
    """
    report = dict(basis='Single-slide native bounding boxes at paper width. '
                  'Verify contours, intervening objects, role, routing and any trial on the export.',
                  h_mm=None, outer_mm=None, frames=[], frame_gaps=[], icons=[], icon_gaps=[],
                  arrows=[], captions=[], omitted={})
    width, height, paper = (canvas.get(k) for k in ('width_pt', 'height_pt', 'paper_width_mm'))
    if not all(type(v) in (int, float) and math.isfinite(v) and v > 0 for v in (width, height, paper)):
        report['unmeasured'] = 'Verify actual canvas and paper width before measuring.'
        return report
    scale = paper / width
    report['paper_mm_per_pt'] = scale
    if type(h_mm) in (int, float) and math.isfinite(h_mm) and h_mm > 0:
        report['h_mm'] = h_mm
    else:
        h_mm = None

    def mm(v):
        return round(v * scale, 4)

    def location(box):
        return [mm(v) for v in box]

    def sides(inner, outer):
        return dict(zip(_SIDE, location(_insets(inner, outer))))

    def sample(key, rows, size):
        # Keep both extremes for tight as well as loose arrangements.
        if len(rows) > 12:
            rows.sort(key=size)
            report['omitted'][key] = len(rows) - 12
            rows = rows[:4] + rows[-8:]
        report[key] = rows

    def relative(row, key, size):
        if h_mm:
            row[key + '_h'] = round(size * scale / h_mm, 3)

    visible = list(_visible(objects))
    if not visible or len({obj.get('slide', 1) for obj, _ in visible}) > 1:
        report['unmeasured'] = 'Requires a nonempty, single native page.'
        return report

    page = (0, 0, width, height)
    content, titles, paths, bounds = [], [], [], []
    frames, groups, graphic, labels, frame_segments = {}, {}, {}, {}, {}
    # The native helper creates a separate arrowhead named <shaft>_tip.
    names = {obj.get('name') for obj, _ in visible}
    icon_names = {i['object']: i.get('label') for i in (icons if isinstance(icons, list) else [])
                  if isinstance(i, dict) and isinstance(i.get('object'), str)
                  and (aid == 'final' or i.get('panel', aid) == aid)}
    for obj, box in visible:
        name, parents = obj.get('name') or '(unnamed)', obj.get('parents', [])
        text = (obj.get('text') or '').strip()
        if (not text and not obj.get('has_arrow') and box == page
                and not _FRAME.search(name)):
            # A full-page background cannot demonstrate a zero paper margin.
            continue
        bounds.append(box)
        frame = next((tag for tag in reversed(parents) if _FRAME.search(tag)), None)
        if name.endswith('_tip') and name[:-4] in names and not text:
            continue  # The tip affects the outer margin but not the length of the shaft.
        if (frame and not text and not obj.get('has_arrow') and not obj.get('attached') and name+'_tip' not in names
                and (obj.get('line_path_pt') or obj.get('line_endpoints_pt'))):
            frame_segments.setdefault(frame, []).append(box)
        elif (obj.get('has_arrow') or obj.get('attached') or obj.get('kind') == 'cxnSp'
              or name + '_tip' in names):
            path = dict(name=name, bbox_mm=location(box))
            points = obj.get('line_endpoints_pt') or obj.get('line_path_pt')
            if points:
                endpoints = (points[0], points[-1])
                distance = sum(math.dist(a, b) for a, b in zip(points, points[1:]))
                path.update(endpoints_mm=[location(pt) for pt in endpoints], segments=len(points)-1,
                            straight_mm=mm(math.dist(*endpoints)), path_mm=mm(distance))
                relative(path, 'path', distance)
            else:
                path['inspect'] = 'Read endpoints, turns and actual path on export.'
            paths.append(path)
        elif _FRAME.search(name) and not text:
            groups.setdefault(name, []).append(box)
        elif _TITLE.search(name) and text:
            titles.append((name, box))
        elif box[2] > box[0] and box[3] > box[1]:
            content.append((name, box))
            if text:
                labels.setdefault(text, []).append((name, box))
            elif not obj.get('graphic_invisible'):
                for tag in (name, *parents):
                    if tag in icon_names:
                        graphic.setdefault(tag, []).append(box)
    if aid == 'final' and bounds:
        report['outer_mm'] = sides(_union(bounds), page)
    sample('arrows', paths, lambda p: p.get('path_mm', -1))

    # Aggregate actual content within the frame, ignoring nested frame strokes.
    # Thus a parent inset spans both the parent and child padding together.
    inside = {}
    rows = []
    for name, segments in frame_segments.items():
        if len(segments) > 1 and name not in groups:
            groups[name] = [_union(segments)]
    for name, parts in groups.items():
        if len(parts) != 1:
            continue  # duplicate names cannot identify distinct containers
        box = parts[0]
        if box[0] >= box[2] or box[1] >= box[3]:
            continue
        frames[name] = box
        members = [b for _, b in content if _within(b, box)]
        item = dict(name=name, bbox_mm=location(box), content_insets_mm=None)
        if members:
            inside[name] = _union(members)
            item['content_insets_mm'] = sides(inside[name], box)
        rows.append(item)
    sample('frames', rows, lambda r: max((r['content_insets_mm'] or {}).values(), default=-1))

    def gaps(boxes, frame=False):
        results = []
        for a, b, axis, gap, span in _neighbors(boxes):
            item = dict(objects=[a, b], axis='xy'[axis], gap_mm=mm(gap), span_mm=mm(span))
            relative(item, 'gap', gap)
            if frame and a in inside and b in inside:
                outgoing = boxes[a][axis+2] - inside[a][axis+2]
                incoming = inside[b][axis] - boxes[b][axis]
                net = outgoing + gap + incoming
                item.update(facing_insets_mm=location((outgoing, incoming)), content_distance_mm=mm(net))
                relative(item, 'content_distance', net)
            if h_mm and item.get('content_distance_h', item['gap_h']) >= 2:
                item['inspect'] = 'Check function and any loss from reducing this clearance.'
            results.append(item)
        return results

    sample('frame_gaps', gaps(frames, True), lambda r: r.get('content_distance_mm', r['gap_mm']))
    icon_boxes = {name: _union(parts) for name, parts in graphic.items()}
    rows = []
    for name, box in icon_boxes.items():
        size = box[3] - box[1]
        row = dict(name=name, bbox_mm=location(box), height_mm=mm(size))
        relative(row, 'height', size)
        if h_mm and row['height_h'] > 3:
            row['inspect'] = 'If this is an ordinary identifier, compare a smaller reflow at the same font.'
        label = icon_names[name]
        if isinstance(label, str) and len(labels.get(label, [])) == 1:
            target, other = labels[label][0]
            separation = math.hypot(*(max(0, box[i]-other[i+2], other[i]-box[i+2]) for i in (0, 1)))
            row.update(label_object=target, label_box_distance_mm=mm(separation))
            relative(row, 'label_box_distance', separation)
        enclosing = [k for k, b in frames.items() if _within(box, b)]
        if enclosing:
            closest = min(enclosing, key=lambda k: sum(_insets(box, frames[k])))
            row.update(frame=closest, distances_to_frame_mm=sides(box, frames[closest]))
        rows.append(row)
    sample('icons', rows, lambda r: r['height_mm'])
    sample('icon_gaps', gaps(icon_boxes), lambda r: r['gap_mm'])

    captions = []
    for name, box in titles:
        row = dict(name=name, bbox_mm=location(box))
        overlapping = [k for k, b in frames.items() if b[0] <= (box[0]+box[2])/2 <= b[2]]
        if overlapping:
            center = (box[1] + box[3]) / 2
            near = min(overlapping, key=lambda k: abs(center - frames[k][1]))
            row.update(nearest_frame=near, box_center_dy_mm=mm(center - frames[near][1]))
        captions.append(row)
    sample('captions', captions, lambda r: abs(r.get('box_center_dy_mm', 0)))
    return report

