const el=id=>document.getElementById(id);
const mode=document.body.dataset.model;
function draw(){
 const a=Number(el('a').value),x=Number(el('x').value),c=document.querySelector('canvas'),g=c.getContext('2d');
 const X=v=>70+(v+2.5)*135,Y=v=>320-v*85;
 g.clearRect(0,0,800,380);g.lineWidth=1;g.strokeStyle='#bccbd0';g.beginPath();g.moveTo(40,Y(0));g.lineTo(760,Y(0));g.stroke();
 const f=v=>a*(Math.cosh(v/a)-1)+(mode==='wall'?2-a*(Math.cosh(2/a)-1):0);
 function line(lo,hi,fn,color,width){g.beginPath();g.strokeStyle=color;g.lineWidth=width;for(let i=0;i<=200;i++){let t=lo+(hi-lo)*i/200;i?g.lineTo(X(t),Y(fn(t))):g.moveTo(X(t),Y(fn(t)))}g.stroke()}
 line(-2,2,f,'#146b82',3);g.fillStyle='#203b48';g.font='18px sans-serif';g.fillText('x / m',695,353);g.fillText('y / m',10,24);
 if(mode==='force'){
  const slope=Math.sinh(x/a),s=a*slope;
  line(0,x,f,'#bd6b24',6);line(x-.25,x+.25,v=>f(x)+slope*(v-x),'#203b48',2);
  el('readout').textContent=`a=${a.toFixed(2)} m，x=${x.toFixed(2)} m，实际链长s=${s.toFixed(6)} m，斜率s/a=${slope.toFixed(6)}。蓝色为曲线，橙色为截出链段，黑色为端点切线。`;
 }else{
  const low=x-.2,hi=x+.2,where=Math.max(low,Math.min(0,hi)),clear=f(where)-.8;
  g.fillStyle='#bdc9ce';g.fillRect(X(low),Y(.8),X(hi)-X(low),Y(0)-Y(.8));
  g.fillStyle='#bd6b24';g.beginPath();g.arc(X(where),Y(f(where)),5,0,2*Math.PI);g.fill();
  el('readout').textContent=`a=${a.toFixed(2)} m，障碍区间[${low.toFixed(2)},${hi.toFixed(2)}] m，最低检查位置x=${where.toFixed(2)} m，最小竖直净空=${clear.toFixed(6)} m。橙点标出检查位置。`;
 }
}
el('reveal').onclick=()=>{if(!el('prediction').value){alert('请先选择预测。');return}el('experiment').hidden=false;draw()};
el('reset').onclick=()=>{el('prediction').value='';el('experiment').hidden=true;el('a').value=mode==='force'?'2':'3';el('x').value=mode==='force'?'1':'0';el('readout').textContent=''};
el('a').oninput=draw;el('x').oninput=draw;
