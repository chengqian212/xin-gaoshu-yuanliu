const NS='http://www.w3.org/2000/svg', BLUE='#167d9a',ORANGE='#c56837',GREEN='#61786d';
function node(tag,attrs={},text=''){let e=document.createElementNS(NS,tag);for(let k in attrs)e.setAttribute(k,attrs[k]);e.textContent=text;return e;}
function plot(container,series,xlabel,ylabel,opts={}){
 const w=520,h=310,L=62,R=20,T=25,B=48;
 const maxx=opts.maxx??Math.max(...series.flatMap(s=>s.points.map(p=>p[0])))*1.05;
 const maxy=opts.maxy??Math.max(...series.flatMap(s=>s.points.map(p=>p[1])))*1.12;
 const X=x=>L+x/maxx*(w-L-R),Y=y=>h-B-y/maxy*(h-T-B);
 const svg=node('svg',{viewBox:`0 0 ${w} ${h}`,role:'img','aria-label':xlabel+'与'+ylabel});container.replaceChildren(svg);
 if(opts.interval){let[a,b]=opts.interval;svg.append(node('rect',{x:X(a),y:T,width:X(b)-X(a),height:h-T-B,fill:'#dcebe0'}));}
 for(let i=0;i<=4;i++){
  let a=maxx*i/4,b=maxy*i/4;
  svg.append(node('line',{x1:X(a),x2:X(a),y1:T,y2:h-B,stroke:'#e2e7e4'}));
  svg.append(node('text',{x:X(a),y:h-B+20,'text-anchor':'middle','font-size':12},a.toFixed(1)));
  svg.append(node('text',{x:L-9,y:Y(b)+4,'text-anchor':'end','font-size':12},b.toFixed(1)));
 }
 svg.append(node('path',{d:`M${L},${T}V${h-B}H${w-R}`,fill:'none',stroke:'#233740'}));
 for(let s of series){let d=s.points.map((p,i)=>(i?'L':'M')+X(p[0])+','+Y(p[1])).join(' ');svg.append(node('path',{d,fill:'none',stroke:s.color,'stroke-width':2.5}));}
 svg.append(node('text',{x:w/2,y:h-6,'text-anchor':'middle','font-size':14},xlabel));
 svg.append(node('text',{x:L,y:16,'font-size':14},ylabel));
 return {svg,X,Y,h,B,T};
}
const rows=data.h01;
if(document.body.dataset.page==='H01'){
 const t=rows.map(r=>r[0]),a=plot(document.querySelector('#timeplot'),[
  {points:rows.map(r=>[r[0],r[1]]),color:BLUE},{points:rows.map(r=>[r[0],r[2]]),color:ORANGE}],
  '时间（年）','数量（百只）',{maxx:3,maxy:2.6});
 const b=plot(document.querySelector('#phaseplot'),[{points:rows.map(r=>[r[1],r[2]]),color:GREEN}],
  '兔量（百只）','狐量（百只）',{maxx:2.6,maxy:2.6});
 const line=node('line',{stroke:GREEN,'stroke-dasharray':'4 3'}),rd=node('circle',{r:5,fill:BLUE}),fd=node('circle',{r:5,fill:ORANGE}),pd=node('circle',{r:6,fill:GREEN});
 a.svg.append(line,rd,fd);b.svg.append(pd);
 const dir=node('line',{stroke:GREEN,'stroke-width':3});b.svg.append(dir);
 function update(){const i=Number(document.querySelector('#time').value),r=rows[i],next=rows[Math.min(i+4,300)],from=i===300?rows[296]:r;
  line.setAttribute('x1',a.X(r[0]));line.setAttribute('x2',a.X(r[0]));line.setAttribute('y1',a.T);line.setAttribute('y2',a.h-a.B);
  for(let [c,x,y] of [[rd,a.X(r[0]),a.Y(r[1])],[fd,a.X(r[0]),a.Y(r[2])],[pd,b.X(r[1]),b.Y(r[2])]]){c.setAttribute('cx',x);c.setAttribute('cy',y);}
  dir.setAttribute('x1',b.X(from[1]));dir.setAttribute('y1',b.Y(from[2]));dir.setAttribute('x2',b.X(next[1]));dir.setAttribute('y2',b.Y(next[2]));
  const markers=node('defs');markers.innerHTML='<marker id="tip" markerWidth="5" markerHeight="5" refX="4" refY="2.5" orient="auto"><path d="M0,0 L5,2.5 L0,5 Z" fill="#61786d"/></marker>';
  if(!b.svg.querySelector('defs'))b.svg.prepend(markers);dir.setAttribute('marker-end','url(#tip)');
  document.querySelector('#readout').textContent=`${r[0].toFixed(2)}年：兔子 ${(100*r[1]).toFixed(1)}只，狐狸 ${(100*r[2]).toFixed(1)}只；右图的点为（${r[1].toFixed(3)}，${r[2].toFixed(3)}），单位百只。`;
 }
 document.querySelector('#time').addEventListener('input',update);document.querySelector('#reset').onclick=()=>{document.querySelector('#time').value=0;update();};update();
}else{
 let active='.2';
 function update(key){active=key;const d=data.fishing[key];
  for(let b of document.querySelectorAll('[data-q]'))b.setAttribute('aria-pressed',b.dataset.q===key?'true':'false');
  plot(document.querySelector('#fishingplot'),[{points:d.rows.map(r=>[r[0],r[1]]),color:BLUE},{points:d.rows.map(r=>[r[0],r[2]]),color:ORANGE}],
   '时间（年）','数量（百只）',{maxx:20,maxy:3,interval:d.interval});
  document.querySelector('#selected').textContent=key==='.2'?'当前：有捕捞，每年捕捞率0.2':'当前：停止捕捞，捕捞率0';
  document.querySelector('#period').textContent=d.interval?`绿色区域为求平均的一整轮：${d.interval[0].toFixed(2)}年至${d.interval[1].toFixed(2)}年。`:'未观察到完整周期，不能报告周期平均。';
  document.querySelector('#means').innerHTML=['.2','0'].map(k=>{let a=data.fishing[k];return `<tr ${k===key?'class="active"':''}><th>${k==='.2'?'有捕捞':'停止捕捞'}</th><td>${a.mean?(a.mean[0]*100).toFixed(1):'不足一轮'}</td><td>${a.mean?(a.mean[1]*100).toFixed(1):'不足一轮'}</td></tr>`;}).join('');
 }
 document.querySelectorAll('[data-q]').forEach(b=>b.onclick=()=>update(b.dataset.q));document.querySelector('#reset').onclick=()=>update('.2');update(active);
}
