'use strict';
const $=id=>document.getElementById(id);
const W=t=>t*(1-t*t)/2;
const num=x=>Number(x).toPrecision(7);
function line(ctx,x1,y1,x2,y2,color='#82939a',width=1){ctx.strokeStyle=color;ctx.lineWidth=width;ctx.beginPath();ctx.moveTo(x1,y1);ctx.lineTo(x2,y2);ctx.stroke();}
function graph(ctx,f,box,xmin,xmax,ymin,ymax,color='#237b8e'){
  const [x,y,w,h]=box,px=t=>x+w*(t-xmin)/(xmax-xmin),py=v=>y+h-h*(v-ymin)/(ymax-ymin);
  ctx.save();ctx.beginPath();ctx.rect(x,y,w,h);ctx.clip();
  if(ymin<=0&&ymax>=0)line(ctx,x,py(0),x+w,py(0));
  ctx.strokeStyle=color;ctx.lineWidth=2;ctx.beginPath();
  for(let i=0;i<=500;i++){let t=xmin+(xmax-xmin)*i/500,v=f(t);i?ctx.lineTo(px(t),py(v)):ctx.moveTo(px(t),py(v));}ctx.stroke();ctx.restore();
  ctx.strokeStyle='#c1cdd1';ctx.strokeRect(x,y,w,h);return {px,py};
}
function dot(ctx,x,y,color='#a45a31'){ctx.fillStyle=color;ctx.beginPath();ctx.arc(x,y,5,0,2*Math.PI);ctx.fill();}
function text(ctx,s,x,y){ctx.fillStyle='#29424b';ctx.font='16px sans-serif';ctx.fillText(s,x,y);}
function gate(draw,validate=()=>true){
 const choice=$('prediction'),reveal=$('reveal'),panel=$('panel');
 choice.addEventListener('change',()=>{reveal.disabled=!choice.value;});
 reveal.addEventListener('click',()=>{if(!choice.value||!validate())return;panel.hidden=false;$('feedback').textContent='预测已记录，请用下面的变化检验理由。';draw();});
 $('reset').addEventListener('click',()=>{choice.value='';reveal.disabled=true;panel.hidden=true;panel.querySelectorAll('details').forEach(d=>d.open=false);$('feedback').textContent='已重置，请重新预测。';});
 return ()=>{choice.value='';reveal.disabled=true;panel.hidden=true;panel.querySelectorAll('details').forEach(d=>d.open=false);$('feedback').textContent='条件已变，请重新预测。';};
}
