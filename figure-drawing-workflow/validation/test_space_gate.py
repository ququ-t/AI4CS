"""Verify full-canvas main regions and the automated final check."""
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace
import unittest
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from space_gate import check_space, regions_for, stacked_regions
from workflow_common import sha256


def panel(name, y, end, left=0, right=100):
    return dict(slide=1, name='Panel_'+name, top=y, bottom=end, left=left, right=right)


def structure(*groups):
    return dict(slide_count=1, height_pt=100, root_groups=list(groups))


class SpaceGateTest(unittest.TestCase):
    def test_native_three_rows_include_whole_seams(self):
        info = structure(panel('b', 22, 65), panel('c', 75, 99), panel('a', 1, 18))
        expected = {'a': [0, 0, 1, .2], 'b': [0, .2, 1, .7], 'c': [0, .7, 1, 1]}
        self.assertEqual(stacked_regions(info), expected)
        self.assertEqual(regions_for(info, expected)[0], expected)
        with self.assertRaises(ValueError):
            regions_for(info, {'all': [0, 0, 1, 1]})

    def test_shared_inset_uses_parent_edge(self):
        blocks = [panel('a', 1, 18), panel('b', 22, 50), panel('c', 51, 62, 10, 90),
                  panel('d', 75, 99)]
        self.assertEqual(len(stacked_regions(structure(*blocks))), 4)
        info = structure(*blocks, panel('layout', 25, 65))
        self.assertEqual(stacked_regions(info), {'a': [0, 0, 1, .2], 'bc': [0, .2, 1, .7],
                                                'd': [0, .7, 1, 1]})
        self.assertIsNone(stacked_regions(structure(*blocks, panel('layout', 1, 99))))

    def test_side_by_side_regions_require_full_partition(self):
        info = structure(panel('a', 1, 19), panel('b', 21, 98, 0, 50), panel('c', 21, 98, 50))
        bounds = {'head': [0, 0, 1, .2], 'left': [0, .2, .5, 1], 'right': [.5, .2, 1, 1]}
        self.assertEqual(regions_for(info, bounds)[0], bounds)
        for invalid in (None, {}, {'one': [0, 0, 1, 1]}, dict(bounds, right=[.6, .2, 1, 1]),
                        dict(bounds, right=[.4, .2, 1, 1]), dict(bounds, right=[1, .2, .5, 1]),
                        dict(bounds, right=[float('nan'), .2, 1, 1])):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                regions_for(info, invalid)

    def test_current_high_resolution_render_controls_status(self):
        calls = []
        checker = SimpleNamespace(run={'canvas': {'paper_width_mm': 100}},
                                  add=lambda *a, **kw: calls.append(a))
        with tempfile.TemporaryDirectory() as directory:
            main, small = (Path(directory)/n for n in ('native.png', 'small.png'))
            Image.new('L', (10, 10)).save(small)
            im = Image.new('L', (100, 100))
            im.paste(255, (0, 0, 25, 20))
            im.save(main)
            info = structure(panel('a', 1, 18), panel('b', 22, 68), panel('c', 72, 99))
            check_space(checker, info, [small, main], {})
            key, status, message, result = calls[0]
            self.assertEqual((key, status), ('final.strict.whitespace', 'fail'))
            self.assertEqual(result['whole']['ge1_pct'], 5)
            self.assertEqual(result['regions']['a']['ge1_pct'], 25)
            self.assertEqual(result['png_sha256'], sha256(main))
            self.assertIn('regions.a.ge1_pct', message)
            self.assertEqual(len(result['warnings']), 1)
            self.assertEqual(calls[1][1], 'manual_required')
            calls.clear()
            im.paste(0, (20, 0, 25, 20))
            im.save(main)
            check_space(checker, info, [main, small], {})
            self.assertEqual([row[1] for row in calls], ['pass', 'manual_required'])
            calls.clear()
            check_space(checker, structure(), [main], {})
            self.assertEqual(calls[0][1], 'fail')


if __name__ == '__main__':
    unittest.main()
