/** Generic native primitives adapted from validated AI4CS PEAR/MiM helpers.
 * Units: points at authoring boundary, converted to CSSpx for Artifact Tool.
 * No paper claims, experiments or default layout. Grouping is a separate native step.
 */
import fs from 'node:fs/promises';import path from 'node:path';import {pathToFileURL} from 'node:url';
// Bundled Node lives in dependencies/node or dependencies/node/bin.
const nodeDir=path.dirname(process.execPath);
export const runtime=process.env.FIGURE_RUNTIME_DEPENDENCIES||path.resolve(nodeDir,path.basename(nodeDir).toLowerCase()==='bin'?'../..':'..');
const api=path.join(runtime,'node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs');
try{await fs.access(api)}catch{throw new Error('Artifact Tool not found. Set FIGURE_RUNTIME_DEPENDENCIES to existing bundled dependencies; nothing is installed automatically. Expected '+api)}
process.env.RUNTIME_NODE_MODULES=path.join(runtime,'node/node_modules');
const{Presentation,PresentationFile}=await import(pathToFileURL(api));export const pt=v=>v*96/72;
// Source sizes in PowerPoint points. Keep the paper-width scale out of these values.
export const fontPt=Object.freeze(JSON.parse(await fs.readFile(new URL('../templates/run.template.json',import.meta.url),'utf8')).style.font_sizes_pt);
export function makeFigure(W,H,colors={},style={}){
 const sizes=style.font_sizes_pt??fontPt;
 if(!Number.isFinite(W)||!Number.isFinite(H)||W<=0||H<=0)throw new Error('Canvas width/height must be positive points');
 const C={ink:'#27313C',edge:'#9DA6AF',...colors},font=style.fontFamily||style.font_family||'Arial',p=Presentation.create({slideSize:{width:pt(W),height:pt(H)}}),s=p.slides.add();s.background.fill=style.background||'#FFFFFF';let ox=0,oy=0,panel='layout';const objects=[],registry=new Map();
 function register(n,q,x,y,w,h,kind){if(registry.has(n))throw new Error('Duplicate object name '+n);const d={name:n,panel,kind,x:x+ox,y:y+oy,w,h};objects.push(d);registry.set(n,{shape:q,data:d});return q;}
 function shape(n,x,y,w,h,fill='none',stroke='none',geom='rect',lw=.65){if(![x,y,w,h].every(Number.isFinite)||w<0||h<0)throw new Error('Invalid shape geometry '+n);const q=s.shapes.add({name:n,geometry:geom,position:{left:pt(x+ox),top:pt(y+oy),width:pt(w),height:pt(h)},fill,line:{fill:stroke,width:pt(lw)},...(geom==='roundRect'?{borderRadius:pt(style.cornerRadiusPt??2)}:{})});return register(n,q,x,y,w,h,geom);}
 function text(n,t,x,y,w,h,size=sizes.label,col=C.ink,bold=false,align='left'){const q=shape(n,x,y,w,h);q.text=t;q.text.style={fontSize:`${size}pt`,typeface:font,color:col,bold,alignment:align,verticalAlignment:'middle',autoFit:'none',wrap:'none',insets:0};registry.get(n).data.font_pt=size;return q;}
 function line(n,points,col=C.edge,lw=.8,dashed=false){if(points.length<2||!points.flat().every(Number.isFinite))throw new Error('Line needs finite point pairs '+n);let x=Math.min(...points.map(a=>a[0])),y=Math.min(...points.map(a=>a[1])),w=Math.max(.01,Math.max(...points.map(a=>a[0]))-x),h=Math.max(.01,Math.max(...points.map(a=>a[1]))-y);const q=s.shapes.add({name:n,geometry:'custom',position:{left:pt(x+ox),top:pt(y+oy),width:pt(w),height:pt(h)},fill:'none',line:{fill:col,width:pt(lw),style:dashed?'dashed':'solid'},customPaths:[{width:pt(w),height:pt(h),commands:points.map((a,i)=>({[i?'lineTo':'moveTo']:{x:pt(a[0]-x),y:pt(a[1]-y)}}))}]});return register(n,q,x,y,w,h,'freeform');}
 function arrow(n,points,col=C.edge,lw=.8,dashed=false){let a=points.at(-2),b=points.at(-1);if(!a||!b||Math.hypot(b[0]-a[0],b[1]-a[1])<1e-6)throw new Error('Arrow final segment must have direction '+n);line(n,points,col,lw,dashed);let th=Math.atan2(b[1]-a[1],b[0]-a[0]),rr=style.arrowheadPt??3;line(n+'_tip',[[b[0]-rr*Math.cos(th-.45),b[1]-rr*Math.sin(th-.45)],b,[b[0]-rr*Math.cos(th+.45),b[1]-rr*Math.sin(th+.45)]],col,lw);}
 function circle(n,cx,cy,r,fill,stroke='none',lw=.65){if(!(r>0))throw new Error('Circle radius must be positive '+n);return shape(n,cx-r,cy-r,2*r,2*r,fill,stroke,'ellipse',lw);}
 function section(id,x,y,w,title='',size=sizes.caption){ox=x;oy=y;panel=id;if(title)text(id+'_title',title,0,0,w,Math.max(13,size*1.25),size,C.ink,true);}
 function translate(names,dx,dy){for(const n of names){const q=registry.get(n);if(!q)throw new Error('Unknown object '+n);q.data.x+=dx;q.data.y+=dy;q.shape.position={left:pt(q.data.x),top:pt(q.data.y),width:pt(q.data.w),height:pt(q.data.h)};}}
 function align(names,edge){const rows=names.map(n=>{const q=registry.get(n);if(!q)throw new Error('Unknown object '+n);return q.data});if(!rows.length)return;const ref=rows[0];for(const q of rows.slice(1)){let dx=0,dy=0;if(edge==='left')dx=ref.x-q.x;else if(edge==='right')dx=ref.x+ref.w-q.x-q.w;else if(edge==='top')dy=ref.y-q.y;else if(edge==='bottom')dy=ref.y+ref.h-q.y-q.h;else if(edge==='centerX')dx=ref.x+ref.w/2-q.x-q.w/2;else if(edge==='centerY')dy=ref.y+ref.h/2-q.y-q.h/2;else throw new Error('Alignment must be left/right/top/bottom/centerX/centerY');translate([q.name],dx,dy);}}
 async function save(out){await fs.mkdir(out,{recursive:true});await fs.writeFile(path.join(out,'objects.json'),JSON.stringify(objects,null,2));const target=path.join(out,'candidate.pptx');await(await PresentationFile.exportPptx(p)).save(target);return{pptx:target,manifest:path.join(out,'objects.json')};}
 return{p,s,objects,shape,text,line,arrow,circle,section,translate,align,save};
}
