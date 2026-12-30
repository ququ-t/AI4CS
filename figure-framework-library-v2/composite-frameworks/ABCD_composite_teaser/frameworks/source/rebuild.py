"""Rebuild into a new folder. Native prototypes come from the two local source decks.
Commands in source/README.md. No PowerPoint run is required to build the vector pair.
"""
from pathlib import Path
from collections import defaultdict
from copy import deepcopy
import argparse, json, hashlib, subprocess, zipfile, sys, math
from lxml import etree as E

HERE=Path(__file__).resolve().parent
P='{http://schemas.openxmlformats.org/presentationml/2006/main}'
A='{http://schemas.openxmlformats.org/drawingml/2006/main}'
SLIDE='ppt/slides/slide1.xml'
SVG='http://www.w3.org/2000/svg'
def digest(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def objname(e):return e.find('.//'+P+'cNvPr').get('name')
def read_shapes(path):
 with zipfile.ZipFile(path) as z:
  tree=E.fromstring(z.read(SLIDE))
  return {objname(e):e for e in tree.iter(P+'sp')}
def fmt(f):return ('%.5f'%f).rstrip('0').rstrip('.') or '0'
def proto_index(base):
 # Exact basenames are for extraction only. Template output carries no source text/data.
 sources={'p':base/'pear-pptx-teaser-v5'/'PEAR_RURL_Real_Robots_Figure1_Teaser_v5.pptx',
          'd':base/'dpara-pptx-wide-teaser-v5'/'DPara_Parallel_Speculative_Decoding_Figure1_Teaser_v5.pptx'}
 return {k:read_shapes(v) for k,v in sources.items()}, {k:digest(v) for k,v in sources.items()}
def geometry(e):
 g=e.find(P+'spPr')
 for tag in ('custGeom','prstGeom'):
  val=g.find(A+tag)
  if val is not None:return val
 raise ValueError(objname(e))
def inherit(old,new):
 # Reuse source native objects with new identity, position and styling. Never copy a text run or old fill.
 src=deepcopy(old)
 for tag in ['nvSpPr','spPr','txBody']:
  prev=src.find(P+tag);target=new.find(P+tag)
  if prev is not None:src.remove(prev)
  if target is not None:src.append(deepcopy(target))
 geo=geometry(src);geo.getparent().replace(geo,deepcopy(geometry(old)))
 if new.find(P+'txBody') is not None:
  prev=old.find(P+'txBody/'+A+'bodyPr');target=src.find(P+'txBody/'+A+'bodyPr')
  if prev is not None and target is not None:target.getparent().replace(target,deepcopy(prev))
 return src
def bounds(sh):
 node=sh.find(P+('grpSpPr' if sh.tag==P+'grpSp' else 'spPr')+'/'+A+'xfrm')
 off=node.find(A+'off');ext=node.find(A+'ext')
 return [int(off.get('x')),int(off.get('y')),int(ext.get('cx')),int(ext.get('cy'))]
def group(items,n,i):
 g=E.Element(P+'grpSp');nv=E.SubElement(g,P+'nvGrpSpPr')
 E.SubElement(nv,P+'cNvPr',id=str(i),name=n);E.SubElement(nv,P+'cNvGrpSpPr');E.SubElement(nv,P+'nvPr')
 x=E.SubElement(E.SubElement(g,P+'grpSpPr'),A+'xfrm');bb=[bounds(it) for it in items];left=min(b[0] for b in bb);top=min(b[1] for b in bb)
 w=max(1,max(b[0]+b[2] for b in bb)-left);h=max(1,max(b[1]+b[3] for b in bb)-top)
 for a,b in [('off','ext'),('chOff','chExt')]:
  E.SubElement(x,A+a,x=str(left),y=str(top));E.SubElement(x,A+b,cx=str(w),cy=str(h))
 for it in items:g.append(it)
 return g
def build_native(candidate,target,meta,templates):
 with zipfile.ZipFile(candidate) as z:blobs={n:z.read(n) for n in z.namelist()}
 root=E.fromstring(blobs[SLIDE]);tree=root.find(P+'cSld/'+P+'spTree');native={objname(e):e for e in tree.findall(P+'sp')}
 blocks=defaultdict(lambda:defaultdict(list));uid=10000
 for desc in meta['objects']:
  sh=native[desc['name']];tree.remove(sh)
  if 'native' in desc:
   src,key=desc['native'].split(':');sh=inherit(templates[src][key],sh)
  for e in sh.iter():
   for attr in ('noGrp','noSelect','noTextEdit','noMove','noResize','noEditPoints','noUngrp'):e.attrib.pop(attr,None)
  blocks[desc['panel']][desc['unit']].append(sh)
 for letter,components in blocks.items():
  pieces=[]
  for unit,items in components.items():
   uid+=1
   pieces.append(group(items,letter+'_group_'+unit,uid) if len(items)>1 else items[0])
  uid+=1;tree.append(group(pieces,'panel_'+letter,uid))
 blobs[SLIDE]=E.tostring(root,encoding='utf-8',xml_declaration=True,standalone=True)
 with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED) as z:
  for n,b in blobs.items():z.writestr(n,b)
def svg_from_pptx(file,meta,svgpath):
 # Our groups use identity transforms. Coordinates and actual freeform vertices are read from the saved OOXML.
 with zipfile.ZipFile(file) as z:tree=E.fromstring(z.read(SLIDE)).find(P+'cSld/'+P+'spTree')
 desc={e['name']:e for e in meta['objects']};W=meta['W'];H=meta['H']
 top=E.Element('svg',nsmap={None:SVG},id=meta['id'],viewBox=f'0 0 {W} {H}',width=str(W)+'pt',height=str(H)+'pt')
 E.SubElement(top,'rect',id='canvas_background',width=str(W),height=str(H),fill='#FFFFFF')
 def visit(parent,g):
  for e in parent:
   if e.tag==P+'grpSp':
    visit(e,E.SubElement(g,'g',id=objname(e)));continue
   if e.tag!=P+'sp':continue
   d=desc[objname(e)];n=d['name'];x,y,w,h=[c/12700 for c in bounds(e)];geo=geometry(e)
   if 'text' in d:
    tx=''.join(t.text or '' for t in e.iter(A+'t'))
    assert tx==d['text']
    xi=x+{'left':0,'center':w/2,'right':w}[d['align']]
    attr={'font-family':'Arial, Liberation Sans, sans-serif','font-size':fmt(d['size']),'font-weight':'700' if d['bold'] else '400','text-anchor':{'left':'start','center':'middle','right':'end'}[d['align']]}
    E.SubElement(g,'text',id=n,x=fmt(xi),y=fmt(y+h/2+d['size']*.344),fill=d['col'],**attr).text=tx
    continue
   att={'id':n,'fill':d['fill'],'stroke':d['stroke'],'stroke-width':fmt(d['lw']),'stroke-linejoin':'round'}
   if d.get('dash'):att['stroke-dasharray']=fmt(d['lw']*4)+' '+fmt(d['lw']*3)
   if geo.tag==A+'custGeom':
    coords=[]
    for poly in geo.find(A+'pathLst'):
     for op in poly:
      if op.tag==A+'close':coords.append('Z');continue
      assert op.tag in (A+'lnTo',A+'moveTo')
      pt=op[0];a=x+float(pt.get('x'))/float(poly.get('w'))*w;b=y+float(pt.get('y'))/float(poly.get('h'))*h
      coords.append(('M' if op.tag==A+'moveTo' else 'L')+fmt(a)+' '+fmt(b))
    E.SubElement(g,'path',d=' '.join(coords),**att)
   elif geo.get('prst')=='ellipse':E.SubElement(g,'circle',cx=fmt(x+w/2),cy=fmt(y+h/2),r=fmt(w/2),**att)
   else:
    adj=geo.find(A+'avLst/'+A+'gd');rad=min(w,h)*float(adj.get('fmla').split()[-1])/100000 if adj is not None else 0
    E.SubElement(g,'rect',x=fmt(x),y=fmt(y),width=fmt(w),height=fmt(h),rx=fmt(rad),**att)
 visit(tree,top)
 svgpath.write_bytes(E.tostring(top,encoding='utf-8',xml_declaration=True,pretty_print=True))
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--history',required=True,type=Path,help='Local historical figure output root');p.add_argument('--out',type=Path,required=True,help='New empty build folder');p.add_argument('--node',default='node');a=p.parse_args()
 out=a.out.resolve();src=out/'drafts'
 if out.exists() and any(out.iterdir()):raise SystemExit('Select a new empty output folder. Existing work is preserved.')
 prototypes,hashes=proto_index(a.history.resolve());src.mkdir(parents=True,exist_ok=True)
 subprocess.run([a.node,str(HERE/'build_scenes.mjs'),str(src)],check=True)
 inventory=[]
 for path in sorted(src.glob('*.json')):
  data=json.loads(path.read_text('utf-8'));n=data['id'];target=out/'vectors'/data['folder'];target.mkdir(parents=True,exist_ok=True)
  deck=target/(n+'.pptx');svg=deck.with_suffix('.svg')
  build_native(path.with_suffix('.pptx'),deck,data,prototypes);svg_from_pptx(deck,data,svg)
  inventory.append(dict(id=n,folder=data['folder'],wh_pt=[data['W'],data['H']],source_shapes={o['name']:o['native'] for o in data['objects'] if 'native' in o},pptx=digest(deck),svg=digest(svg)))
 (out/'build.json').write_text(json.dumps({'historical_files':hashes,'templates':inventory},indent=2),'utf-8')
if __name__=='__main__':main()
