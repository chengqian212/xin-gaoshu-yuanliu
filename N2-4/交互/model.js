'use strict';
(() => {
const $=id=>document.getElementById(id), model=document.body.dataset.model;
const canvas=$('plot'), ctx=canvas.getContext('2d'), feedback=$('feedback');
const inputs=[...document.querySelectorAll('.panel input:not(#guess),.panel select')];
const initial=inputs.map(el=>el.value); let revealed=false;
const fmt=x=>x===0?'0':Number(Number(x).toPrecision(9)).toString();
const finite=(id,lo,hi)=>{const el=$(id);if(el.value.trim()==='')throw Error('请把参数填写完整。');const n=Number(el.value);if(!Number.isFinite(n)||n<lo||n>hi)throw Error(`参数须在${lo}到${hi}之间。`);return n;};
const data=()=>{
 if(model==='circle'){
  const r=finite('radius',1,100),e=finite('epsilon',.0001,50),t=finite('fraction',-1,1);
  if(e>r/2)throw Error('误差限ε须满足0<ε≤r/2。');
  const h=e*t,delta=Math.PI*(2*r*h+h*h),dy=2*Math.PI*r*h,E1=2*Math.PI*r*e,E=E1+Math.PI*e*e;
  return {r,e,t,h,delta,dy,E1,E,target:2*r*h,rows:[['实际h / mm',h],['dA / mm²',dy],['真实ΔA / mm²',delta],['一阶估计量E₁ / mm²',E1],['严格上界E / mm²',E],['两界相差 / mm²',Math.PI*e*e],['相对名义面积的严格界',2*e/r+(e/r)**2]]};
 }
 const a=finite('base',-2,2),h=finite('step',model==='chain'?-.1:-.3,model==='chain'?.1:.3);
 if(model==='tangent'){const dy=2*a*h,delta=dy+h*h;return{a,h,dy,delta,target:dy,rows:[['dx',h],['dy',dy],['真实Δy',delta],['余项',h*h],['余项/h',h===0?'h=0时不作除法':h]]};}
 const u=a*a,du=2*a*h,deltaU=du+h*h,dy=3*u*u*du,mixed=3*u*u*deltaU;
 const coefficients=[1,6,15,20,15,6,1];let delta=0;for(let k=1;k<=6;k++)delta+=coefficients[k]*a**(6-k)*h**k;
 const selected=$('transfer').value==='du'?dy:mixed;
 return{a,h,u,du,deltaU,dy,mixed,delta,selected,target:dy,rows:[['du',du],['真实Δu',deltaU],['逐层dy',dy],['合成dy',6*a**5*h],['当前路径的估计值',selected],['真实Δy',delta],['真实Δy减当前估计',delta-selected]]};
};
function text(s,x,y,color='#23384b',size=24){ctx.fillStyle=color;ctx.font=`${size}px system-ui`;ctx.fillText(s,x,y);}
function clear(){ctx.clearRect(0,0,900,480);}
function waiting(){clear();text('先留下预测，再揭晓图形与数据',100,220,'#50697d',30);}
function curvePlot(funA,funB,xmin,xmax,xlabel,ylabel,selected){
 let vals=[];for(let i=0;i<=200;i++){const x=xmin+(xmax-xmin)*i/200;vals.push(funA(x),funB(x));}
 let ymin=Math.min(0,...vals),ymax=Math.max(0,...vals);const pad=Math.max((ymax-ymin)*.14,.01);ymin-=pad;ymax+=pad;
 const X=x=>80+(x-xmin)/(xmax-xmin)*720,Y=y=>385-(y-ymin)/(ymax-ymin)*310;
 ctx.strokeStyle='#bccbd6';ctx.lineWidth=1;ctx.strokeRect(80,75,720,310);
 const line=(fun,color,dash=[])=>{ctx.beginPath();ctx.strokeStyle=color;ctx.lineWidth=3;ctx.setLineDash(dash);for(let i=0;i<=200;i++){let x=xmin+(xmax-xmin)*i/200;let y=fun(x);i?ctx.lineTo(X(x),Y(y)):ctx.moveTo(X(x),Y(y));}ctx.stroke();ctx.setLineDash([]);};
 line(funA,'#168b88');line(funB,'#bf7927',[10,6]);
 for(let i=0;i<5;i++){const x=xmin+(xmax-xmin)*i/4;text(fmt(x),X(x)-20,415,'#50697d',19);const y=ymin+(ymax-ymin)*i/4;text(Number(y.toPrecision(4)).toString(),4,Y(y)+6,'#50697d',16);}
 text(xlabel,750,455);text(ylabel,82,40);
 if(selected!==undefined){const p=funA(selected),q=funB(selected);ctx.strokeStyle='#805aa2';ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(X(selected),Y(p));ctx.lineTo(X(selected),Y(q));ctx.stroke();for(const [v,c]of[[p,'#168b88'],[q,'#bf7927']]){ctx.beginPath();ctx.fillStyle=c;ctx.arc(X(selected),Y(v),6,0,2*Math.PI);ctx.fill();}}
 return{X,Y,line};
}
function draw(d){clear();
 if(model==='tangent'){const chart=curvePlot(x=>2*d.a*x+x*x,x=>2*d.a*x,-.3,.3,'h','纵向变化',d.h);text('青色曲线变化　橙色切线变化',210,72,'#23384b',22);text('Q',chart.X(d.h)+10,chart.Y(d.delta)-12,'#168b88',22);text('T',chart.X(d.h)+10,chart.Y(d.dy)+28,'#bf7927',22);}
 else if(model==='circle'){
  const chart=curvePlot(t=>Math.abs(Math.PI*(2*d.r*d.e*t+(d.e*t)**2)),()=>d.E,-1,1,'h/ε','面积误差 / mm²',d.t);
  chart.line(()=>d.E1,'#a35642',[5,5]);text('青色实际误差　橙色E　红色E₁',190,72,'#23384b',22);
 }else{
  text('x → u=x² → y=u³',210,60,'#23384b',30);
  const diffs=[d.delta-d.dy,d.delta-d.selected],range=Math.max(...diffs.map(Math.abs),1e-8),X=v=>450+v/range*300;
  ctx.strokeStyle='#9dafbd';ctx.beginPath();ctx.moveTo(450,110);ctx.lineTo(450,370);ctx.stroke();
  ['真实Δy减逐层dy','真实Δy减当前路径'].forEach((label,i)=>{const y=170+i*110;text(label,65,y-25,'#23384b',23);ctx.fillStyle=i?'#bf7927':'#168b88';ctx.fillRect(Math.min(450,X(diffs[i])),y,Math.max(2,Math.abs(X(diffs[i])-450)),23);text(fmt(diffs[i]),80,y+50,'#50697d',23);});
  text('竖线对应误差0；条形按本次差值缩放',160,445,'#50697d',22);
 }
}
function show(d){$('results').hidden=false;$('values').replaceChildren();for(const [key,value]of d.rows){const row=document.createElement('tr');const a=document.createElement('td'),b=document.createElement('td');a.textContent=key;b.textContent=typeof value==='number'?fmt(value):value;row.append(a,b);$('values').append(row);}draw(d);}
$('reveal').addEventListener('click',()=>{try{const d=data(),raw=$('guess').value;if(!raw.trim()||!Number.isFinite(Number(raw)))throw Error('请先填写一个有限实数作为预测。');const good=Math.abs(Number(raw)-d.target)<=Math.max(1e-10,1e-9*Math.abs(d.target));revealed=true;feedback.classList.remove('error');feedback.textContent=good?'预测与这组参数的计算一致。现在可以改参比较。':'预测与计算有差别。先比较表格，再回到Notebook解释原因。';show(d);}catch(err){feedback.textContent=err.message;feedback.classList.add('error');}});
inputs.forEach(el=>el.addEventListener('input',()=>{if(!revealed)return;try{show(data());feedback.classList.remove('error');feedback.textContent='正在探索新参数；原预测只对应揭晓时的参数。需要重新预测时请重置。';}catch(err){$('results').hidden=true;waiting();feedback.textContent=err.message;feedback.classList.add('error');}}));
$('reset').addEventListener('click',()=>{inputs.forEach((el,i)=>el.value=initial[i]);revealed=false;$('guess').value='';$('results').hidden=true;feedback.classList.remove('error');feedback.textContent='已重置。请先预测，再揭晓。';waiting();});waiting();
})();
