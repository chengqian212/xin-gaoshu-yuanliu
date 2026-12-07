const slider=document.getElementById('parameter'), canvas=document.getElementById('plot');
const ctx=canvas.getContext('2d'), readout=document.getElementById('readout');
let shown=false;
function draw(){
 const p=Number(slider.value);document.getElementById('value').textContent=p;
 const cut=document.getElementById('cut');
 const eps=cut?10**(-Number(cut.value)):.015;
 if(cut)document.getElementById('cutvalue').textContent=cut.value;
 if(!shown)return;
 ctx.clearRect(0,0,840,360);ctx.font='17px system-ui';ctx.fillStyle='#183047';
 const xmax=mode==='a'?8:mode==='b'?1:20,ymax=mode==='b'?8:1.1;
 const X=x=>55+x/xmax*745,Y=y=>300-y/ymax*245;
 ctx.strokeStyle='#435b67';ctx.beginPath();ctx.moveTo(55,30);ctx.lineTo(55,300);ctx.lineTo(810,300);ctx.stroke();
 ctx.fillText('0',35,322);ctx.fillText(String(xmax),778,322);ctx.fillText('x',812,322);ctx.fillText(String(ymax),12,60);
 const f=x=>mode==='b'?x**(-p):mode==='c'?x**(-2):1/x;
 const start=mode==='b'?eps:1;
 ctx.save();ctx.beginPath();ctx.rect(55,40,745,260);ctx.clip();
 ctx.beginPath();ctx.moveTo(X(start),Y(f(start)));
 for(let i=1;i<=600;i++){const x=start+(xmax-start)*i/600;ctx.lineTo(X(x),Y(f(x)));}
 ctx.strokeStyle='#246d8e';ctx.lineWidth=2;ctx.stroke();
 const shadeStart=mode==='c'?p:mode==='b'?eps:1;
 const shadeEnd=mode==='c'?20:mode==='b'?1:p;
 ctx.beginPath();ctx.moveTo(X(shadeStart),300);
 for(let i=0;i<=400;i++){const x=shadeStart+(shadeEnd-shadeStart)*i/400;ctx.lineTo(X(x),Y(f(x)));}
 ctx.lineTo(X(shadeEnd),300);ctx.closePath();ctx.fillStyle='rgba(49,143,155,.25)';ctx.fill();
 if(mode==='a'){
  ctx.strokeStyle='#d16a32';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(X(p),300);ctx.lineTo(X(p),Y(1/p));ctx.stroke();
 }
 ctx.restore();
 if(mode==='a')readout.textContent=`截面 x=${p}，半径约 ${(1/p).toFixed(4)}，圆盘面积约 ${(Math.PI/p**2).toFixed(4)}。蓝色区域为轴截面轮廓下方的面积，圆盘体积另由 Notebook 计算。`;
 if(mode==='b')readout.textContent=`固定视窗 0<x≤1，0≤y≤8。阴影从 ε=${eps} 画到 1；曲线超出上边界时被视窗裁切。0 与 ε 之间仍有未显示的区域。连续改 q 与 ε，比较高度和新增区域，截断积分在 X06 比较。`;
 if(mode==='c')readout.textContent=`阴影只画了 R=${p} 到 20 的未算面积。20 以外仍有尾部，总尾部的上界为 1/R。不要把视窗内阴影当成整个尾部。`;
}
slider.addEventListener('input',draw);
if(document.getElementById('cut'))document.getElementById('cut').addEventListener('input',draw);
document.getElementById('show').onclick=()=>{shown=true;canvas.hidden=false;readout.hidden=false;draw();};
document.getElementById('reset').onclick=()=>{shown=false;document.querySelectorAll('input').forEach(x=>x.value=x.defaultValue);canvas.hidden=true;readout.hidden=true;document.querySelector('details').open=false;draw();};
draw();
