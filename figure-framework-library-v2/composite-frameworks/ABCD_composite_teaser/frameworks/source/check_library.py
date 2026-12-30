"""Read-only integrity check of the distributed library. No renderer or packages required."""
from pathlib import Path
from collections import Counter
import argparse, hashlib, json, zipfile
from xml.etree import ElementTree as ET
BASE = Path(__file__).resolve().parents[2]
P = '{http://schemas.openxmlformats.org/presentationml/2006/main}'
A = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
S = '{http://www.w3.org/2000/svg}'

def load(p):
    return json.loads(p.read_text(encoding='utf-8-sig'))

def check(ok, what):
    if not ok:
        raise ValueError(str(what))

def fingerprint(p, expected):
    check(hashlib.sha256(p.read_bytes()).hexdigest()==expected, f'Changed content: {p}')

def inspect(item):
    files = {k:BASE/v for k,v in item['files'].items()}
    for ext, path in files.items():
        fingerprint(path,item['sha256'][ext])
    with zipfile.ZipFile(files['pptx']) as z:
        check(z.testzip() is None, files['pptx'])
        check(len([f for f in z.namelist() if f.startswith('ppt/slides/slide') and f.endswith('.xml')])==1, 'Expected one slide')
        root=ET.fromstring(z.read('ppt/slides/slide1.xml'))
    svg=ET.parse(files['svg']).getroot()
    check(not root.findall('.//'+P+'pic') and not svg.findall('.//'+S+'image'), 'Unexpected raster image')
    def name(s):
        return s.find('.//'+P+'cNvPr').get('name')
    shapes=list(root.iter(P+'sp'))
    groups=[name(o) for o in root.iter(P+'grpSp')]
    text={name(o):''.join(t.text or '' for t in o.iter(A+'t')) for o in shapes if o.find('.//'+A+'t') is not None}
    ids=[o.get('id') for o in svg.iter()]
    check(len(shapes)==item['verification']['native_shapes']==len({name(o) for o in shapes}), item['id'])
    check(text=={v.get('id'):v.text for v in svg.iter(S+'text')}, 'Text mismatch')
    check(len(ids)==len(set(ids)) and set(ids)==set(groups)|{name(o) for o in shapes}|{item['id'],'canvas_background'},'ID mismatch')
    states=[s for name_,s in text.items() if name_.startswith('c_state_')]
    check(len(states)==item['verification']['capability_cells'] and all(s=='·' for s in states),'Unexpected capability states')
    print(item['id'],len(shapes),'native objects,',len(text),'texts')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--project',type=Path,help='Optional original project root for verifying historical files')
    args=p.parse_args()
    m=load(BASE/'manifest.json')
    for entry in m['entries']:
        inspect(entry)
    hashes=set()
    origins={}
    for section in m['reference_sets']:
        index=BASE/section['path']
        records=load(index)
        check(len(records)==section['count'],index)
        for r in records:
            fingerprint(index.parent/r['file'],r['sha256'])
            check(r['sha256'] not in hashes,'Duplicate image')
            hashes.add(r['sha256'])
            origins[r['editable_source']]=r['editable_source_sha256']
            if args.project:
                fingerprint(args.project/r['source_png'],r['source_sha256'])
                fingerprint(args.project/r['editable_source'],r['editable_source_sha256'])
    check(len(origins)==m['historical_unique_editable_sources'], 'Count of editable sources')
    check(dict(Counter(Path(k).suffix[1:].upper() for k in origins))==m['unique_sources_by_format'],'Formats')
    print(len(hashes),'distinct references,',len(origins),'historical files', '(verified)' if args.project else '(external files not checked)')

if __name__=='__main__':
    main()
