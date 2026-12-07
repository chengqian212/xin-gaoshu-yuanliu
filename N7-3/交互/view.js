/* 仅负责显示和本页预测状态。改参后重新预测，不沿用旧判定。 */
const $=id=>document.getElementById(id);
let revealed=false,round=0;
function readNum(id,lo,hi){const raw=$(id).value;if(raw.trim()==='')throw Error('请先填完整参数');const v=Number(raw);if(!Number.isFinite(v)||v<lo||v>hi)throw Error('参数超出标明范围');return v}
function plot(series,end,xlabel,ylabel){
  const canvas=$('plot'),dpr=window.devicePixelRatio||1,w=canvas.clientWidth,h=canvas.clientHeight;
  canvas.width=w*dpr;canvas.height=h*dpr;const c=canvas.getContext('2d');c.scale(dpr,dpr);
  const L=65,R=25,T=25,B=58,pw=w-L-R,ph=h-T-B;
  const values=series.flatMap(s=>s.values),lo=Math.min(0,...values),hi=Math.max(0,...values),pad=Math.max(.05,(hi-lo)*.12);
  const ymin=lo-pad,ymax=hi+pad,X=x=>L+x/end*pw,Y=y=>T+(ymax-y)/(ymax-ymin)*ph;
  c.font='13px Microsoft YaHei';c.fillStyle='#40596b';c.strokeStyle='#dce4e9';
  for(let i=0;i<=4;i++){let x=end*i/4;c.beginPath();c.moveTo(X(x),T);c.lineTo(X(x),h-B);c.stroke();c.fillText(x.toFixed(2).replace(/\.00$/,''),X(x)-12,h-B+22);let y=ymin+(ymax-ymin)*i/4;c.fillText(y.toFixed(2),3,Y(y)+4)}
  c.strokeStyle='#637e90';c.beginPath();c.moveTo(L,T);c.lineTo(L,h-B);c.lineTo(w-R,h-B);c.stroke();
  for(const s of series){c.strokeStyle=s.color;c.lineWidth=2;c.beginPath();s.values.forEach((v,i)=>{const x=X(end*i/(s.values.length-1));i?c.lineTo(x,Y(v)):c.moveTo(x,Y(v))});c.stroke()}
  c.fillText(xlabel,L+pw/2-35,h-12);c.fillText(ylabel,L,T-8);
}
function clearPrediction(){revealed=false;$('reveal').hidden=true;$('feedback').textContent='参数已改变，请重新选择预测再揭晓。';$('guess').value='';try{localStorage.removeItem(document.body.dataset.key)}catch(e){}}
function reveal(){
  if(!$('guess').value){$('feedback').textContent='先选一个预测，再揭晓。';return}
  try{const result=calculate();round++;revealed=true;$('reveal').hidden=false;draw(result);const correct=$('guess').value===result.expected;
    $('feedback').textContent=(correct?'预测核对通过。':'预测需要修正。')+result.message;
    $('numbers').textContent=result.numbers;
    try{localStorage.setItem(document.body.dataset.key,JSON.stringify({version:'r3',correct,round,answer:$('guess').value,parameters:result.parameters}))}catch(e){}
  }catch(e){$('feedback').textContent=e.message;$('reveal').hidden=true;revealed=false}
}
function reset(){document.querySelector('form').reset();round=0;clearPrediction();$('feedback').textContent='已重开，请先作预测。'}
$('act').addEventListener('click',reveal);
document.querySelectorAll('[data-param]').forEach(x=>x.addEventListener('input',clearPrediction));
$('restart').addEventListener('click',reset);
window.addEventListener('resize',()=>{if(revealed)draw(calculate())});
try{localStorage.removeItem(document.body.dataset.key)}catch(e){}
