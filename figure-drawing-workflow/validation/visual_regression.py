"""Standalone visual fixtures. No manuscript, run, review or approval is created.

Run with the project Python and --out NEW_DIRECTORY. Shapes, comparisons and
numbers here are synthetic tests. A reader should see the exports before the key.
"""
import argparse
from pathlib import Path
import subprocess
import sys

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE as S
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.util import Pt

WIDTH = 154 * 72 / 25.4
COLORS = ['3B1022','713E50','A56778','C997A3','E9D5DB','2E4352','526879',
          '8FA4B3','C4CFD6','B59467','D5B78C','EFE2CE']


def save(path, case):
    deck = Presentation()
    loose = case == 1
    adverse = case == 3
    height = {1: 104, 2: 76, 3: 99, 4: 76, 5: 76, 6: 76, 7: 76, 8: 76, 9: 76}[case]
    deck.slide_width, deck.slide_height = Pt(WIDTH), Pt(height)
    shapes = deck.slides.add_slide(deck.slide_layouts[6]).shapes

    def ink(index):
        return RGBColor.from_string(COLORS[index])

    def shape(name, kind, x, y, w, h, fill, edge=None):
        obj = shapes.add_shape(kind, *map(Pt, (x,y,w,h)))
        obj.name = name
        if fill is None:
            obj.fill.background()
        else:
            obj.fill.solid()
            obj.fill.fore_color.rgb = ink(fill)
        if edge is None:
            obj.line.fill.background()
        else:
            obj.line.color.rgb, obj.line.width = ink(edge), Pt(.7)
        return obj

    def label(name, value, x, y, w, size=6.5, bold=False):
        obj = shapes.add_textbox(*map(Pt, (x,y-5,w,10)))
        obj.name = name
        tf = obj.text_frame
        tf.auto_size = MSO_AUTO_SIZE.NONE
        tf.word_wrap = False
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        para = tf.paragraphs[0]
        para.alignment = PP_ALIGN.CENTER
        run = para.add_run()
        run.text = value
        run.font.name, run.font.size, run.font.bold = 'Arial', Pt(size), bold
        run.font.color.rgb = ink(5)

    def frame(prefix, left, right, name, span):
        shape(prefix+'_frame', S.ROUNDED_RECTANGLE, left,8,right-left,height-13,None,7)
        # A real break in the top outline keeps the embedded caption legible.
        from pptx.oxml.xmlchemy import OxmlElement
        obj = shapes[-1]
        node = OxmlElement('a:gd')
        node.set('name','adj')
        node.set('fmla','val 7000')
        obj._element.spPr.prstGeom.find('{http://schemas.openxmlformats.org/drawingml/2006/main}avLst').append(node)
        backing = shape(prefix+'_cutout', S.RECTANGLE, left+9,5,span,6,None)
        backing.fill.solid()
        backing.fill.fore_color.rgb = RGBColor(255,255,255)
        label(prefix+'_title', name,left+9,8,span,7.4,True)

    if case == 4:
        label('measure_only','Hg',170,32,90)
    elif case == 9:
        for i in range(3):
            shape(f'b_in{i}', S.OVAL,103+32*i,25,10,10,1 if i!=1 else 8)
        shape('b_move', S.RIGHT_ARROW,187,26,70,8,6)
        for i in range(2):
            shape(f'b_out{i}',S.OVAL,267+32*i,25,10,10,1)
        label('b_action','Filter',194,43,56)
    elif case == 5:
        for i in range(3):
            shape(f'b_in{i}', S.OVAL,160+17*i,25,10,10,1 if i!=1 else 8)
        shape('b_move', S.RIGHT_ARROW,209,26,20,8,6)
        for i in range(2):
            shape(f'b_out{i}',S.OVAL,234+17*i,25,10,10,1)
    elif case in (7, 8):
        # Independent tests of an aligned comparison and of gratuitous judgments.
        frame('layout',5,WIDTH-5,'(a) Output comparison',103)
        for j,kind in enumerate([S.OVAL,S.DIAMOND,S.ISOSCELES_TRIANGLE]):
            shape(f'a_input{j}',kind,183+25*j,16,14,12,1)
        for i, cx in enumerate([97, WIDTH-97]):
            shape(f'b_link{i}', S.LEFT_RIGHT_ARROW if case == 8 else
                  (S.LEFT_ARROW if i==0 else S.RIGHT_ARROW),162 if i==0 else 255,19,17,6,6)
            y = 40 if case == 7 else 36
            shape(f'b_{i}_enclosure', S.FOLDED_CORNER,cx-60,y-22,120,42,11,9)
            label(f'b_{i}_name', 'A' if not i else 'B',cx-12,y-13,24)
            for j,kind in enumerate([S.OVAL,S.DIAMOND,S.ISOSCELES_TRIANGLE]):
                if i == 0 and j == 1:
                    continue
                shape(f'b_{i}_{j}',kind,cx-31+25*j,y-3,14,12,1)
            if case == 8:
                label(f'b_{i}_outcome','Failure' if i==0 else 'Best',cx-25,60,50)
    else:
        frame('layout',5,272,'(a) Selection',58)
        if case == 6:
            frame('d',280,WIDTH-5,'(b) Peak memory vs. A',94)
        else:
            frame('d',280,WIDTH-5,'(b) Comparison',68)
        cy = height/2 + 1
        if case == 6:
            shape('a_store', S.CAN, 32,cy-8,16,16,8,5)
            shape('a_arrow',S.RIGHT_ARROW,54,cy-3,23,6,6)
            shape('b_pass',S.RIGHT_ARROW,144,cy-3,22,6,6)
            shape('b_target', S.FOLDED_CORNER,171,cy-16,82,32,11,9)
            for i,kind in enumerate([S.OVAL,S.DIAMOND,S.ISOSCELES_TRIANGLE]):
                for j in range(2):
                    chosen = (i+j)%2==0
                    shape(f'a_item{i}{j}', kind,82+i*20,cy-14+j*17,13,11,1 if chosen else 8,1 if chosen else 7)
                shape(f'b_selected{i}',kind,180+20*i,cy-5,13,11,1,1)
        elif adverse:
            for i in range(2):
                shape(f'a_store{i}', S.CAN,17+38*i,cy-15,28,30,8,5)
            shape('b_in',S.RIGHT_ARROW,90,cy-4,41,8,6)
            shape('b_filter', S.TRAPEZOID,136,cy-16,37,21,1).rotation = 180
            shape('b_spout', S.RECTANGLE,151,cy+3,7,10,1)
            label('b_action','Filter',132,cy+22,45)
            shape('b_out',S.RIGHT_ARROW,185,cy-4,41,8,6)
            shape('b_ok',S.DIAMOND,233,cy-10,22,22,5)
        else:
            n = 33 if loose else 14
            shape('a_store',S.CAN,18,cy-n/2,n,n,8,5)
            if loose:
                label('a_identity','Database',13,cy+25,42)
                label('b_action','Filter',91,cy+25,60)
                label('b_result','Selected items',186,cy+25,58)
            ix = 93 if loose else 56
            shape('a_arrow',S.RIGHT_ARROW,22+n,cy-3,ix-26-n,6,6)
            for i,kind in enumerate([S.OVAL,S.DIAMOND,S.ISOSCELES_TRIANGLE]):
                for j in range(2):
                    chosen = (i+j)%2==0
                    x,y = ix+i*19, cy-14+j*17
                    shape(f'a_item{i}{j}',kind,x,y,12,11,1 if chosen else 8,1 if chosen else 7)
                shape(f'b_selected{i}',kind,(188 if loose else 143)+19*i,cy-5,12,11,1,1)
            shape('b_pass',S.RIGHT_ARROW,ix+54,cy-3,(184 if loose else 139)-ix-54,6,6)
            if not loose:
                shape('b_next',S.RIGHT_ARROW,199,cy-3,18,6,6)
                shape('b_target',S.FOLDED_CORNER,224,cy-12,29,24,11,9)
                for i,kind in enumerate([S.OVAL,S.DIAMOND,S.ISOSCELES_TRIANGLE]):
                    shape(f'b_inside{i}',kind,227+i*7,cy-3,5,5,1)
        if not adverse and case != 6:
            label('d_metric','Peak memory vs. A',284,cy-16,142,6.5,True)
        for i, value in enumerate([1,2,4]):
            y=cy-6+i*10
            label(f'd_name{i}',chr(65+i),287,y,13)
            shape(f'd_bar{i}',S.RECTANGLE,304,y-2.6,23*value,5.2,5 if i==0 else 2)
            label(f'd_value{i}',str(value)+'×',305+23*value,y,18,6.5,True)
    deck.save(path)


def verify_exports(folder, revision=None):
    """Read back synthetic, native exports with production checks. No approvals."""
    import json
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
    from check_figure import Checker
    from grouping_policy import layout_geometry, outcome_offsets
    from strict_review import _mask, _trial, compare_trials, label_checks, validate_h
    from workflow_common import sha256

    files, native = {}, {}
    revision = revision or folder
    cfg = dict(style=dict(font_sizes_pt=dict(label=6.5)))
    checker = Checker(cfg, folder/'fixture.json', 'b', 'draft')
    for n in range(1, 9):
        root = (folder if n <= 5 else revision)/str(n)
        png = root/'render/slide_001.png'
        files[n] = dict(pptx=str(root/'fixture.pptx'), png=str(png), sha256=sha256(png))
        for preview in (png, root/'render/slide_001_paper.png'):
            native[n], _ = _trial(checker.run_path, dict(files[n], png=str(preview), sha256=sha256(preview)),
                                   WIDTH, lambda key, path: checker.require_file(f'{n}.{preview.stem}.{key}', str(path)))
    assert all(c['status']=='pass' for c in checker.checks)
    mask = _mask(Path(files[4]['png']), files[4]['sha256'])
    bbox = mask.getbbox()
    data = dict(labels={}, pptx_sha256=sha256(Path(files[5]['pptx'])), h_label='Hg',
                h_mm=(bbox[3]-bbox[1])*154/mask.width,
                h_reference=dict(files[4], mode='sample', font='Arial', weight='regular'))
    h = validate_h(checker, data, 'b', native[5], 154)
    assert not label_checks(native[5], data)
    changes = compare_trials(native[1], native[2])
    assert set(changes['before_only']) == {'a_identity','b_action','b_result'}
    assert not outcome_offsets(native[7]['objects'], 1)
    outcomes = outcome_offsets(native[8]['objects'], 1)
    assert len(outcomes) == 2, outcomes
    geometry = {}
    for n in (1,2,6):
        slide = native[n]
        geo = layout_geometry(slide['objects'], dict(width_pt=slide['width_pt'],height_pt=slide['height_pt'],
                              paper_width_mm=154), 'final', [dict(object='a_store',panel='a')], h)
        assert len(geo['arrows']) == (3 if n == 2 else 2)
        geometry[n] = dict(outer_mm=geo['outer_mm'], store=geo['icons'],
                           arrows_mm={a['name']: a['path_mm'] for a in geo['arrows']})
    print(json.dumps(dict(exports=16, sample_h_mm=h, trials=changes, geometry=geometry,
                          outcomes_8=outcomes, review='Manual reading required'), ensure_ascii=False, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--cases', type=int, nargs='+', choices=range(1,10), default=range(1,10))
    parser.add_argument('--powershell', help='Pass the installed host path to the project renderer')
    parser.add_argument('--verify', action='store_true', help='Read back existing exports without rendering')
    parser.add_argument('--revision', type=Path, help='Optional separate output directory for cases 6–8')
    args = parser.parse_args()
    folder = args.out.resolve()
    if args.verify:
        return verify_exports(folder, args.revision.resolve() if args.revision else folder)
    folder.mkdir(parents=True, exist_ok=False)
    for case in args.cases:
        panel = folder/str(case)
        panel.mkdir()
        file = panel/'fixture.pptx'
        save(file, case)
        binding = ['--artifact-id', f'case{case}']
        if case == 5:
            caption = panel/'caption.txt'
            caption.write_text('Synthetic object-tracking test. Only the two dark circles remain on the right.\n',
                               encoding='utf-8')
            binding = ['--artifact-id', 'b', '--source', str(Path(__file__).resolve()), '--caption', str(caption)]
        subprocess.run([sys.executable,'-B','-X','utf8',str(Path(__file__).resolve().parents[1]/'scripts/render_pptx.py'),
                        '--pptx',str(file),'--out-dir',str(panel/'render'),'--version','fixture',
                        *binding,'--width-px','2400','--paper-width-px','770',
                        '--timeout','90', *(['--powershell', args.powershell] if args.powershell else [])],check=True)


if __name__ == '__main__':
    main()
