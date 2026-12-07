"use strict";
const $=id=>document.getElementById(id);
const mode=document.body.dataset.mode;
let opened=false;
const data=mode==='time'?JSON.parse($('trajectory').textContent):null;
function chart(canvas,xmax,ymin,ymax,xlabel,ylabel,curves=[],dots=[]){
  const ratio=window.devicePixelRatio||1,w=canvas.clientWidth,h=canvas.clientHeight;
  canvas.width=w*ratio;canvas.height=h*ratio;
  const c=canvas.getContext('2d');c.scale(ratio,ratio);c.clearRect(0,0,w,h);
  const L=54,R=28,T=30,B=48,px=x=>L+x/xmax*(w-L-R),py=y=>h-B-(y-ymin)/(ymax-ymin)*(h-T-B);
  c.font='14px system-ui';c.fillStyle='#23414c';c.strokeStyle='#6f858d';
  c.beginPath();c.moveTo(L,T);c.lineTo(L,h-B);c.lineTo(w-R,h-B);c.stroke();
  for(let i=0;i<=4;i++){let x=xmax*i/4,y=ymin+(ymax-ymin)*i/4;c.fillText(x.toFixed(2),px(x)-14,h-B+24);c.fillText(y.toFixed(2),3,py(y)+4)}
  c.fillText(xlabel,w/2-36,h-6);c.fillText(ylabel,L+4,20);
  for(const line of curves){c.strokeStyle=line.color;c.setLineDash(line.dash||[]);c.lineWidth=2;c.beginPath();line.points.forEach((p,i)=>i?c.lineTo(px(p[0]),py(p[1])):c.moveTo(px(p[0]),py(p[1])));c.stroke()}
  c.setLineDash([]);for(const p of dots){c.fillStyle=p.color;c.beginPath();c.arc(px(p.x),py(p.y),5,0,Math.PI*2);c.fill()}
}
function update(){
  let v=+$('slider').value;
  if(mode==='time'){
    let j=Math.min(data.length-1,Math.round(v/.02)),[t,x,y]=data[j];
    $('numbers').textContent=`t=${t.toFixed(2)} 年；兔子 x=${x.toFixed(5)} 百只；狐狸 y=${y.toFixed(5)} 百只`;
    let lines=opened?[{points:data.map(p=>[p[0],p[1]]),color:'#167d9a'},{points:data.map(p=>[p[0],p[2]]),color:'#c56837',dash:[6,4]},{points:[[t,0],[t,2.5]],color:'#8d9da2'}]:[];
    chart($('left'),15,0,2.5,'时间（年）','数量（百只）',lines,opened?[{x:t,y:x,color:'#167d9a'},{x:t,y:y,color:'#c56837'}]:[]);
    chart($('right'),2.5,0,2.5,'兔子 x（百只）','狐狸 y（百只）',opened?[{points:data.map(p=>[p[1],p[2]]),color:'#8d9da2'},{points:[[1,0],[1,2.5]],color:'#cad5d6',dash:[4,4]},{points:[[0,1],[2.5,1]],color:'#cad5d6',dash:[4,4]}]:[],opened?[{x,y,color:'#c56837'}]:[]);
  }else{
    let x=1,y=1-1/v,ok=y>0;
    $('numbers').textContent=opened?`K=${v.toFixed(2)} 百只；候选平衡 (x,y)=(${x.toFixed(5)}, ${y.toFixed(5)})；${ok?'两个坐标均正':'没有正共存候选'}`:`当前 K=${v.toFixed(2)} 百只`;
    chart($('left'),2.5,-.8,1.4,'兔子 x（百只）','狐狸 y（百只）',opened?[{points:[[0,0],[2.5,0]],color:'#889da5',dash:[6,4]}]:[],opened?[{x,y,color:ok?'#167d9a':'#c56837'}]:[]);
  }
}
$('reveal').onclick=()=>{
  if($('guess').value===''){$('feedback').textContent='请先选一个预测。';return}
  let expected=mode==='time'?+(data[150][2]>data[150][1]):0;
  $('feedback').textContent=(+$('guess').value===expected?'预测符合本次模型结果。':'请结合显示的图重新检查预测。')+' 在正文中解释原因，网页数据核对不代替解释。';
  opened=true;update();
};
$('reset').onclick=()=>{opened=false;$('guess').value='';$('slider').value=mode==='time'?'0':'2';$('feedback').textContent='已恢复。请重新作出预测。';update()};
$('slider').oninput=update;
new ResizeObserver(update).observe(document.body);
update();
