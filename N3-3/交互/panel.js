'use strict';
const mode=document.body.dataset.mode;
const byId=id=>document.getElementById(id);
const controls=byId('controls'), result=byId('result'), placeholder=byId('placeholder');
const blue='#276c94', orange='#b86a31', red='#b94940', gray='#6d7b80';
let revealed=false;
function factorial(n){let f=1;for(let k=2;k<=n;k++)f*=k;return f;}
function polynomial(x,a,n){const derivatives=[Math.sin(a),Math.cos(a),-Math.sin(a),-Math.cos(a)];let v=0;for(let k=0;k<=n;k++)v+=derivatives[k%4]*(x-a)**k/factorial(k);return v;}
function sinePolynomial(x,m){let v=0;for(let k=0;k<m;k++)v+=(-1)**k*x**(2*k+1)/factorial(2*k+1);return v;}
function errorBound(x,m){return Math.abs(x)**(2*m+1)/factorial(2*m+1);}
function number(v){return v===0?'0':Math.abs(v)<.0001?v.toExponential(5):Number(v.toPrecision(8)).toString();}
function tick(v){return v===0?'0':Math.abs(v)<.001||Math.abs(v)>9999?v.toExponential(1):Number(v.toPrecision(3)).toString();}
function table(headers,rows){return '<table><thead><tr>'+headers.map(x=>'<th>'+x+'</th>').join('')+'</tr></thead><tbody>'+rows.map(row=>'<tr>'+row.map(x=>'<td>'+x+'</td>').join('')+'</tr>').join('')+'</tbody></table>';}
function drawPlot(ctx,rect,series,range,title,xlabel,ylabel){
 const [left,top,width,height]=rect,[xmin,xmax,ymin,ymax]=range;
 const X=x=>left+(x-xmin)/(xmax-xmin)*width,Y=y=>top+height-(y-ymin)/(ymax-ymin)*height;
 ctx.font='15px system-ui';ctx.fillStyle='#243c48';ctx.textAlign='center';ctx.fillText(title,left+width/2,top-20);
 ctx.strokeStyle='#d9e2e4';ctx.lineWidth=1;
 for(let i=0;i<=4;i++){
  const py=top+height*i/4, val=ymax-(ymax-ymin)*i/4;
  ctx.beginPath();ctx.moveTo(left,py);ctx.lineTo(left+width,py);ctx.stroke();
  ctx.textAlign='right';ctx.fillStyle=gray;ctx.fillText(tick(val),left-8,py+5);
 }
 for(let i=0;i<=4;i++){
  const val=xmin+(xmax-xmin)*i/4;ctx.textAlign='center';ctx.fillStyle=gray;ctx.fillText(tick(val),X(val),top+height+22);
 }
 ctx.fillStyle='#243c48';ctx.textAlign='center';ctx.fillText(xlabel,left+width/2,top+height+48);
 ctx.save();ctx.translate(left-62,top+height/2);ctx.rotate(-Math.PI/2);ctx.fillText(ylabel,0,0);ctx.restore();
 ctx.save();ctx.beginPath();ctx.rect(left,top,width,height);ctx.clip();
 for(const line of series){ctx.strokeStyle=line.color;ctx.lineWidth=2.4;ctx.setLineDash(line.dashed?[5,4]:[]);ctx.beginPath();let started=false;
  for(const [x,y] of line.points){if(!Number.isFinite(y)){started=false;continue;}if(!started){ctx.moveTo(X(x),Y(y));started=true;}else ctx.lineTo(X(x),Y(y));}ctx.stroke();
  if(line.dots){ctx.fillStyle=line.color;for(const [x,y] of line.points){ctx.beginPath();ctx.arc(X(x),Y(y),4,0,Math.PI*2);ctx.fill();}}
 }ctx.restore();ctx.setLineDash([]);return {X,Y};
}
function samples(lo,hi,f,count=250){return Array.from({length:count+1},(_,i)=>{const x=lo+(hi-lo)*i/count;return [x,f(x)];});}
function refresh(){
 if(!revealed)return;
 const canvas=byId('graph');
 const width=Math.max(300,Math.round(canvas.getBoundingClientRect().width));
 canvas.width=width;canvas.height=mode==='flat'&&width<650?680:370;
 const ctx=canvas.getContext('2d');ctx.clearRect(0,0,canvas.width,canvas.height);
 if(mode==='center'){
  const a=+byId('a').value,n=+byId('n').value,target=1.2;
  byId('a-value').textContent=number(a);byId('n-value').textContent=n;
  const approx=polynomial(target,a,n),truth=Math.sin(target),other=a===1?0:1,reference=polynomial(target,other,n);
  drawPlot(ctx,[70,45,width-90,250],[{color:blue,points:samples(-1.5,1.6,Math.sin)},{color:gray,points:samples(-1.5,1.6,x=>polynomial(x,other,n)),dashed:true},{color:orange,points:samples(-1.5,1.6,x=>polynomial(x,a,n))},{color:red,points:[[target,truth],[target,approx]],dots:true}],[-1.5,1.6,-2,2],'中心变化与目标处差异','x / 弧度','函数值');
  byId('readout').innerHTML=table(['中心','阶数','目标处近似','目标处绝对误差'],[['当前 '+number(a),n,number(approx),number(Math.abs(approx-truth))],['对照 '+number(other),n,number(reference),number(Math.abs(reference-truth))]]);
 }else if(mode==='budget'){
  const x=+byId('x').value,epsilon=+byId('epsilon').value,cap=+byId('cap').value;
  byId('x-value').textContent=number(x);byId('cap-value').textContent=cap;
  const bounds=Array.from({length:cap},(_,i)=>[i+1,errorBound(x,i+1)]);
  const selected=bounds.find(row=>row[1]<=epsilon),minimum=selected?selected[0]:-1;
  drawPlot(ctx,[70,45,width-90,220],[{color:blue,points:bounds.map(([m,b])=>[m,b===0?-14:Math.max(-14,Math.log10(b))]),dots:true},{color:orange,points:[[1,Math.log10(epsilon)],[6,Math.log10(epsilon)]],dashed:true}],[1,6,-14,0],'上界与误差预算','非零项数 m','log10 上界');
  byId('readout').innerHTML='<p><strong>'+(minimum===-1?'按此界，可用项数中无合格方案':'按此界最少 '+minimum+' 项')+'</strong></p>'+table(['项数','近似值','可证明上界','是否达标'],bounds.map(([m,b])=>[m,number(sinePolynomial(x,m)),number(b),b<=epsilon?'是':'否']))+'<p class="note">图中低于10^-14的界压在下沿，准确读数见表。</p>';
 }else{
  const x=+byId('x').value,n=+byId('n').value,logF=-1/(x*x*Math.LN10),logRatio=logF-n*Math.log10(x);
  byId('x-value').textContent=number(x);byId('n-value').textContent=n;
  const narrow=width<650,panelWidth=narrow?width-100:(width-180)/2;
  drawPlot(ctx,[75,55,panelWidth,230],[{color:red,points:[[1,logF],[12,logF]],dots:true}],[1,12,logF-1,logF+1],'固定目标，改变阶数','阶数','log10 绝对误差');
  drawPlot(ctx,[narrow?75:160+panelWidth,narrow?390:55,panelWidth,230],[{color:blue,points:samples(.03,.8,t=>-1/(t*t*Math.LN10)-n*Math.log10(t))}],[.03,.8,-50,8],'固定阶数，改变距离','|x|','log10(F(x)/|x|^n)');
  const direct=Math.exp(-1/(x*x));
  byId('readout').innerHTML=table(['目标','阶数','log10 绝对误差','log10 相对比值'],[[number(x),n,number(logF),number(logRatio)]])+'<p>'+(direct===0?'直接浮点值已下溢，数学值仍严格为正。':'固定点 F(x)='+number(direct)+'，增加阶数不改变这个值。')+'</p><p class="note">右图仅显示对数大于−50的范围，更小的比值见读数。有限曲线展示的关系由正文证明支持。</p>';
 }
}
byId('reveal').addEventListener('click',()=>{
 const guess=document.querySelector('input[name=guess]:checked');
 if(!guess){byId('feedback').textContent='请先选择一个预测，再揭晓。';return;}
 const correct=mode==='flat'?'C':'B';
 byId('feedback').textContent=(guess.value===correct?'这次预测符合计算。':'这次预测与计算不同。')+(mode==='center'?'初始条件下中心1的误差较小。':mode==='budget'?'初始条件下按给定界最少5项。':'固定非零目标时，误差保持同一个正值。');
 revealed=true;controls.disabled=false;result.hidden=false;placeholder.hidden=true;refresh();
});
controls.addEventListener('input',refresh);controls.addEventListener('change',refresh);
window.addEventListener('resize',refresh);
byId('reset').addEventListener('click',()=>{
 revealed=false;for(const input of document.querySelectorAll('input[name=guess]'))input.checked=false;
 for(const input of controls.querySelectorAll('input'))input.value=input.defaultValue;
 for(const select of controls.querySelectorAll('select'))for(const option of select.options)option.selected=option.defaultSelected;
 if(mode==='center'){byId('a-value').textContent='0';byId('n-value').textContent='3';}
 if(mode==='budget'){byId('x-value').textContent='1.2';byId('cap-value').textContent='6';}
 if(mode==='flat'){byId('x-value').textContent='0.5';byId('n-value').textContent='2';}
 controls.disabled=true;result.hidden=true;placeholder.hidden=false;byId('readout').innerHTML='';byId('feedback').textContent='';
});
