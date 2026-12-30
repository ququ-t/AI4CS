"""Verify real, isolated PowerPoint exports without writing review decisions."""
import argparse
import json
from pathlib import Path
import sys

from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
from drawing_policy import contribution_anchors, split_scope
from strict_review import _trial
from white_space import analyze
from workflow_common import printed_fonts, sha256


def repair(folder):
    """Rebuild the bad sample from supported states, without overwriting any earlier export."""
    from contribution_visual import save
    from pptx import Presentation
    from pptx.util import Pt
    import subprocess

    folder.mkdir(parents=True, exist_ok=False)
    source = folder/'sample.pptx'
    save(source, 1)
    deck = Presentation(source)
    for shape in deck.slides[0].shapes:
        if shape.name.endswith('_number'):
            shape.left -= Pt(1.4)
        elif shape.name.endswith('_title'):
            shape.left += Pt(.9)
    deck.save(source)
    subprocess.run([sys.executable, '-B', '-X', 'utf8', ROOT/'scripts/render_pptx.py',
                    '--pptx', source, '--out-dir', folder/'render', '--artifact-id', '4',
                    '--version', 'fixture2', '--width-px', '2400', '--paper-width-px', '770',
                    '--source', Path(__file__).resolve(), '--source', Path(__file__).with_name('contribution_visual.py').resolve(),
                    '--timeout', '90'], check=True)


def verify(folder, revision=None):
    width = 154
    labels = {'left':[0, 0, .5, 1], 'right':[.5, 0, 1, 1]}
    graphic = {'contributions': {'scan': {'visual': {
        'a': ['a_scan0_pass', 'a_scan1_pass'],
        'b': ['b_join', 'b_scan0_pass', 'b_branch', 'b_q0_filter', 'b_q1_filter',
              'b_q0_result0', 'b_q1_result0']}}}}
    cases = [(i, folder/str(i)) for i in (1, 2, 3)]
    if revision:
        cases.append((4, revision))
    for case, base in cases:
        receipt_path = base/'render/render_receipt.json'
        receipt = json.loads(receipt_path.read_text(encoding='utf-8-sig'))
        assert receipt['renderer']['name'] == 'Microsoft PowerPoint COM'
        assert len(receipt['exports']) == 2
        for dependency in [*receipt['source_files'], receipt['object_report']]:
            assert sha256(dependency['path']) == dependency['sha256']
        for name in ('slide_001.png', 'slide_001_paper.png'):
            png = base/'render'/name
            trial = dict(pptx=str(base/'sample.pptx'), png=str(png), sha256=sha256(png))
            info, _ = _trial(receipt_path, trial, width*72/25.4, lambda *_: None)
        canvas = dict(width_pt=info['width_pt'], height_pt=info['height_pt'], paper_width_mm=width)
        fonts = printed_fonts(info, canvas, dict(min_font_pt=5, max_font_pt=8))
        assert not fonts['violations'] and not info['unsupported']
        assert all(not obj.get('off_canvas') for obj in info['objects'])
        buckets, unknown = split_scope(info, 'final')
        assert not unknown, unknown
        errors, _, locations = contribution_anchors(graphic, 'final', buckets, canvas)
        assert bool(errors) == (case == 3), errors
        result = analyze(base/'render/slide_001.png', width, labels)
        assert bool(result['warnings']) == (case in (2, 3)), result
        print(json.dumps(dict(case=case, native=len(info['objects']),
                              fonts_pt=[fonts['minimum_pt'], fonts['maximum_pt']],
                              positions=len(locations.get('scan', [])), paper_sha256=trial['sha256'],
                              whitespace=result), ensure_ascii=False))
    with Image.open(folder/'1/render/slide_001.png') as a, Image.open(folder/'2/render/slide_001.png') as b:
        bounds = ImageChops.difference(a.convert('RGB'), b.convert('RGB')).getbbox()
        assert bounds and bounds[3] < 65, bounds
        print('Only the caption strip differs between 1 and 2:', bounds)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    option = parser.add_mutually_exclusive_group()
    option.add_argument('--repair-out', type=Path, help='Rebuild into a new isolated folder using PowerPoint')
    option.add_argument('--verify-repair', type=Path, help='Check an existing revision without invoking PowerPoint')
    args = parser.parse_args()
    revision = args.repair_out or args.verify_repair
    if args.repair_out:
        repair(revision.resolve())
    verify(args.out.resolve(), revision.resolve() if revision else None)
