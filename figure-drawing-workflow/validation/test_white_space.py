"""Run python -B validation/test_white_space.py. All PNGs stay in memory."""
from io import BytesIO
import json
from pathlib import Path
import sys
import unittest

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from white_space import LIMITS, analyze


def measure(image, width_mm, regions=None):
    png = BytesIO()
    image.save(png, 'PNG')
    result = analyze(png, width_mm, regions)
    json.dumps(result, allow_nan=False)
    return result


class WhiteSpaceTest(unittest.TestCase):
    def test_exact_warning_limits_and_one_pixel_over(self):
        self.assertEqual(LIMITS, {'whole_ge1_pct': 17.5, 'region_ge1_pct': 20, 'whole_ge2_pct': 5})
        # At one pixel/mm, a white 7x6 block has a 5x4 core at >=2 mm.
        # The extra 28 pixels bring >=1 mm up to 70 out of 400.
        image = Image.new('L', (40, 10))
        image.paste(255, (1, 1, 8, 7))
        image.paste(255, (12, 0, 40, 1))
        region = {'all': [0, 0, 1, 1]}
        report = measure(image, 40, region)
        self.assertEqual(report['whole']['ge1_pct'], 17.5)
        self.assertEqual(report['whole']['ge2_pct'], 5)
        self.assertEqual(report['regions']['all'], report['whole'])
        self.assertEqual(report['warnings'], [])
        image.putpixel((30, 1), 255)
        warnings = measure(image, 40, region)['warnings']
        self.assertEqual(len(warnings), 1)
        self.assertIn('whole.ge1_pct 17.75% exceeds 17.5%', warnings[0])

    def test_region_limit_and_one_pixel_over(self):
        image = Image.new('L', (20, 10))
        image.paste(255, (0, 0, 10, 2))
        regions = {'left': [0, 0, .5, 1], 'right': [.5, 0, 1, 1]}
        result = measure(image, 20, regions)
        self.assertEqual(result['regions']['left']['ge1_pct'], 20)
        self.assertEqual(result['warnings'], [])
        image.putpixel((0, 2), 255)
        warnings = measure(image, 20, regions)['warnings']
        self.assertEqual(len(warnings), 1)
        self.assertIn('regions.left.ge1_pct 21% exceeds 20%', warnings[0])

    def test_two_mm_warning_only_applies_to_whole_image(self):
        image = Image.new('L', (40, 10))
        image.paste(255, (1, 1, 8, 7))
        region = {'left': [0, 0, 0.8, 1]}
        report = measure(image, 40, region)
        self.assertEqual(report['regions']['left']['ge2_pct'], 6.25)
        self.assertEqual(report['warnings'], [])
        image.paste(255, (3, 7, 6, 8))  # clear both diagonals too, adding (4,6) to the core
        report = measure(image, 40, region)
        self.assertEqual(report['whole']['ge2_pct'], 5.25)
        self.assertEqual(len(report['warnings']), 1)
        self.assertIn('whole.ge2_pct 5.25% exceeds 5%', report['warnings'][0])

    def test_one_sparse_region_warns_despite_dense_whole_image(self):
        image = Image.new('L', (10, 10))
        image.paste(255, (0, 0, 3, 1))
        report = measure(image, 10, {'a': [0, 0, .5, .2], 'b': [.5, 0, 1, .2]})
        self.assertEqual(report['whole']['ge1_pct'], 3)
        self.assertEqual(report['regions']['a']['ge1_pct'], 30)
        self.assertEqual(report['regions']['b']['ge1_pct'], 0)
        self.assertEqual(len(report['warnings']), 1)
        self.assertIn('regions.a.ge1_pct', report['warnings'][0])

    def test_only_canvas_edges_count_as_ink_and_neighbors_cross_regions(self):
        image = Image.new('L', (10, 10), 255)
        region = {'center': [.4, .4, .6, .6]}
        report = measure(image, 5, region)
        self.assertEqual(report['whole']['ge1_pct'], 64)
        self.assertEqual(report['whole']['ge2_pct'], 16)
        self.assertEqual(report['regions']['center']['ge2_pct'], 100)
        image.putpixel((3, 4), 0)
        center = measure(image, 5, region)['regions']['center']
        self.assertEqual(center['pixels'], 4)
        self.assertEqual(center['near_white_pct'], 100)
        self.assertEqual(center['ge1_pct'], 50)
        self.assertEqual(center['ge2_pct'], 0)

    def test_euclidean_distance_includes_exact_diagonal(self):
        image = Image.new('L', (20, 20), 255)
        image.putpixel((6, 6), 0)
        # Distance from (6,6) to (9,9) is below 5, and to (10,9) exactly 5.
        boxes = {'inside': [.45, .45, .5, .5], 'on': [.5, .45, .55, .5]}
        values = measure(image, 4, boxes)['regions']
        self.assertEqual(values['inside']['ge1_pct'], 0)
        self.assertEqual(values['on']['ge1_pct'], 100)
        self.assertEqual(measure(image, 3.99, boxes)['regions']['on']['ge1_pct'], 0)

    def test_white_composite_and_rgb_minimum(self):
        image = Image.new('RGBA', (5, 1))
        image.putdata([(0, 0, 0, 0), (233, 255, 255, 255), (255, 234, 255, 255),
                       (0, 0, 0, 21), (255, 255, 233, 255)])
        whole = measure(image, 5)['whole']
        self.assertEqual(whole, dict(pixels=5, white_pct=20, near_white_pct=60,
                                     ge1_pct=60, ge2_pct=0))

    def test_invalid_width_or_region_does_not_silently_skip_measurement(self):
        image = Image.new('L', (10, 10))
        for width in (None, False, 0, -1, float('nan'), float('inf')):
            with self.subTest(width=width), self.assertRaises(ValueError):
                measure(image, width)
        for boxes in ([], {'': [0, 0, 1, 1]}, {'a': [0, 0, 1]}, {'a': [0, 1, 1, 0]},
                      {'a': [0, 0, .01, 1]}, {'a': [0, 0, 1.1, 1]}, {'a': [0, 0, True, 1]}):
            with self.subTest(boxes=boxes), self.assertRaises(ValueError):
                measure(image, 10, boxes)


if __name__ == '__main__':
    unittest.main()
