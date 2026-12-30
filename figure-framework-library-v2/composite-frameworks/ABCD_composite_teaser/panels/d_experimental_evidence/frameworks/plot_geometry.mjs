/** Pure geometry used with build_scenes.mjs. Units are local panel points.
 * Give both facets the same domain, method ordering and k when comparing.
 * No defaults for observations, numerical scales or paper-specific series.
 */
function guard(ok,why){if(!ok)throw new RangeError(why)}
const finite=Number.isFinite;
export function axes(layout,i){
 guard(i===0||i===1,'Facet must be 0 or 1');
 if(layout==='paired')return {left:i*255+6,right:i*255+233,top:38,bottom:74};
 if(layout==='rows')return {left:80,right:488,top:26+59*i,bottom:63+59*i};
 throw new RangeError('Use paired or rows');
}
// For positive ratio-scale metrics only. Return null if the denominator is zero.
export function gainPct(value,baseline,direction){
 guard([value,baseline].every(x=>finite(x)&&x>=0),'Require nonnegative ratio-scale values');
 guard(['up','down'].includes(direction),'Direction must be up/down');
 return baseline===0?null:(direction==='up'?1:-1)*(value-baseline)/baseline*100;
}
export function radius(secondary,k){
 guard(finite(secondary)&&secondary>=0&&finite(k)&&k>0,'Require a nonnegative size and positive k');
 return secondary*k;
}
export function mapPlot({frame,domain,categories,methods,values,kind,k,step,pointRadius=1.4,barWidth=4,gap=.6}){
 const {left,right,top,bottom}=frame, [lo,hi]=domain;
 guard([lo,hi,left,right,top,bottom,step,pointRadius,barWidth,gap].every(finite)&&lo<hi&&right>left&&bottom>top&&step>0&&pointRadius>0&&barWidth>0&&gap>=0,'Bad frame, scale or spacing');
 guard(['point','bar','bubble'].includes(kind),'Unknown mark type');
 for(const names of [methods,categories])guard(Array.isArray(names)&&names.length>0&&names.every(n=>typeof n==='string'&&n.trim())&&new Set(names).size===names.length,'Need unique, nonempty keys');
 guard(Array.isArray(values)&&values.length===categories.length,'One row per category');
 if(kind==='bar')guard(lo<=0&&hi>=0,'Include the zero baseline');
 const y=v=>{guard(finite(v)&&v>=lo&&v<=hi,'Missing or out-of-range value');return bottom-(v-lo)*(bottom-top)/(hi-lo)};
 const stride=(right-left)/categories.length;
 const ticks=categories.map((label,i)=>({label,x:left+(i+.5)*stride}));
 const marks=[],missing=[],warnings=[];
 const grid=Array.from({length:4},(_,i)=>({value:i===3?lo:hi-i*(hi-lo)/3,y:top+(bottom-top)*i/3}));
 values.forEach((row,i)=>{
  guard(Array.isArray(row)&&row.length===methods.length,'One entry per method, explicit null for missing');
  methods.forEach((method,j)=>{
   const id='mark_'+i+'_'+j, observation=row[j],category=categories[i];
   if(observation===null){missing.push({id,category,method});return}
   const v=observation.value,cy=y(v),cx=ticks[i].x+(j-(methods.length-1)/2)*step;
   const mark={id,method,category,value:v,cx,cy};
   if(kind==='bar'){
    const zero=y(0);
    Object.assign(mark,{x:cx-barWidth/2,y:Math.min(zero,cy),w:barWidth,h:Math.abs(zero-cy)});
   }else{
    const r=kind==='point'?pointRadius:radius(observation.secondary,k);
    Object.assign(mark,{r,x:cx-r,y:cy-r,w:2*r,h:2*r});
    if(r===0)warnings.push(id+' requires an explicit zero-size label');
   }
   if(mark.x<left||mark.x+mark.w>right||mark.y<top||mark.y+mark.h>bottom)warnings.push(id+' outside frame');
   if(Math.abs(cx-ticks[i].x)+mark.w/2>stride/2)warnings.push(id+' outside category slot');
   for(const m of marks){
    const hit=kind==='bar'?Math.abs(cx-m.cx)<barWidth+gap:Math.hypot(cx-m.cx,cy-m.cy)<mark.r+m.r+gap;
    if(hit)warnings.push(id+' too close to '+m.id);
   }
   marks.push(mark);
  });
 });
 guard(marks.length>0,'No observations to draw');
 return {ticks,grid,marks,missing,warnings};
}
