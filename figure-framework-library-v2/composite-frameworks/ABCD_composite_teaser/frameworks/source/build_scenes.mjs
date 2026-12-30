// Native PPTX scene builder. Run via rebuild.py, which applies the historical native geometry.
import fs from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';
const here=path.dirname(fileURLToPath(import.meta.url)),dest=path.resolve(process.argv[2]);
const modules=process.env.RUNTIME_NODE_MODULES||path.resolve(path.dirname(process.execPath),'../node_modules');
process.env.RUNTIME_NODE_MODULES=modules;
const {Presentation,PresentationFile}=await import(pathToFileURL(path.join(modules,'@oai/artifact-tool/dist/artifact_tool.mjs')));
const pt=n=>n*4/3, ink='#172F46', muted='#445E70', accent='#006F68', subtle='#E5F5F0', grid='#CBD9DF', faint='#F1F5F7', white='#FFFFFF', rust='#964321', peach='#FFF0E7';
const keys=['a_bottlenecks','b_core_method','c_capability_comparison','d_experimental_evidence'];
const areas={a:[6,5,110,177],b:[124,5,256,177],c:[388,5,110,177],d:[6,193,492,90]};
const titles=['Bottlenecks','Core method','Capabilities','Experimental evidence'];
const formats=[['ABCD_01_layout','all','empty'],['ABCD_02_fillable','all','structure'],['A_01_two_cases','a'],['B_01_core_flow','b'],['C_01_rings_3x3','c'],['C_02_rings_4x4','c','four'],['D_01_paired_plots','d'],['D_02_bubble_rows','d','bubble']];
function drawing(id,scope,variant){
 const whole=scope==='all',bubble=variant==='bubble',W=whole?504:areas[scope][2]+10,H=whole?288:bubble?148:areas[scope][3]+10;
 const ppt=Presentation.create({slideSize:{width:pt(W),height:pt(H)}}),slide=ppt.slides.add();slide.background.fill=white;
 const objects=[],used=new Set();let x0=0,y0=0,p='',part='';
 function elem(n,kind,x,y,w,h,fill='none',stroke='none',lw=.65,aux={}){
  if(used.has(n)||![x,y,w,h].every(Number.isFinite)||w<0||h<0)throw Error(n);used.add(n);
  const pos={left:pt(x0+x),top:pt(y0+y),width:pt(w),height:pt(h)};
  const q=slide.shapes.add({name:n,geometry:kind,position:pos,fill,line:{fill:stroke,width:pt(lw),style:aux.dash?'dashed':'solid'},...(kind==='roundRect'?{borderRadius:pt(2)}:{}),...(aux.paths?{customPaths:aux.paths}:{})});
  objects.push({name:n,panel:p,unit:part,kind,x:x+x0,y:y+y0,w,h,fill,stroke,lw,...(aux.native?{native:aux.native}:{}),...(aux.dash?{dash:true}:{})});
  return q;
 }
 function txt(n,t,x,y,w,h,size=8.1,col=ink,bold=false,align='left',native=null){
  let q=elem(n,'rect',x,y,w,h,'none','none',0,{native});q.text=t;
  q.text.style={typeface:'Arial',fontSize:size+'pt',color:col,bold,alignment:align,verticalAlignment:'middle',wrap:'none',autoFit:'none',insets:0};
  Object.assign(objects.at(-1),{text:t,size,col,bold,align});
 }
 function box(n,x,y,w,h,fill=white,stroke=grid,lw=.65,native='p:b_input_card_0',dash=false){
  elem(n,native?'roundRect':'rect',x,y,w,h,fill,stroke,lw,{native,dash});
 }
 function circ(n,x,y,r,fill,stroke='none',lw=.65){elem(n,'ellipse',x-r,y-r,2*r,2*r,fill,stroke,lw)}
 function pathObj(n,pts,col=muted,lw=.75,dash=false,head=false,native=null){
  const X=Math.min(...pts.map(a=>a[0])),Y=Math.min(...pts.map(a=>a[1])),w=Math.max(.01,Math.max(...pts.map(a=>a[0]))-X),h=Math.max(.01,Math.max(...pts.map(a=>a[1]))-Y);
  const paths=[{width:pt(w),height:pt(h),commands:pts.map(([x,y],i)=>({[i?'lineTo':'moveTo']:{x:pt(x-X),y:pt(y-Y)}}))}];
  elem(n,'custom',X,Y,w,h,'none',col,lw,{paths,native,dash});
  if(head){let a=pts.at(-2),b=pts.at(-1),ang=Math.atan2(b[1]-a[1],b[0]-a[0]),len=lw>1?3.5:2.55;
    pathObj(n+'_tip',[[b[0]-len*Math.cos(ang-.5),b[1]-len*Math.sin(ang-.5)],b,[b[0]-len*Math.cos(ang+.5),b[1]-len*Math.sin(ang+.5)]],col,lw)}
 }
 function head(letter,w){
   p=letter;part='header';const ix='abcd'.indexOf(p);
   txt(p+'_index','('+p+')',0,0,16,13,9.8,accent,true);
   txt(p+'_title',titles[ix],16,0,w-16,13,9.6,ink,true,'left','p:'+p+'_title');
 }
 function left(){
  for(let i=0;i<2;i++){
   const y=21+i*80,key=i?'B':'A',tag='a_case_'+key;part='case_'+key;
   txt(tag+'_route','Scenario '+key,0,y,110,12,8.6,ink,true);
   const labs=['Input','Step','Result'],xs=[0,41,81],ws=[28,27,29];
   for(let j=0;j<3;j++){
    let critical=j===i+1;box(tag+'_node_'+j,xs[j],y+18,ws[j],21,critical?peach:faint,critical?'#CE774C':'#CCDAE0',critical?.85:.5);
    txt(tag+'_role_'+j,labs[j],xs[j],y+18,ws[j],21,7.6,critical?rust:muted,critical,'center');
    if(j<2)pathObj(tag+'_flow_'+j,[[xs[j]+ws[j]+1,y+28.5],[xs[j+1]-1.5,y+28.5]],muted,.8,false,true);
   }
   const anchor=xs[i+1]+ws[i+1]/2;
   pathObj(tag+'_locator',i===0?[[anchor,y+39],[anchor,y+50]]:[[anchor,y+39],[anchor,y+46],[55,y+46],[55,y+50]],'#BD6B43',.72);
   txt(tag+'_phrase','[Bottleneck '+key+']',0,y+50,110,15,9,rust,true,'center','p:a_base_bottleneck');
  }
  part='structure';pathObj('a_case_divider',[[0,93],[110,93]],grid,.6,false,false,'p:a_divider');
 }
 function core(){
  part='inputs';
  txt('b_input_label','Inputs',1,32,48,12,8.6,muted,true,'center');
  for(const [i,t] of ['Task','Context'].entries()){
    box('b_input_slot_'+i,1,50+i*34,47,23,faint,grid,.65);
    txt('b_input_text_'+i,t,1,50+i*34,47,23,8.2,ink,false,'center');
  }
  pathObj('b_input_bus',[[48,61.5],[56,61.5],[56,95.5],[48,95.5]],muted,.8);
  pathObj('b_entry',[[56,78.5],[67,78.5]],muted,.95,false,true);
  part='mechanism';
  box('b_core_boundary',68,27,119,99,subtle,accent,1.05,'p:b_agent');
  txt('b_core_name','[Key mechanism]',71,31,113,16,9.3,accent,true,'center','p:b_agent_title');
  for(const [i,t] of ['Operation A','Operation B'].entries()){
   let y=52+41*i;box('b_step_frame_'+i,78,y,99,24,white,'#85B9AC',.6);
   txt('b_step_text_'+i,t,78,y,99,24,8.6,ink,true,'center');
  }
  pathObj('b_internal_flow',[[127.5,76],[127.5,92]],accent,1.12,false,true);
  part='output';
  txt('b_output_label','Output',204,32,52,12,8.6,muted,true,'center');
  box('b_output_slot',206,50,49,57,faint,grid,.65);
  txt('b_output_example','[Result]',206,50,49,57,8.4,ink,true,'center');
  pathObj('b_output_flow',[[187,78.5],[205,78.5]],accent,1.25,false,true);
  part='optional_feedback';
  pathObj('b_feedback_route',[[230.5,107],[230.5,146],[127.5,146],[127.5,127]],accent,.9,true,true);
  txt('b_feedback_label','Optional feedback',122,150,113,13,8,accent,true,'center');
 }
 function capability(n){
  const square=n===4, cx=55,cy=square?67:73,R=square?35.5:37.5,th=R*(square?5/31:7.3/31.5);
  const color=[accent,'#476681','#8196A9','#9C8F78'],fills=['#8FD3C0','#AEC4D6','#D1DDE4','#E6DFD1'];
  part='dimensions';
  let slots=square?[[55,16],[55,105],[0,105],[0,16]]:[[0,16],[55,113],[0,113]];
  for(let j=0;j<n;j++)txt('c_cap_'+j,'Feature '+String.fromCharCode(65+j),...slots[j],!square&&!j?110:55,12,7.9,ink,true,'center');
  for(let i=0;i<n;i++){
   const radius=R-i*th;part='ring_'+i;
   for(let j=0;j<n;j++){
     const a=(square?-Math.PI/2:-5*Math.PI/6)+(j+.5)*2*Math.PI/n;
     let k='c_cell_'+i+'_'+j;
     // The native path is transplanted by rebuild.py directly from a historical PPTX.
     elem(k,'rect',cx-radius,cy-radius,radius*2,radius*2,fills[i],white,.8,{native:(square?'d:':'p:')+k});
     let x=cx+(radius-th/2)*Math.cos(a),y=cy+(radius-th/2)*Math.sin(a);
     txt('c_state_'+i+'_'+j,'·',x-3.4,y-5,6.8,10,8.2,i?ink:'#004D46',true,'center');
   }
  }
  part='legend';
  for(let i=0;i<n;i++){
    let y=(square?120:132)+i*(square?14:15);
    circ('c_swatch_'+i,7,y+5,3.3,fills[i],color[i],.6);
    txt('c_method_'+i,['Proposed','Baseline A','Baseline B','Baseline C'][i],15,y-1,92,12,8.1,i?muted:accent,!i);
  }
 }
 function key(name,x,t,col,sw){circ(name+'_swatch',x,6.5,2.9,sw,col,.6);txt(name+'_title',t,x+6,0,sw===accent?49:52,13,8,col,true)}
 function evidence(){
  part='shared_key';
  txt('d_metric','[Metric · unit · direction]',144,0,151,13,8.2,muted,true);
  key('d_proposed',304,'Proposed',accent,'#8FD3C0');key('d_baseline_a',365,'Baseline A',muted,'#AEC4D6');key('d_baseline_b',431,'Baseline B',muted,'#D1DDE4');
  for(let i=0;i<2;i++){
   let tag='d_plot_'+i;part='plot_'+i;const x=i?255:0;
   const y=21+i*59, bottom=bubble?y+42:74;
   const left=bubble?80:x+6,right=bubble?488:x+233,top=bubble?y+5:38;
   if(bubble){
    txt(tag+'_facet','Setting '+(i?'B':'A'),0,y+5,70,15,8.7,ink,true);
    txt(tag+'_delta','[Change]',0,y+23,70,14,8.1,accent,true);
   }else{
    txt(tag+'_facet','[Condition '+(i?'B':'A')+']',x,18,142,13,8.5,ink,true);
    txt(tag+'_delta','[Change]',x+154,18,79,13,8.1,accent,true,'right');
   }
   for(let g=0;g<3;g++){
    let gy=top+(bottom-top)*g/3;
    pathObj(tag+'_grid_'+g,[[left,gy],[right,gy]],'#DDE6EB',.46,false,false,'d:d_grid_0_1');
   }
   pathObj(tag+'_axes',[[left,top-1],[left,bottom],[right,bottom]],'#8DA3B0',.7);
   for(let j=0;j<3;j++){
    let xx=left+(right-left)*(j+.5)/3;
    pathObj(tag+'_tick_'+j,[[xx,bottom],[xx,bottom+2]],'#8DA3B0',.7);
    txt(tag+'_category_'+j,'Category '+String.fromCharCode(65+j),xx-32,bottom+3,64,11,7.7,muted,false,'center');
   }
  }
  part='structure';
  if(!bubble)pathObj('d_plot_separator',[[246,22],[246,86]],grid,.65,false,false,'d:sep_a_b');
  else{
   part='size_key';
   for(let j=0;j<3;j++)circ('d_size_key_'+j,76+j*10,18,1.35+j*1.15,white,muted,.7);
   txt('d_size_variable','Radius ∝ [secondary measure]',104,12,222,12,7.8,muted);
  }
 }
 for(let k=0;k<4;k++){
  const t='abcd'[k];if(!whole&&scope!==t)continue;
  const [x,y,w,h]=areas[t];x0=whole?x:5;y0=whole?y:5;head(t,w);
  if(variant==='empty'){
    part='area';box(t+'_content',0,18,w,h-18,'#F5F8FA','#D3E0E5',.6,null,true);
  }else [left,core,()=>capability(variant==='four'?4:3),evidence][k]();
 }
 if(whole){
  p='layout';part='rules';x0=y0=0;
  for(let i=0;i<2;i++)pathObj('sep_'+i,[[120+264*i,5],[120+264*i,181]],grid,.6,false,false,'d:sep_a_b');
  pathObj('sep_evidence',[[6,187],[498,187]],'#96AEB9',.72,false,false,'d:sep_results');
 }
 return {ppt,meta:{id,W,H,scope,variant:variant||'single',folder:whole?'frameworks':'panels/'+keys['abcd'.indexOf(scope)]+'/frameworks',objects}};
}
await fs.mkdir(dest,{recursive:true});
for(const f of formats){
 const {ppt,meta}=drawing(...f);const file=path.join(dest,meta.id);
 await(await PresentationFile.exportPptx(ppt)).save(file+'.pptx');
 await fs.writeFile(file+'.json',JSON.stringify(meta,null,2));
 console.log(meta.id,meta.objects.length);
}
