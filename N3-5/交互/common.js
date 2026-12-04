const $ = id => document.getElementById(id);
const f = x => x*x*x-x-1;
const df = x => 3*x*x-1;
const fmt = x => Number.isFinite(x)?Number(x).toPrecision(10):'无效';
function numberInput(id,low,high){
  const text=$(id).value.trim(),v=Number(text);
  if(!text||!Number.isFinite(v)||v<low||v>high)throw new Error('请按标注范围填写有限数。');
  return v;
}
function prediction(){if(!$('predict').value){$('notice').textContent='请先选择一个预测，暂时拿不准也可以。';return false;}return true;}
function lock(){
  $('predict').value='';$('results').hidden=true;$('question-image').hidden=false;
  document.querySelectorAll('[data-after]').forEach(b=>b.disabled=true);
  document.querySelectorAll('details').forEach(d=>d.open=false);
  $('notice').textContent='先判断，再显示结果。';
}
function reveal(){
  $('results').hidden=false;$('question-image').hidden=true;
  document.querySelectorAll('[data-after]').forEach(b=>b.disabled=false);
}
function graph(x,nx){
  const X=t=>45+(t-.95)/1.15*510,Y=v=>285-(v+1.3)/7.3*245;
  let path='';for(let i=0;i<=350;i++){const t=.95+1.15*i/350;path+=(i?'L':'M')+X(t)+','+Y(f(t));}
  let s='<svg role="img" aria-label="函数、当前切线和回曲线的竖线" viewBox="0 0 580 330"><defs><clipPath id="clip"><rect x="45" y="35" width="510" height="250"/></clipPath></defs>';
  s+='<path d="M45 '+Y(0)+'H555" stroke="#889ba0"/><g clip-path="url(#clip)"><path d="'+path+'" fill="none" stroke="#28678a" stroke-width="3"/>';
  if(Number.isFinite(x)){
    s+='<path d="M'+X(.95)+','+Y(f(x)+df(x)*(.95-x))+'L'+X(2.1)+','+Y(f(x)+df(x)*(2.1-x))+'" stroke="#bc6b33" fill="none" stroke-width="2"/>';
    s+='<circle cx="'+X(x)+'" cy="'+Y(f(x))+'" r="5" fill="#28678a"/>';
    if(Number.isFinite(nx))s+='<path d="M'+X(nx)+','+Y(0)+'V'+Y(f(nx))+'" stroke="#27877c" stroke-dasharray="5 4"/>';
  }
  return s+'</g><text x="45" y="315">横坐标 0.95 至 2.1</text><text x="45" y="25">蓝色曲线，橙色切线，绿色返回曲线</text></svg>';
}
