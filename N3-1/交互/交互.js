'use strict';
const byId=id=>document.getElementById(id);
const kind=document.body.dataset.model;
const canvas=byId('plot'), ctx=canvas.getContext('2d');
let revealed=false;
function line(points,color,width=2,dashed=false){ctx.beginPath();ctx.strokeStyle=color;ctx.lineWidth=width;ctx.setLineDash(dashed?[6,4]:[]);points.forEach((p,i)=>i?ctx.lineTo(...p):ctx.moveTo(...p));ctx.stroke();ctx.setLineDash([]);}
function panel(rect,xmin,xmax,ymin,ymax,title,xlabel,ylabel){
 const [x,y,w,h]=rect;
 ctx.fillStyle='#233b49';ctx.font='15px system-ui';ctx.fillText(title,x,y-12);
 const map=(u,v)=>[x+(u-xmin)/(xmax-xmin)*w,y+h-(v-ymin)/(ymax-ymin)*h];
 for(let i=0;i<=4;i++){
  const u=xmin+(xmax-xmin)*i/4,v=ymin+(ymax-ymin)*i/4;
  line([[x+i*w/4,y],[x+i*w/4,y+h]],'#e2e8eb',1);
  line([[x,y+i*h/4],[x+w,y+i*h/4]],'#e2e8eb',1);
  ctx.fillStyle='#526571';ctx.font='11px system-ui';ctx.fillText(u.toFixed(2),x+i*w/4-10,y+h+17);ctx.fillText(v.toFixed(1),x-38,y+h-i*h/4+4);
 }
 ctx.font='12px system-ui';ctx.fillText(xlabel,x+w-45,y+h+35);ctx.fillText(ylabel,x,y-30);
 return {map,curve:(f,c,d=false)=>line(Array.from({length:301},(_,i)=>{const u=xmin+(xmax-xmin)*i/300;return map(u,f(u));}),c,2,d),point:(u,v,c)=>{const p=map(u,v);ctx.beginPath();ctx.fillStyle=c;ctx.arc(...p,4,0,2*Math.PI);ctx.fill();}};
}
function render(){
 if(!revealed)return;
 const w=canvas.clientWidth,h=canvas.clientHeight,dpr=window.devicePixelRatio||1;
 canvas.width=w*dpr;canvas.height=h*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);ctx.clearRect(0,0,w,h);
 const mobile=w<630, margin=48;
 const rects=mobile?[[margin,45,w-margin-18,180],[margin,305,w-margin-18,175]]:[[margin,45,(w-135)/2,h-100],[(w+65)/2,45,(w-135)/2,h-100]];
 const blue='#137f8e',orange='#bc721d',red='#b74645';
 if(kind==='speed'){
  const t=Number(byId('time').value),cubic=byId('model').value==='cubic';
  const s=u=>2*u+(cubic?0.04*u*(u-5)*(u-2.5):0.2*u*(u-5));
  const v=u=>60*(2+(cubic?0.04*(3*u*u-15*u+12.5):0.2*(2*u-5)));
  const a=panel(rects[0],0,5,0,10,'位置同步比较','t (min)','s (km)');a.curve(s,blue);a.curve(u=>2*u,orange,true);a.point(t,s(t),blue);a.point(t,2*t,orange);
  const b=panel(rects[1],0,5,50,190,'速度与平均速度','t (min)','v (km/h)');b.curve(v,blue);b.curve(()=>120,orange,true);b.point(t,v(t),red);
  byId('timeLabel').textContent=t.toFixed(2)+' min';
  byId('numbers').textContent=`同一时刻 t=${t.toFixed(2)} min\n实际位置 ${s(t).toFixed(4)} km，参照位置 ${(2*t).toFixed(4)} km，位置差 ${(s(t)-2*t).toFixed(4)} km\n实际速度 ${v(t).toFixed(3)} km/h，速度差 ${(v(t)-120).toFixed(3)} km/h`;
 }else{
  const end=Number(byId('b').value),t=1+(end-1)*Number(byId('time').value)/1000,k=(end*end+end+1)/(end+1);
  const a=panel(rects[0],1,end*end,0,Math.max(9,end**3+1),'同一时刻的参数点','F (m)','f (m)');a.curve(u=>u**1.5,blue);a.curve(u=>1+k*(u-1),orange,true);a.point(t*t,t**3,red);
  const m1=Math.max(1,t*t-0.3*(end*end-1)),m2=Math.min(end*end,t*t+0.3*(end*end-1));line([a.map(m1,t**3+1.5*t*(m1-t*t)),a.map(m2,t**3+1.5*t*(m2-t*t))],red);
  const b=panel(rects[1],1,end,1.3,Math.max(3.4,1.5*end+0.2),'导数比与端点增量比','t (s)',"f′/F′");b.curve(u=>1.5*u,blue);b.curve(()=>k,orange,true);b.point(t,1.5*t,red);
  const tf=Math.sqrt((end*end+end+1)/3),tF=(end+1)/2,common=2*k/3;
  b.point(tf,1.5*tf,'#7b55a1');b.point(tF,1.5*tF,'#40965c');b.point(common,k,orange);
  byId('bLabel').textContent=end.toFixed(1)+' s';byId('timeLabel').textContent=t.toFixed(3)+' s';
  byId('numbers').textContent=`同一时刻 t=${t.toFixed(3)} s，f′/F′=${(1.5*t).toFixed(5)}，端点增量比=${k.toFixed(5)}\n紫色 单独f时刻 ${tf.toFixed(6)}；绿色 单独F时刻 ${tF.toFixed(6)}；橙色 共同匹配时刻 ${common.toFixed(6)}`;
 }
}
byId('reveal').addEventListener('click',()=>{
 const guess=byId('guess').value;
 if(!guess){byId('feedback').textContent='请先选择一个预测，再查看图形。';return;}
 revealed=true;byId('experiment').hidden=false;byId('prediction').hidden=true;
 byId('feedback').textContent=guess==='different'?'预测与本例一致。再拖动参数，看看数值和图形怎样对应。':'本例的结果与你的预测不同，请用下面的同步图检查原判断。';render();
});
byId('reset').addEventListener('click',()=>{
 revealed=false;byId('guess').value='';byId('feedback').textContent='';byId('experiment').hidden=true;byId('prediction').hidden=false;
 byId('time').value=kind==='speed'?'2.5':'500';
 if(kind==='speed')byId('model').value='cubic';else byId('b').value='2';
 byId('numbers').textContent='';
});
document.querySelectorAll('input,select').forEach(e=>e.addEventListener('input',render));
window.addEventListener('resize',render);
