'use strict';
const $=id=>document.getElementById(id), mode=document.body.dataset.mode, TAU=2*Math.PI;
const canvas=$('scene'), ctx=canvas.getContext('2d');
let W=640,H=380,running=false,last=0,time=0,yaw=-0.5,pitch=0.45,drag=null;
const val=id=>Number($(id).value), fmt=x=>x.toFixed(4), cyc=t=>[t-Math.sin(t),1-Math.cos(t)];
function line(points,color='#24677b',width=2,fill=null){ctx.beginPath();points.forEach((p,i)=>i?ctx.lineTo(p[0],p[1]):ctx.moveTo(p[0],p[1]));if(fill){ctx.closePath();ctx.fillStyle=fill;ctx.fill()}ctx.strokeStyle=color;ctx.lineWidth=width;ctx.stroke()}
function dot(p,col='#c87534',r=5){ctx.beginPath();ctx.arc(p[0],p[1],r,0,TAU);ctx.fillStyle=col;ctx.fill()}
function text(s,x,y){ctx.fillStyle='#203c46';ctx.font='14px Microsoft YaHei';ctx.fillText(s,x,y)}
function resize(){if($('stage').hidden)return;const box=canvas.getBoundingClientRect();W=box.width;H=box.height;canvas.width=W*devicePixelRatio;canvas.height=H*devicePixelRatio;ctx.setTransform(devicePixelRatio,0,0,devicePixelRatio,0,0);draw()}
function projection([x,y,z]){const xx=x*Math.cos(yaw)+z*Math.sin(yaw),zz=-x*Math.sin(yaw)+z*Math.cos(yaw);const yy=y*Math.cos(pitch)-zz*Math.sin(pitch),depth=y*Math.sin(pitch)+zz*Math.cos(pitch);const scale=Math.min(W/8.5,H/5.4);return [W/2+xx*scale,H/2-yy*scale,depth]}
function solidDraw(){
 const th=val('theta'),a=val('radius'),kind=$('kind').value,polys=[];
 function quad(points,col){const p=points.map(projection);polys.push({p,z:p.reduce((s,q)=>s+q[2],0)/p.length,col})}
 function p(t,phi){t=Math.max(0,Math.min(TAU,t));const [x,y]=cyc(t);return [x-Math.PI,y*Math.cos(phi),y*Math.sin(phi)]}
 for(let i=0;i<48;i++)for(let j=0;j<32;j++)quad([p(TAU*i/48,TAU*j/32),p(TAU*(i+1)/48,TAU*j/32),p(TAU*(i+1)/48,TAU*(j+1)/32),p(TAU*i/48,TAU*(j+1)/32)],'rgba(36,103,123,.055)');
 if(kind==='disk'){
  const [x,y]=cyc(th),center=[x-Math.PI,0,0];
  for(let j=0;j<48;j++)quad([center,p(th,TAU*j/48),p(th,TAU*(j+1)/48)],'rgba(200,117,52,.72)');
 }else{
  for(let j=0;j<48;j++)quad([p(th-.045,TAU*j/48),p(th+.045,TAU*j/48),p(th+.045,TAU*(j+1)/48),p(th-.045,TAU*(j+1)/48)],'rgba(200,117,52,.8)');
 }
 polys.sort((a,b)=>a.z-b.z);polys.forEach(q=>line(q.p,q.col,.35,q.col));
 line([projection([-Math.PI,0,0]),projection([Math.PI,0,0])],'#203c46',1);
 const [x,y]=cyc(th),dx=1-Math.cos(th),ds=2*Math.sin(th/2);
 $('readout').textContent=`θ = ${fmt(th)} rad；a = ${fmt(a)} 米。当前高度 y = ${fmt(a*y)} 米。${kind==='disk'?'体积密度 dV/dθ = '+fmt(Math.PI*a**3*y*y*dx)+' 立方米/弧度':'表面积密度 dS/dθ = '+fmt(2*Math.PI*a*a*y*ds)+' 平方米/弧度'}。`;
 text(kind==='disk'?'橙色圆盘内部属于实心截面':'橙色窄带沿着斜向母线',18,28);
}
function rollDraw(){
 const t=val('theta'),a=val('radius'),scale=Math.min((W-55)/9.5,(H-75)/2.8),p=(x,y)=>[30+(x+1.1)*scale,H-42-y*scale];
 line([p(-1,0),p(8,0)],'#95a9ae',1);
 line(Array.from({length:181},(_,i)=>p(...cyc(TAU*i/180))),'#d1dfe1',1);
 line(Array.from({length:181},(_,i)=>p(...cyc(t*i/180))));
 const center=p(t,1),point=p(...cyc(t));
 line(Array.from({length:101},(_,i)=>p(t+Math.cos(TAU*i/100),1+Math.sin(TAU*i/100))),'#c87534');
 line([center,point],'#c87534');dot(center,'#203c46',3);dot(point);text('C',center[0]+7,center[1]-7);text('P',point[0]+7,point[1]-7);
 $('readout').textContent=`θ = ${fmt(t)} rad；a = ${fmt(a)} 米。轮心横移 ${fmt(a*t)} 米；白点 P = (${fmt(a*cyc(t)[0])}, ${fmt(a*cyc(t)[1])}) 米。每转一弧度对应的瞬时路程为 ${fmt(2*a*Math.abs(Math.sin(t/2)))} 米。`;
}
function timeDraw(){
 const a=val('radius'),g=9.81,T=Math.PI*Math.sqrt(a/g),omega=.5*Math.sqrt(g/a),scale=Math.min((W-45)/7.2,(H/3-24)/2.4),colors=['#24677b','#c87534','#647c4d'];
 const positions=[];
 for(let j=0;j<3;j++){
  const floor=(j+1)*H/3-12,p=(x,h)=>[W/2+x*scale,floor-h*scale];
  line(Array.from({length:161},(_,i)=>{const u=-Math.PI+TAU*i/160;return p(u+Math.sin(u),1-Math.cos(u))}),'#adc3c8',1.4);
  const u0=val('u'+(j+1)),s0=4*a*Math.sin(u0/2),s=time>=T?0:s0*Math.cos(omega*time),u=2*Math.asin(Math.max(0,s/(4*a)));
  dot(p(u+Math.sin(u),1-Math.cos(u)),colors[j],6);text(`${j+1}号  u₀ = ${u0.toFixed(1)}`,14,j*H/3+18);positions.push(s/a);
 }
 $('readout').textContent=`经过 ${fmt(time)} 秒；a = ${fmt(a)} 米。三球距谷底的弧长 / a 为 ${positions.map(fmt).join('，')}。${time>=T?'三球已到谷底。':'可暂停比较当前位置。'}`;
}
function draw(){if($('stage').hidden)return;ctx.clearRect(0,0,W,H);if(mode==='roll')rollDraw();else if(mode==='solid')solidDraw();else timeDraw()}
function stop(){running=false;last=0;if($('play'))$('play').textContent=mode==='roll'?'开始滚动':'同时释放'}
function frame(ms){if(!running)return;const dt=last?(ms-last)/1000:0;last=ms;
 if(mode==='roll'){$('theta').value=Math.min(TAU,val('theta')+dt*.8);if(val('theta')>=TAU)stop()}
 else{const T=Math.PI*Math.sqrt(val('radius')/9.81);time=Math.min(T,time+dt);if(time>=T)stop()}
 draw();if(running)requestAnimationFrame(frame)
}
$('reveal').onclick=()=>{if(!$('guess').value){$('feedback').textContent='请先选择一个预测。';return}$('feedback').textContent='已记录预测，请用图形检验。';$('stage').hidden=false;$('reveal').disabled=true;$('guess').disabled=true;resize()};
if($('play'))$('play').onclick=()=>{if(running){stop();draw();return}if(mode==='roll'&&val('theta')>=TAU)$('theta').value=0;if(mode==='time'&&time>=Math.PI*Math.sqrt(val('radius')/9.81))time=0;running=true;last=0;$('play').textContent='暂停';requestAnimationFrame(frame)};
document.querySelectorAll('#stage input,#stage select').forEach(e=>e.oninput=()=>{stop();time=0;draw()});
$('reset').onclick=()=>{stop();time=0;yaw=-.5;pitch=.45;document.querySelectorAll('#stage input').forEach(e=>e.value=e.defaultValue);if($('kind'))$('kind').value='disk';$('stage').hidden=true;$('reveal').disabled=false;$('guess').disabled=false;$('guess').value='';$('feedback').textContent='';document.querySelectorAll('details').forEach(d=>d.open=false)};
if(mode==='solid'){canvas.onpointerdown=e=>{drag=[e.clientX,e.clientY];canvas.setPointerCapture(e.pointerId)};canvas.onpointermove=e=>{if(!drag)return;yaw+=(e.clientX-drag[0])*.01;pitch=Math.max(-1.2,Math.min(1.2,pitch+(e.clientY-drag[1])*.01));drag=[e.clientX,e.clientY];draw()};canvas.onpointerup=canvas.onpointercancel=()=>drag=null}
window.addEventListener('resize',resize);
