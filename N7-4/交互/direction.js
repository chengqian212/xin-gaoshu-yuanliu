"use strict";
const $=id=>document.getElementById(id);
const cases=[[2,1],[1,1],[1.5,.5],[.5,1.5],[1.2,1.4],[.99,1.01]];
let index=0,revealed=false;
const word=n=>n>0?'增加':n<0?'减少':'瞬时不变';
function draw(){
  const canvas=$('scene'),w=canvas.clientWidth,h=canvas.clientHeight,r=devicePixelRatio||1;
  canvas.width=w*r;canvas.height=h*r;
  const c=canvas.getContext('2d');c.scale(r,r);c.clearRect(0,0,w,h);
  const L=54,B=45,T=30,R=20,px=x=>L+x/2.5*(w-L-R),py=y=>h-B-y/2.5*(h-T-B);
  c.font='14px system-ui';c.strokeStyle='#809295';c.fillStyle='#233d49';c.beginPath();c.moveTo(L,T);c.lineTo(L,h-B);c.lineTo(w-R,h-B);c.stroke();
  for(let v=0;v<=2;v++){c.fillText(v,px(v)-4,h-B+21);c.fillText(v,25,py(v)+4)}
  c.fillText('兔子 x（百只）',w/2-35,h-5);c.fillText('狐狸 y（百只）',L,20);
  c.setLineDash([5,4]);c.beginPath();c.moveTo(px(1),T);c.lineTo(px(1),h-B);c.moveTo(L,py(1));c.lineTo(w-R,py(1));c.stroke();c.setLineDash([]);
  const [x,y]=cases[index],dx=x*(1-y),dy=y*(x-1);
  c.fillStyle='#167d9a';c.beginPath();c.arc(px(x),py(y),6,0,Math.PI*2);c.fill();
  if(revealed){
    const n=Math.hypot(dx,dy);
    if(n>0){const sx=px(x),sy=py(y),ex=sx+38*dx/n,ey=sy-38*dy/n;
      c.strokeStyle='#c56837';c.lineWidth=3;c.beginPath();c.moveTo(sx,sy);c.lineTo(ex,ey);c.stroke();
      const angle=Math.atan2(ey-sy,ex-sx);c.beginPath();c.moveTo(ex,ey);c.lineTo(ex-10*Math.cos(angle-.45),ey-10*Math.sin(angle-.45));c.moveTo(ex,ey);c.lineTo(ex-10*Math.cos(angle+.45),ey-10*Math.sin(angle+.45));c.stroke();
    }else{c.fillStyle='#233d49';c.fillText('平衡点',px(x)+12,py(y)-12)}
  }
}
function start(){revealed=false;$('rabbit').value='';$('fox').value='';$('next').disabled=true;
  const [x,y]=cases[index];$('state').textContent=`第${index+1}/${cases.length}个状态，x=${x.toFixed(2)}，y=${y.toFixed(2)}`;
  $('feedback').textContent='先选择两个方向，再看结果。';draw();}
$('reveal').onclick=()=>{
  if($('rabbit').value===''||$('fox').value===''){$('feedback').textContent='请先为两种动物都选一个方向。';return}
  const [x,y]=cases[index],dx=x*(1-y),dy=y*(x-1),ok=+$('rabbit').value===Math.sign(dx)&&+$('fox').value===Math.sign(dy);
  $('feedback').textContent=`${ok?'本次判断正确。':'请对照因子的符号重新解释。'} x′=${dx.toFixed(5)}，y′=${dy.toFixed(5)}（百只/年）；兔子${word(dx)}，狐狸${word(dy)}。`;
  revealed=true;$('next').disabled=false;draw();
};
$('next').onclick=()=>{index=(index+1)%cases.length;start()};
$('reset').onclick=()=>{index=0;start()};
new ResizeObserver(draw).observe(document.body);start();
