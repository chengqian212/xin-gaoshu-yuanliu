let xs=[];
function render(){
  const x=xs.at(-1),nx=x-f(x)/df(x);
  $('plot').innerHTML=graph(x,nx);
  $('out').textContent='当前横坐标 '+fmt(x)+'；下一候选 '+fmt(nx)+'；修正量 '+fmt(nx-x);
  $('rows').innerHTML=xs.map((v,n)=>'<tr><td>'+n+'</td><td>'+fmt(v)+'</td><td>'+fmt(f(v))+'</td></tr>').join('');
  $('step').disabled=xs.length>=9||Math.abs(f(x))<1e-13;
}
$('begin').onclick=()=>{if(!prediction())return;try{xs=[numberInput('start',1,2)];reveal();render();$('notice').textContent='预测已保留，可以逐步观察。';}catch(e){$('notice').textContent=e.message;}};
$('step').onclick=()=>{const x=xs.at(-1);xs.push(x-f(x)/df(x));render();};
$('start').oninput=()=>{xs=[];lock();};
$('reset').onclick=()=>{$('start').value=2;xs=[];lock();};
