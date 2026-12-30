"""Measure clear white space on a PNG at its final paper width.

Read-only. Warnings call for a new layout trial. A blank warning list says
nothing about the content, readability or usefulness of the remaining space.
"""
import argparse
from fractions import Fraction
import json
import math
from pathlib import Path

import numpy as np
from PIL import Image


LIMITS = {'whole_ge1_pct': 17.5, 'region_ge1_pct': 20, 'whole_ge2_pct': 5}


def _horizontal_distance(ink):
    """Pixel distances to nearest ink on each row, including x=-1 and x=w."""
    w = ink.shape[1]
    x = np.arange(w, dtype=np.int32)
    left = np.where(ink, x, -1)
    right = np.where(ink, x, w)
    np.maximum.accumulate(left, axis=1, out=left)
    np.minimum.accumulate(right[:, ::-1], axis=1, out=right[:, ::-1])
    np.subtract(x, left, out=left)
    right -= x
    return np.minimum(left, right, out=left)


def _clearance(dx, radius):
    """True where no ink pixel is strictly inside the Euclidean disk.

    Compare each horizontal chord with the nearest ink on that row. This
    yields the two exact distance cutoffs without a floating-point distance
    map. A pixel exactly on the circumference still satisfies the cutoff.
    """
    limit = math.ceil(radius ** 2) - 1
    reach = math.isqrt(limit)
    if 2 * reach >= min(dx.shape):
        return np.zeros(dx.shape, dtype=bool)
    clear = dx > reach
    if reach:
        # The first rows beyond the canvas, y=-1 and y=h, are ink too.
        clear[:reach] = False
        clear[-reach:] = False
    for dy in range(1, reach + 1):
        row_clear = dx > math.isqrt(limit - dy * dy)
        clear[dy:] &= row_clear[:-dy]
        clear[:-dy] &= row_clear[dy:]
    return clear


def _region(name, box, w, h):
    if (not isinstance(name, str) or not name.strip() or
            not isinstance(box, (list, tuple)) or len(box) != 4 or
            any(type(v) not in (int, float) or not 0 <= v <= 1 for v in box)):
        raise ValueError(f'Expected a named normalized [x0,y0,x1,y1] region, got {name!r} {box!r}')
    x0, y0, x1, y1 = (round(v * n) for v, n in zip(box, (w, h, w, h)))
    if x0 >= x1 or y0 >= y1:
        raise ValueError(f'Empty or reversed pixel bounds for region {name!r}')
    return np.s_[y0:y1, x0:x1]


def analyze(png, width_mm, regions=None):
    """Measure a PNG path or stream with named normalized [x0,y0,x1,y1] boxes.

    Edges round to the nearest pixel boundary. Each box uses its full area
    as denominator and the full image as distance context. Percentages are
    unrounded values on a 0–100 scale. The outside of the image counts as ink.
    """
    if type(width_mm) not in (int, float) or not math.isfinite(width_mm) or width_mm <= 0:
        raise ValueError('width_mm must be a finite positive paper width')
    if regions is None:
        regions = {}
    if not isinstance(regions, dict):
        raise ValueError('regions must map names to normalized rectangles')

    with Image.open(png, formats=['PNG']) as src:
        w, h = src.size
        areas = {name: _region(name, box, w, h) for name, box in regions.items()}
        with src.convert('RGBA') as rgba, Image.new('RGB', src.size, 'white') as page:
            page.paste(rgba, mask=rgba.getchannel('A'))
            minimum = np.asarray(page).min(axis=2)

    px_per_mm = w / Fraction(str(width_mm))
    near_white = minimum >= 234
    dx = _horizontal_distance(~near_white)
    masks = {'white_pct': minimum == 255, 'near_white_pct': near_white,
             'ge1_pct': _clearance(dx, px_per_mm), 'ge2_pct': _clearance(dx, 2 * px_per_mm)}

    def measure(area):
        pixels = minimum[area].size
        return {'pixels': pixels, **{key: 100 * int(np.count_nonzero(mask[area])) / pixels
                                    for key, mask in masks.items()}}

    whole = measure(np.s_[:, :])
    results = {name: measure(area) for name, area in areas.items()}
    warnings = []

    def check(label, value, threshold):
        if value > threshold:
            warnings.append(f'{label} {value:.10g}% exceeds {threshold}% — repeat layout trial')

    check('whole.ge1_pct', whole['ge1_pct'], LIMITS['whole_ge1_pct'])
    check('whole.ge2_pct', whole['ge2_pct'], LIMITS['whole_ge2_pct'])
    for name, values in results.items():
        check(f'regions.{name}.ge1_pct', values['ge1_pct'], LIMITS['region_ge1_pct'])
    return {'whole': whole, 'regions': results, 'warnings': warnings}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--png', type=Path, required=True)
    parser.add_argument('--width-mm', type=float, required=True)
    parser.add_argument('--regions', type=Path, help='JSON file mapping region names to [x0,y0,x1,y1]')
    args = parser.parse_args()
    try:
        regions = json.loads(args.regions.read_text(encoding='utf-8-sig')) if args.regions else None
        print(json.dumps(analyze(args.png, args.width_mm, regions), ensure_ascii=False, indent=2))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
