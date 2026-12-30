"""Run python -B validation/test_grouping_policy.py -v. No existing files are required."""
from io import BytesIO
import json
from pathlib import Path
import sys
import unittest
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from grouping_policy import divider_candidates, layout_geometry, outcome_offsets
from workflow_common import EMU_PER_PT, NS, inspect_pptx


CANVAS = dict(width_pt=400, height_pt=300)


def mark(name, x, y, w, h, kind='sp', **fields):
    return dict(name=name, kind=kind, left_pt=x, top_pt=y, right_pt=x+w, bottom_pt=y+h, **fields)


def names(*objects):
    return [item['name'] for item in divider_candidates(objects, CANVAS)]


def grouped_example(extra=''):
    """A mirrored, doubled, quarter-turned group and one hidden group."""
    u = int(EMU_PER_PT)

    def line(i, y, head='none', anchor=''):
        return f'''<p:cxnSp><p:nvCxnSpPr><p:cNvPr id="{i}" name="Line {i}"/>
            <p:cNvCxnSpPr>{anchor}</p:cNvCxnSpPr><p:nvPr/></p:nvCxnSpPr>
            <p:spPr><a:xfrm><a:off x="{6*u}" y="{y*u}"/><a:ext cx="{18*u}" cy="0"/></a:xfrm>
            <a:prstGeom prst="line"><a:avLst/></a:prstGeom>
            <a:ln><a:headEnd type="{head}"/></a:ln></p:spPr></p:cxnSp>'''

    def group(i, hidden, content):
        return f'''<p:grpSp><p:nvGrpSpPr><p:cNvPr id="{i}" name="Group {i}" hidden="{hidden}"/>
            <p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>
            <p:grpSpPr><a:xfrm flipH="1" rot="5400000">
            <a:off x="{40*u}" y="{40*u}"/><a:ext cx="{80*u}" cy="{80*u}"/>
            <a:chOff x="0" y="0"/><a:chExt cx="{40*u}" cy="{40*u}"/>
            </a:xfrm></p:grpSpPr>{content}</p:grpSp>'''

    visible = line(3, 10) + line(4, 20, 'triangle') + line(5, 30, anchor='<a:stCxn id="3" idx="0"/>') + extra
    package = BytesIO()
    with ZipFile(package, 'w') as z:
        z.writestr('ppt/presentation.xml', f'''<p:presentation xmlns:p="{NS['p']}" xmlns:r="{NS['r']}">
            <p:sldIdLst><p:sldId id="256" r:id="r1"/></p:sldIdLst>
            <p:sldSz cx="{400*u}" cy="{300*u}"/></p:presentation>''')
        z.writestr('ppt/_rels/presentation.xml.rels',
                   '<Relationships><Relationship Id="r1" Target="slides/slide1.xml"/></Relationships>')
        z.writestr('ppt/slides/slide1.xml', f'''<p:sld xmlns:p="{NS['p']}" xmlns:a="{NS['a']}">
            <p:cSld><p:spTree>{group(2, 0, visible)}{group(6, 1, line(7, 15))}
            </p:spTree></p:cSld></p:sld>''')
    return inspect_pptx(package)


class DividerCandidatesTest(unittest.TestCase):
    def test_inspection_applies_group_transforms_visibility_and_connector_metadata(self):
        info = grouped_example()
        self.assertEqual(info['unsupported'], [])
        self.assertEqual(len(info['objects']), 4)
        result = divider_candidates(info['objects'], CANVAS)
        self.assertEqual([row['name'] for row in result], ['Line 3'])
        self.assertEqual(result[0]['parents'], ['Group 2'])
        self.assertEqual(result[0]['bbox_pt'], [100, 72, 100, 108])
        self.assertIn('vertical', result[0]['reason'])

    def test_block_arrow_follows_group_flip_turn_and_scale(self):
        u = int(EMU_PER_PT)
        info = grouped_example(f'''<p:sp><p:nvSpPr><p:cNvPr id="10" name="jump"/></p:nvSpPr>
            <p:spPr><a:xfrm><a:off x="{4*u}" y="{12*u}"/><a:ext cx="{20*u}" cy="{6*u}"/></a:xfrm>
            <a:prstGeom prst="rightArrow"/></p:spPr></p:sp>''')
        geo = layout_geometry(info['objects'], dict(CANVAS, paper_width_mm=200), 'final', [])
        arrow = next(item for item in geo['arrows'] if item['name']=='jump')
        self.assertEqual(arrow['path_mm'], 20)
        self.assertEqual(arrow['endpoints_mm'], [[45,56],[45,36]])

    def test_short_legend_and_empty_native_line(self):
        items = [mark('short', 65, 12, 1.2, 15, parents=['P', 'Legend']),
                 mark('Straight Connector 2', 18, 97, 45, 0, kind='cxnSp'),
                 mark('thin', 25, 160, 140, 1), mark('upright', 250, 20, 0, 100, kind='cxnSp')]
        result = divider_candidates(iter(items), CANVAS)
        self.assertEqual(json.loads(json.dumps(result, allow_nan=False)), result)
        self.assertEqual([row['name'] for row in result], [o['name'] for o in items])
        self.assertEqual(result[0]['parents'], ['P', 'Legend'])
        self.assertEqual((result[1]['slide'], result[1]['parents']), (1, []))
        self.assertIn('horizontal', result[1]['reason'])

    def test_cross_and_center_line_inside_frame(self):
        self.assertEqual(names(mark('frame', 10, 10, 180, 100), mark('h', 10, 60, 180, 0),
                               mark('v', 100, 10, 0, 100)), ['h', 'v'])

    def test_hidden_non_geometric_and_unmeasurable(self):
        for attrs in (dict(hidden=True), dict(text='label'), dict(text_only=True), dict(math=True),
                      dict(table=True), dict(kind='pic'), dict(kind='graphicFrame')):
            with self.subTest(attrs=attrs):
                self.assertEqual(names(mark('obj', 10, 10, 1, 100, **attrs)), [])
        self.assertEqual(names({}, mark('bad', 3, 5, float('nan'), 10), mark('dot', 2, 2, 0, 0),
                               mark('diagonal', 10, 20, 150, 100), mark('block', 5, 15, 13, 120)), [])

    def test_role_hints_and_anonymous_grid_or_path(self):
        for role in ('d_axis', 'd_gridline_3', 'b_arrow', 'a_border_left', '刻度线'):
            self.assertEqual(names(mark(role, 20, 45, 130, 1)), [])
        self.assertEqual(names(mark('g', 25, 39, 140, 0), mark('value', 1, 32, 22, 14, text='20')), [])
        self.assertEqual(names(mark('path', 35, 35, 120, 1), mark('n1', 5, 20, 30, 30),
                               mark('n2', 155, 20, 30, 30)), [])
        self.assertEqual(names(mark('a', 10, 100, 80, 1), mark('b', 22, 20, 1, 90)), [])

    def test_independent_slides_and_hidden_neighbors(self):
        for attrs in (dict(slide=2), dict(hidden=True)):
            self.assertEqual(names(mark('g', 25, 39, 140, 0, slide=1),
                                   mark('value', 1, 32, 22, 14, text='20', **attrs)), ['g'])

    def test_compact_parallel_strokes_in_a_group(self):
        self.assertEqual(names(mark('i1', 10, 12, 32, 1, parents=['Icon']),
                               mark('i2', 10, 14, 27, 1, parents=['Icon'])), [])


class LayoutGeometryTest(unittest.TestCase):
    # 10 source pt measure 1 mm on paper. Take a 1 mm measured glyph.
    canvas = dict(CANVAS, paper_width_mm=40)

    def inspect(self, *objects, icons=(), aid='final', h=1):
        result = layout_geometry(objects, self.canvas, aid, list(icons), h)
        self.assertEqual(result, json.loads(json.dumps(result, allow_nan=False)))
        return result

    def test_only_visible_separate_outcome_creates_offsets(self):
        frame = mark('b_left_enclosure', 20, 15, 130, 90)
        output = mark('b_left_output', 80, 70, 10, 20)
        for attrs in (dict(text_only=True, text=' '), dict(hidden=True),
                      dict(graphic_invisible=True), dict(off_canvas=True)):
            item = mark('b_left_outcome', 30, 110, 90, 8, **attrs)
            self.assertEqual(outcome_offsets([frame, output, item], .5), [])
        self.assertEqual(outcome_offsets([frame, output], .5), [])
        # Only one side needs a real conclusion, made of two grouped parts.
        other = mark('b_right_enclosure', 200, 15, 130, 90)
        tick = mark('check', 42, 111, 7, 7, parents=['b_left_outcome'])
        label = mark('short', 55, 112, 75, 8, parents=['b_left_outcome'], text='Valid')
        result = outcome_offsets([frame, output, other, tick, label], .5)
        self.assertEqual(result, [dict(route='b_left', slide=1, center_dx_pt=.5,
                                       gap_below_pt=3, top_pt=55.5)])

    def test_long_narrow_band_uses_cross_axis_only(self):
        a = mark('a_frame', 10, 20, 100, 100)
        for axis, x, y in [('x', 115, 20), ('y', 10, 125)]:
            peer = mark('b_frame', x, y, 100, 100)
            result = self.inspect(a, peer)['frame_gaps']
            self.assertEqual(result, [dict(axis=axis, objects=['a_frame', 'b_frame'],
                                           span_mm=10, gap_mm=.5, gap_h=.5)])
        # No false x/y clearance from disjoint projections in a diagonal.
        self.assertEqual(self.inspect(a, mark('b_frame', 135, 155, 60, 50))['frame_gaps'], [])

    def test_cumulative_distance_includes_parent_and_child_padding(self):
        result = self.inspect(mark('a_frame', 10, 10, 100, 150),
                              mark('a_child_frame', 20, 20, 80, 100),
                              mark('a_input', 30, 25, 60, 70),
                              mark('b_frame', 120, 10, 100, 150),
                              mark('b_output', 140, 25, 60, 70))
        edge = next(row for row in result['frame_gaps'] if row['objects'] == ['a_frame', 'b_frame'])
        self.assertEqual((edge['gap_h'], edge['facing_insets_mm'], edge['content_distance_h']),
                         (1, [2, 2], 5))
        self.assertIn('inspect', edge)
        self.assertNotIn('status', edge)

    def test_shrinking_alone_reveals_retained_slot(self):
        def trial(size, slot, inset):
            return self.inspect(mark('b_slot', 10, 20, slot, slot),
                                mark('b_icon', 10+inset, 20+inset, size, size),
                                icons=[dict(object='b_icon', panel='b')])
        before, partial, after = trial(50, 80, 15), trial(35, 80, 22.5), trial(35, 55, 10)
        self.assertEqual(before['frames'][0]['bbox_mm'], partial['frames'][0]['bbox_mm'])
        self.assertEqual(partial['icons'][0]['height_h'], 3.5)
        self.assertEqual(partial['icons'][0]['distances_to_frame_mm']['left'], 2.25)
        self.assertEqual(after['icons'][0]['distances_to_frame_mm']['left'], 1)
        # A remaining >3h icon is a reading question, never an automatic failure.
        self.assertIn('inspect', after['icons'][0])
        self.assertNotIn('status', after)

    def test_grouped_icon_distance_and_optional_label(self):
        result = self.inspect(mark('left', 20, 25, 5, 10, parents=['a_node']),
                              mark('right', 35, 25, 5, 10, parents=['a_node']),
                              mark('a_db', 45, 25, 8, 20),
                              mark('a_label', 55, 25, 8, 12, text='Cache'),
                              icons=[dict(object='a_node'), dict(object='a_db', label='Cache')])
        db = result['icons'][1]
        self.assertEqual(result['icon_gaps'][0]['gap_h'], .5)
        self.assertNotIn('label_object', result['icons'][0])
        self.assertEqual((db['label_object'], db['label_box_distance_h']), ('a_label', .2))

    def test_transformed_line_endpoints_and_unknown_detour(self):
        info = grouped_example()
        bent = mark('return', 2, 4, 50, 40, kind='cxnSp', has_arrow=True)
        result = self.inspect(*info['objects'], bent)['arrows']
        line = next(row for row in result if row['name'] == 'Line 4')
        self.assertEqual(line['straight_mm'], 3.6)
        self.assertEqual(line['path_mm'], 3.6)
        self.assertEqual(sorted(line['endpoints_mm']), [[8, 7.2], [8, 10.8]])
        self.assertNotIn('path_mm', result[-1])
        self.assertIn('inspect', result[-1])

    def test_native_helper_polyline_and_separate_tip(self):
        # The same 3:4 bent arrow as native_helpers.arrow, in a 2x rotated group.
        def segment(i, name, op):
            return f'''<p:sp><p:nvSpPr><p:cNvPr id="{i}" name="{name}"/></p:nvSpPr>
                <p:spPr><a:xfrm><a:off x="0" y="0"/>
                <a:ext cx="{12*int(EMU_PER_PT)}" cy="{16*int(EMU_PER_PT)}"/></a:xfrm>
                <a:custGeom><a:pathLst><a:path w="30" h="40">
                <a:moveTo><a:pt x="0" y="0"/></a:moveTo>
                <a:{op}><a:pt x="30" y="0"/></a:{op}>
                <a:lnTo><a:pt x="30" y="40"/></a:lnTo>
                </a:path></a:pathLst></a:custGeom></p:spPr></p:sp>'''
        for op in ('lnTo', 'quadBezTo'):
            info = grouped_example(segment(8, 'flow', op) + segment(9, 'flow_tip', 'lnTo'))
            result = self.inspect(*info['objects'])['arrows']
            self.assertNotIn('flow_tip', [r['name'] for r in result])
            flow = next(r for r in result if r['name'] == 'flow')
            if op == 'lnTo':
                self.assertEqual((flow['straight_mm'], flow['path_mm'], flow['segments']), (4, 5.6, 2))
            else:
                self.assertNotIn('path_mm', flow)

    def test_named_frame_segments_do_not_become_content(self):
        shapes = [mark('side1', 20, 40, 60, 0, parents=['a_frame'],
                       line_endpoints_pt=[(20, 40), (80, 40)]),
                  mark('side2', 20, 85, 60, 0, parents=['a_frame'],
                       line_endpoints_pt=[(20, 85), (80, 85)]),
                  mark('input', 30, 45, 30, 25)]
        row = self.inspect(*shapes)['frames'][0]
        self.assertEqual(row['bbox_mm'], [2, 4, 8, 8.5])
        self.assertEqual(row['content_insets_mm'], dict(top=.5, right=2, bottom=1.5, left=1))

    def test_caption_contributes_to_full_slide_but_panel_does_not_measure_margins(self):
        objects = [mark('layout_background', 0, 0, 400, 300),
                   mark('a_title', 20, 12, 50, 16, text='(a) Inputs'),
                   mark('a_frame', 15, 20, 360, 260)]
        final = self.inspect(*objects)
        self.assertEqual(final['outer_mm'], dict(top=1.2, right=2.5, bottom=2, left=1.5))
        self.assertEqual(final['captions'][0]['box_center_dy_mm'], 0)
        self.assertIsNone(self.inspect(*objects, aid='a')['outer_mm'])

    def test_no_glyph_height_guess_or_fabricated_measurement(self):
        objects = [mark('a_frame', 10, 10, 100, 200), mark('b_frame', 190, 10, 100, 200)]
        edge = self.inspect(*objects, h=None)['frame_gaps'][0]
        self.assertEqual(edge['gap_mm'], 8)
        self.assertNotIn('gap_h', edge)
        unmeasured = layout_geometry(objects, CANVAS, 'final', [])
        self.assertIn('unmeasured', unmeasured)
        self.assertIsNone(unmeasured['outer_mm'])

    def test_bounded_samples_retain_extremes(self):
        items = [mark(f'item{i}', 5*i, 10, 3, i+1) for i in range(50)]
        result = self.inspect(*items, icons=[dict(object=o['name']) for o in items])
        sizes = [i['height_mm'] for i in result['icons']]
        self.assertEqual((min(sizes), max(sizes), result['omitted']['icons']), (.1, 5, 38))


if __name__ == '__main__':
    unittest.main()
