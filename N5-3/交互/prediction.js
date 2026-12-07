const $=id=>document.getElementById(id);
const controls=mode==='c'?[$('r'),$('tol')]:[$('p'),$('k')];
const area=(p,R)=>p===1?Math.log(R):Math.expm1((1-p)*Math.log(R))/(1-p);
const near=(q,e)=>q===1?-Math.log(e):-Math.expm1((1-q)*Math.log(e))/(1-q);
function labels(){if(mode==='c')$('rv').textContent=$('r').value;else{$('pv').textContent=$('p').value;$('kv').textContent=$('k').value;}}
function invalidate(){labels();$('guess').value='';$('plot').hidden=true;$('results').hidden=true;$('results').textContent='';$('feedback').textContent='参数已改变，请重新预测。';document.querySelector('details').open=false;}
function graph(p,k){
 const c=$('plot'),ctx=c.getContext('2d');ctx.clearRect(0,0,720,340);
 const X=u=>55+u*620,Y=y=>285-y*225;
 ctx.font='16px system-ui';ctx.fillStyle='#193747';ctx.strokeStyle='#657580';
 ctx.beginPath();ctx.moveTo(55,35);ctx.lineTo(55,285);ctx.lineTo(690,285);ctx.stroke();
 let fun,shade,axis;
 if(mode==='a'){
   // 横轴为log10(x)，画的是原函数高度，数值面积另列。
   fun=u=>10**(-p*k*u);shade=u=>u>=1-1/k;axis=`横坐标为 log10(x)，从 0 到 ${k}`;
 }else if(mode==='b'){
   // 对数坐标使很小的截断距离仍可辨认；图上面积不代表原面积。
   fun=u=>p*k*u/12;shade=u=>u>=1-1/k;axis=`横坐标 -log10(x)，从 0 到 ${k}；纵坐标 log10(y)，从 0 到 12`;
 }else{
   const r=Number($('r').value);fun=u=>1-u;shade=u=>false;axis='横坐标 log10(R)，从 0 到 log10(2000)；纵轴也取对数';
 }
 ctx.beginPath();for(let i=0;i<=600;i++){const u=i/600;(i?ctx.lineTo:ctx.moveTo).call(ctx,X(u),Y(fun(u)));}
 ctx.strokeStyle='#287a98';ctx.lineWidth=2;ctx.stroke();
 ctx.fillStyle='rgba(194,117,54,.28)';for(let i=0;i<600;i++){const u=(i+.5)/600;if(shade(u))ctx.fillRect(X(i/600),Y(fun(u)),620/600,285-Y(fun(u)));}
 if(mode==='c'){
   const scale=Math.log10(2000),r=Number($('r').value),tol=Number($('tol').value);
   const ux=Math.log10(r)/scale,yt=1+Math.log10(tol)/scale;
   ctx.setLineDash([6,4]);ctx.strokeStyle='#c27536';ctx.beginPath();ctx.moveTo(55,Y(yt));ctx.lineTo(675,Y(yt));ctx.stroke();ctx.setLineDash([]);
   ctx.fillStyle='#c27536';ctx.beginPath();ctx.arc(X(ux),Y(1-ux),6,0,2*Math.PI);ctx.fill();
 }
 ctx.fillStyle='#193747';ctx.fillText(axis,15,322);
 ctx.fillText(mode==='b'?'12':'1',22,65);ctx.fillText(mode==='c'?'0.0005':'0',5,290);
}
function reveal(){
 if(!$('guess').value){$('feedback').textContent='请先选择预测，结果仍未揭晓。';return;}
 let actual,rows,p,k;
 if(mode==='c'){
  const r=Number($('r').value),tol=Number($('tol').value),bound=1/r;
  actual=bound<=tol?'pass':'fail';
  rows=[['R',r],['容差',tol],['尾部上界 1/R',bound.toPrecision(10)],['结论',actual==='pass'?'上界能保证达标':'上界尚不能保证']];
 }else{
  p=Number($('p').value);k=Number($('k').value);
  const now=mode==='a'?area(p,10**k)-area(p,10**(k-1)):near(p,10**(-k))-near(p,10**(1-k));
  const prev=mode==='a'?area(p,10**(k-1))-area(p,10**(k-2)):near(p,10**(1-k))-near(p,10**(2-k));
  actual=p===1?'same':(mode==='a'?(p<1?'larger':'smaller'):(p>1?'larger':'smaller'));
  rows=[['前一次新增面积',prev.toPrecision(10)],['本次新增面积',now.toPrecision(10)],['本次 / 前次',(now/prev).toPrecision(10)],['结论',({larger:'更大',same:'相同',smaller:'更小'})[actual]]];
 }
 $('feedback').textContent=$('guess').value===actual?'预测与结果一致。请解释原因。':'预测与结果不同。请对照变化量重新解释。';
 $('results').innerHTML='<table>'+rows.map(([a,b])=>`<tr><th>${a}</th><td>${b}</td></tr>`).join('')+'</table><p>'+(mode==='c'?'蓝线是尾部上界，圆点是所选R，横虚线是容差。两轴取对数。':'阴影只定位本次增加的区间。横轴采用对数坐标，图上阴影不能直接量作原积分面积，面积以表格为准。')+'</p>';
 $('results').hidden=false;$('plot').hidden=false;graph(p,k);
}
controls.forEach(x=>x.addEventListener('input',invalidate));
$('reveal').addEventListener('click',reveal);
$('reset').addEventListener('click',()=>{document.querySelectorAll('input').forEach(x=>x.value=x.defaultValue);if($('tol'))$('tol').value='0.01';invalidate();$('feedback').textContent='已重置。先作预测，再揭晓结果。';});
labels();
