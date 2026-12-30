"""Validate this library offline and recheck the physical widths of its own SVGs."""
import argparse
import csv
import hashlib
import json
import re
import subprocess
import sys
import random
from collections import Counter
from pathlib import Path
import xml.etree.ElementTree as ET
from query import choose

root = Path(__file__).resolve().parent
base = root.parent
kit = base / 'performance-chart-guidance-kit' / 'performance-chart-guidance'
doc = json.loads((root / 'index.json').read_text('utf8'))
charts = doc['charts'] + doc['variants']
index = {a['id']: a for a in charts}


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    return path.read_text('utf-8-sig')


def template(x, width=None, scale=1):
    f = root / x['template']
    svg = ET.parse(f).getroot()
    # This deliberately handles only the simple, pinned SVG schema in this library.
    # Reject inherited scale/size changes rather than certifying a guess.
    for node in svg.iter():
        require('transform' not in node.attrib and not node.tag.endswith(('tspan', 'image', 'use', 'style')),
                f'{f} needs a renderer-aware check')
        require('font-size' not in node.get('style', ''), f'{f} has a CSS size override')
    w = float(svg.get('width').removesuffix('pt'))
    h = float(svg.get('height').removesuffix('pt'))
    _, _, vw, vh = map(float, svg.get('viewBox').split())
    require(abs(w/vw - h/vh) < 0.00001, 'Aspect ratio error ' + f.name)
    nodes = list(svg.iter('{http://www.w3.org/2000/svg}text'))
    require(len(nodes) == x['print_check']['text_elements'], f'Label count {f}')
    ids = [n.get('id') for n in svg.iter() if n.get('id')]
    require(len(set(ids)) == len(ids) and all(n.get('id') for n in nodes), f'ID error {f}')
    values = [round(float(n.attrib['font-size']) * (width or w) / vw * scale, 5) for n in nodes]
    return min(values), max(values)


def check():
    orig = (kit / doc['guide']).read_bytes()
    require((root / doc['guide']).read_bytes().startswith(orig) and sha(orig) == doc['original_sha256'], 'Kit text drift')
    kitdoc = json.loads(read(kit / 'index.json'))
    require(len(index) == len(charts) == 52 and len(doc['intents']) == 14, 'Chart/intent counts')
    require(doc['intents'] == kitdoc['intents'] and doc['groups'] == kitdoc['groups'], 'Intent map drift')
    require({n for v in doc['intents'] for n in v['chart_ids']} == set(index), 'Missing intent mapping')
    progress = json.loads(read(root / 'progress.json'))
    require(len(progress) == 104 and all(x['searched'] for x in progress), 'Incomplete searches')
    require(len({(x['chart_id'], x['source']) for x in progress}) == 104, 'Duplicate search')
    palette = base.parent / 'figure-drawing-workflow' / 'xhs_tonal_luxe_10cards_rgb.csv'
    colors = {r['hex'].upper() for r in csv.DictReader(read(palette).splitlines()) if r['card'].startswith('X01')}
    sizes = {row['chart_id']: row for row in csv.DictReader(read(root / 'size-check.csv').splitlines())}
    require(set(sizes) == set(index), 'Size table incomplete')
    pngs, refs, fonts = set(), [], []
    for f in root.rglob('*.png'):
        data = f.read_bytes()
        require(data.startswith(b'\x89PNG\r\n\x1a\n') and data[-8:-4] == b'IEND', f'Corrupt {f}')
        require(sha(data) not in pngs, f'Duplicate image {f}')
        pngs.add(sha(data))
    for c in charts + doc['worked_examples']:
        orig_svg = kit / 'svg' / (c['id'] + '.svg')
        require((root / c['svg']).read_bytes() == orig_svg.read_bytes(), 'Example changed ' + c['id'])
        ET.parse(orig_svg)
        a, b = c['markdown_lines']
        guide = '\n'.join(orig.decode('utf-8-sig').splitlines()[a-1:b])
        require('id="' + c['section_anchor'] + '"' in guide, 'Anchor ' + c['id'])
        if 'template' not in c:
            continue
        # Separate pages point back to the same anchors in the shared guide.
        local_guide = read(root / c['guide_path']).replace('](../../performance-chart-guidance.md#', '](#')
        require(all(v in guide and v in local_guide for v in [c['use_when'], c['required_data'], *c['draw_steps'], c['teaser'],
                                          c['experiment'], c['example'], c['check_or_switch'], c['identification']]),
                'Original description missing ' + c['id'])
        require(all(v in read(root / c['guide_path']) for v in ['example.svg', 'template.svg', 'references/index.md']),
                'Retrieval links missing ' + c['id'])
        svg = read(root / c['template'])
        require(set(re.findall(r'#[0-9A-Fa-f]{6}', svg)) <= colors, 'Off-card color ' + c['id'])
        require('DEMO-ONLY' in svg and not re.search('opacity="0[.]|Gradient', svg), 'Template appearance ' + c['id'])
        small, large = template(c)
        require(5 <= small <= large <= 8, 'Type size ' + c['id'])
        row = sizes[c['id']]
        require((small, large) == (float(row['smallest_pt']), float(row['largest_pt'])), 'Stale sizes ' + c['id'])
        w = float(row['width_pt'])
        low = float(row['min_final_width_pt'])
        high = float(row['max_final_width_pt'])
        require(0 <= round(low - w * 5 / small, 7) < .01 and
                0 <= round(w * 8 / large - high, 7) < .01, 'Width bounds ' + c['id'])
        fonts += [small, large]
        parts = json.loads(read(root / c['records']))
        for mode, part in parts.items():
            if mode not in ('teaser', 'experiments', 'appendix'):
                continue
            require(part['queries'] and part['notes'], 'Missing search log ' + c['id'])
            require(sum(r['match'] == 'strict' for r in part['items']) == c['strict_counts'][mode], 'Stale count ' + c['id'])
            for item in part['items']:
                require(item['match'] in ('strict', 'related', 'layout') and (int(item['page']) == 1) == (mode == 'teaser'), item['image'])
                require(all(item.get(k) for k in ['url', 'pdf', 'title', 'year', 'venue', 'page', 'figure']), 'Source ' + item['image'])
                r = root / c['reference_root']
                require((r / item['image']).is_file(), item['image'])
                analysis = read((root / c['records']).parent / item['analysis'])
                require(len(re.findall(r'^## ', analysis, re.M)) >= 7, 'Incomplete analysis ' + item['image'])
                refs.append(item['image'])
    print('52 charts, 55 originals, 104 searches,', len(refs), 'records,', len(pngs), 'PNG, nominal text', min(fonts), 'to', max(fonts), 'pt')


def check_usage():
    policy = doc['selection_policy']
    groups, weights = policy['groups'], policy['weights']
    less = set('02 03 04 06 09 12 15 18 19 20 24 25 26 27 28 30 31 32 33 35 36 38 41 42 44 45 46 47 48 V04'.split())
    optional = {'V01', 'V02', 'V03'}
    expected = {'less_common': less, 'supplement': optional, 'common': set(index) - less - optional}
    require(weights == {'common': 7, 'less_common': 3}, 'Group weights')
    require({name: set(ids) for name, ids in groups.items()} == expected and
            sum(map(len, groups.values())) == len(index), 'Group assignments')
    examples = read(root / policy['examples'])
    for name, ids in expected.items():
        for cid in ids:
            c = index[cid]
            require(c['usage_group'] == name and c['usage_label'] == policy['labels'][name], cid)
            guide = read(root / c['guide_path'])
            require(c['usage_label'] in guide and '#usage-weights' in guide, cid)
            if cid not in less:
                continue
            chosen = c['recommended_examples']
            require(1 <= len(chosen) <= 2, 'Example limit ' + cid)
            records = json.loads(read(root / c['records']))
            for e in chosen:
                rows = records[e['source']]['items']
                matches = [r for r in rows if r.get('recommended') and r['match'] == 'strict' and
                           root / c['reference_root'] / r['image'] == root / e['source_image']]
                require(len(matches) == 1, 'Source link ' + cid)
                item = matches[0]
                require(e['source'] in ('teaser', 'experiments') and item['page'] == e['page'] and
                        item['figure'] == e['figure'] and e['reason'] == item['recommendation_reason'] and
                        root / c['reference_root'] / item['recommended_view'] == root / e['local_png'] and
                        root / c['reference_root'] / item['analysis'] == root / e['analysis_path'], 'Mismatch ' + cid)
                require(e['reason'] in guide and e['reason'] in examples, 'Reason ' + cid)
                for key in ['local_png', 'analysis_path', 'context_path']:
                    if key in e:
                        require((root / e[key]).is_file() and e[key] in examples, 'Missing file ' + e[key])
    progress = json.loads(read(root / 'progress.json'))
    require(all(row['example_ready'] and not row['continue_search'] for row in progress), 'Stale example status')
    require(all(row['status'] == ('strict' if row['strict'] else 'optional') for row in progress), 'Source status')
    require(list(csv.DictReader(read(root / 'progress.csv').splitlines())) ==
            [{k: str(v) for k, v in row.items()} for row in progress], 'Progress CSV/JSON mismatch')

    class Ticket:
        def __init__(self, number):
            self.number = number

        def randrange(self, bound):
            require(bound == 10, 'Expected ten equal slots')
            return self.number

    for ids in [('03', '01', '02', '09'), ('07', '01', '02'), ('V04', '17')]:
        ranked = [index[i] for i in ids]
        results = Counter(choose(ranked, weights, Ticket(k))['id'] for k in range(10))
        require(results == {next(i for i in ids if i in expected[group]): w for group, w in weights.items()},
                'Incorrect group weighting or rank ' + repr(ids))
    for ids in [('05', '01'), ('09', '02'), ('V03', 'V01'), ('V04',)]:
        require(choose([index[i] for i in ids], weights, None)['id'] == ids[0], 'Single group rank')
    for ids in [[], ['V02', '01']]:
        try:
            choose([index[i] for i in ids], weights, random.Random(0))
        except ValueError:
            continue
        raise ValueError('Invalid candidate set accepted')
    pick = [sys.executable, str(root/'query.py'), '--eligible', '02,01', '--seed', '41', '--pick', '--json']
    first = subprocess.check_output(pick)
    require(len(json.loads(first)) == 1 and first == subprocess.check_output(pick), 'Seed replay')
    print('Groups 19/30/3, recommended examples, 7:3 tickets, order, exclusions and replay OK')


def scenarios():
    require('performance/index.md' in read(base / 'index.html'), 'No library entry')
    entry = read(root / 'index.md')
    scenarios = [('absolute', 'B3', '01 02 07 13 V01'), ('tradeoff', 'A4', '16 17 18'),
                 ('sensitivity', '(d)', '21 22 23 24 V02'), ('ablation', 'C3', '01 05 19 20'),
                 ('tail', 'A4', '31 32 33 34 36')]
    for tag, slot, wanted in scenarios:
        flags = ['--data', tag, '--slot', slot, '--json']
        if tag == 'absolute':
            flags += ['--backbones', 'multi', '--datasets', 'multi', '--ratio', '3']
        rows = json.loads(subprocess.check_output([sys.executable, str(root/'query.py'), *flags]))
        require({x['id'] for x in rows} == set(wanted.split()), 'Scenario: ' + tag)
        for row in rows:
            require(row['guide_path'] in entry, 'Missing guide: ' + row['guide_path'])
            require(row['strict_counts']['experiments'] > 0, 'Missing experiment: ' + row['id'])
            for mode in ('teaser', 'experiments'):
                for r in row['references'][mode]['items']:
                    require((root / r['local_png']).is_file() and (root/r['analysis_path']).is_file(), 'Missing asset')
        print(tag, slot, wanted)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--id', choices=list(index))
    parser.add_argument('--width-pt', type=float, help='Width at the first placement, in PDF points')
    parser.add_argument('--scale', type=float, default=1.0, help='Product of later scale factors only')
    args = parser.parse_args()
    if args.id:
        if args.scale <= 0 or (args.width_pt is not None and args.width_pt <= 0):
            parser.error('Positive width and scale required')
        small, large = template(index[args.id], args.width_pt, args.scale)
        ok = 5 <= small <= large <= 8
        print(args.id, small, large, 'pt', 'PASS' if ok else 'REFLOW REQUIRED')
        sys.exit(0 if ok else 1)
    check()
    check_usage()
    scenarios()
