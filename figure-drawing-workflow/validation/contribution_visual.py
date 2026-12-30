"""Render isolated examples for contribution-reading tests, never a manuscript run.

One synthetic data snapshot S contains three circles and three diamonds.
Two read requests keep separate filters and result sets. Changing the number
of passes does not establish a speedup. Case 1 shows the mechanism. Case 2
withholds the descriptive captions while preserving all content anchors.
Case 3 is intentionally misleading and must be rejected. Do not send the key,
the PPTX or neighboring files to the reader before the original response.
"""
import argparse
import csv
import math
from pathlib import Path
import subprocess
import sys

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE as S
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.util import Pt


ROOT = Path(__file__).resolve().parents[1]
WIDTH, HEIGHT = 154 * 72 / 25.4, 72.6
with (ROOT/'xhs_tonal_luxe_10cards_rgb.csv').open(encoding='utf-8-sig') as table:
    CARD = {int(r['index']): RGBColor.from_string(r['hex'].strip('#'))
            for r in csv.DictReader(table) if r['card'].startswith('X01 ')}


def save(path, case):
    deck = Presentation()
    deck.slide_width, deck.slide_height = Pt(WIDTH), Pt(HEIGHT)
    items = deck.slides.add_slide(deck.slide_layouts[6]).shapes

    def paint(obj, name, fill=None, edge=None, stroke=.65):
        obj.name = name
        obj.shadow.inherit = False
        if fill is None:
            obj.fill.background()
        else:
            obj.fill.solid()
            obj.fill.fore_color.rgb = CARD[fill]
        if edge is None:
            obj.line.fill.background()
        else:
            obj.line.color.rgb, obj.line.width = CARD[edge], Pt(stroke)
        return obj

    def box(name, kind, x, y, w, h, fill, edge=None):
        return paint(items.add_shape(kind, *map(Pt, (x, y, w, h))), name, fill, edge)

    def polygon(name, points, fill=None, edge=None, stroke=.7):
        values = [(round(x*100), round(y*100)) for x, y in points]
        builder = items.build_freeform(*values[0], scale=Pt(.01))
        builder.add_line_segments(values[1:], close=fill is not None)
        return paint(builder.convert_to_shape(), name, fill, edge, stroke)

    def text(name, value, x, y, width, size=6.4, color=5, bold=False):
        obj = items.add_textbox(*map(Pt, (x-width/2, y-5, width, 10)))
        obj.name = name
        tf = obj.text_frame
        tf.auto_size, tf.word_wrap = MSO_AUTO_SIZE.NONE, False
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        paragraph = tf.paragraphs[0]
        paragraph.alignment = PP_ALIGN.CENTER
        run = paragraph.add_run()
        run.text = value
        run.font.name, run.font.size, run.font.bold = 'Arial', Pt(size), bold
        run.font.color.rgb = CARD[color]

    def arrow(name, x, y, end_x, end_y, color=6, width=1.4):
        # A single editable outline, including the head, in source points.
        length = math.hypot(end_x-x, end_y-y)
        dx, dy = (end_x-x)/length, (end_y-y)/length
        shaft, head = width/2, width*1.8
        verts = [(0,-shaft), (length-4,-shaft), (length-4,-head), (length,0),
                 (length-4,head), (length-4,shaft), (0,shaft)]
        polygon(name, [(x+dx*t-dy*q,y+dy*t+dx*q) for t,q in verts], color)

    def marker(name, cx, cy, lane, size=6):
        kind = S.OVAL if lane == 0 else S.DIAMOND
        box(name, kind, cx-size/2, cy-size/2, size, size, (1,5)[lane])

    def panel(prefix, left, shared):
        tag = '(b)' if shared else '(a)'
        title = ('Shared Scan' if shared else 'Repeated Scans')
        if case == 3:
            title = 'Our Model' if shared else 'Baseline'
        # Keep an actual gap in the native frame. The ablation only removes text.
        edges = [(left+6,12), (left+204,12), (left+204,63.5), (left+6,63.5)]
        contour = [(left+9,6)]
        for (cx,cy), origin in zip((edges[0],edges[3],edges[2],edges[1]), (270,180,90,0)):
            for step in range(7):
                theta = math.radians(origin-step*15)
                contour.append((cx+6*math.cos(theta),cy+6*math.sin(theta)))
        title_w = (54 if shared else 46) if case == 3 else (62 if shared else 75)
        contour.append((left+9+title_w,6))
        polygon(prefix+'_frame', contour, edge=7)
        text(prefix+'_number',tag,left+17,6,13,7.7,5,True)
        if case != 2:
            text(prefix+'_title',title,left+22+(title_w-17)/2,6,title_w-17,7.7,5,True)
        if case == 3:
            # Negative control. The same generic path cannot establish a timing difference.
            box(prefix+'_store',S.CAN,left+23,20,40,43,8,6)
            arrow(prefix+'_link',left+70,41,left+95,41,6,2.6)
            net = [[(left+x, y) for y in ys] for x,ys in
                   [(104,[29,41,53]),(121,[23,35,47,59]),(138,[29,41,53])]]
            for j, layer in enumerate((net[0],net[2])):
                for k, xy in enumerate(layer):
                    for n, hidden in enumerate(net[1]):
                        polygon(f'{prefix}_wire{j}_{k}_{n}',[xy,hidden],edge=7,stroke=.6)
            for j, layer in enumerate(net):
                for k, (x,y) in enumerate(layer):
                    box(f'{prefix}_node{j}_{k}',S.OVAL,x-3.8,y-3.8,7.6,7.6,1 if j==1 else 5)
            arrow(prefix+'_out',left+147,41,left+159,41)
            text(prefix+'_claim','2× Speedup' if shared else '1×',left+182,41,45,7.5,1,True)
            return

        for k,(title, cx, width) in enumerate([('Read requests',26,50),('Data snapshot S',83,58),
                                              ('Per-request filter',137,56),('Results',185,35)]):
            text(f'{prefix}_key{k}',title,left+cx,15.5,width,6.5,5,True)
        # The same symbols and order encode the same immutable snapshot.
        for k, y in enumerate([43.5] if shared else [30.5,56.5]):
            base = f'{prefix}_scan{k}'
            box(base,S.ROUNDED_RECTANGLE,left+54,y-11,58,22,None,6)
            for j, lane in enumerate((0,1,1,0,0,1)):
                marker(f'{base}_row{j}',left+61+8.8*j,y-3.8,lane,6.5)
            arrow(base+'_pass',left+58,y+5,left+108,y+5,1,1.65)
        if shared:
            arrow(prefix+'_join',left+46,43.5,left+53,43.5)
            polygon(prefix+'_branch',[(left+113,43.5),(left+119,43.5)],edge=6,stroke=1.4)
        for lane, y in enumerate((30.5,56.5)):
            base = f'{prefix}_q{lane}'
            color = (1,5)[lane]
            box(base,S.ROUNDED_RECTANGLE,left+5,y-9.5,35,19,(4,8)[lane])
            text(base+'_name','AB'[lane],left+15,y,12,7.5,color,True)
            marker(base+'_query',left+30,y,lane,8.5)
            if shared:
                polygon(base+'_in',[(left+40,y),(left+46,y),(left+46,43.5)],edge=color,stroke=1.4)
                polygon(base+'_split',[(left+119,43.5),(left+119,y)],edge=6,stroke=1.4)
                arrow(base+'_out',left+119,y,left+127,y,6)
            else:
                arrow(base+'_in',left+42,y,left+52,y,color)
                arrow(base+'_out',left+114,y,left+126,y,6)
            funnel = [(129,-7),(145,-7),(139,1),(139,7),(135,7),(135,1)]
            polygon(base+'_filter',[(left+x,y+dy) for x,dy in funnel],color)
            arrow(base+'_next',left+148,y,left+159,y,color)
            box(base+'_set',S.ROUNDED_RECTANGLE,left+161,y-9.5,44,19,(4,8)[lane])
            text(base+'_receiver','AB'[lane],left+168,y,12,7.5,color,True)
            for j in range(3):
                marker(f'{base}_result{j}',left+179+9*j,y,lane,6.6)

    panel('a',4,False)
    panel('b',WIDTH-214,True)
    deck.save(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True, help='Fresh isolated folder')
    parser.add_argument('--powershell', type=Path)
    args = parser.parse_args()
    root = args.out.resolve()
    root.mkdir(parents=True, exist_ok=False)
    for case in (1,2,3):
        directory = root/str(case)
        directory.mkdir()
        source = directory/'sample.pptx'
        save(source, case)
        subprocess.run([sys.executable, '-B','-X','utf8',ROOT/'scripts/render_pptx.py',
                        '--pptx',source,'--out-dir',directory/'render','--artifact-id',str(case),
                        '--version','fixture','--width-px','2400','--paper-width-px','770',
                        '--source',Path(__file__).resolve(),'--timeout','90',
                        *(['--powershell',args.powershell] if args.powershell else [])], check=True)


if __name__ == '__main__':
    main()
