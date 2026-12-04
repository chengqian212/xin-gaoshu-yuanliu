let own=[1,2],opponent=[1,2],logs=[],n=0,theta=.1;
function update(interval,t){let[a,b]=interval;if(a===b)return interval;if(f(t)===0)return[t,t];return f(a)*f(t)<0?[a,t]:[t,b];}
function render(note=''){
  const[a,b]=own,x=Math.abs(f(a))<Math.abs(f(b))?a:b,candidate=x-f(x)/df(x);
  $('out').textContent=note+' 当前候选 '+fmt(candidate)+'；你的区间 ['+fmt(a)+', '+fmt(b)+']；宽度 '+fmt(b-a);
  const X=t=>50+(t-1)*490;let s='<svg viewBox="0 0 580 180" role="img" aria-label="你和二分法保留的区间，共用原始尺度">';
  for(const[interval,y,label]of[[own,55,'你'],[opponent,120,'二分']]){s+='<text x="5" y="'+y+'">'+label+'</text><path d="M50 '+y+'H540" stroke="#dde4e3" stroke-width="6"/><path d="M'+X(interval[0])+' '+y+'H'+X(interval[1])+'" stroke="#28678a" stroke-width="10"/>';}
  $('plot').innerHTML=s+'<text x="48" y="164">1</text><text x="534" y="164">2</text></svg>';
  $('rows').innerHTML=logs.map(r=>'<tr>'+r.map(v=>'<td>'+v+'</td>').join('')+'</tr>').join('');
  const done=b-a<=.01||n>=15;
  $('newton').disabled=done;$('middle').disabled=done;
  if(done){
    const mine=logs.find(r=>Number(r[1])<=.01)?.[0],other=logs.find(r=>Number(r[2])<=.01)?.[0];
    const result=mine===undefined?'预算内你尚未达标':other===undefined||mine<other?'你先达到宽度目标':mine===other?'同轮达到目标，平局':'二分先达到宽度目标';
    $('notice').textContent=result+'。请解释点误差与区间宽度的差别，再重置或换规则。';
  }
}
function step(mode){
  const[a,b]=own,x=Math.abs(f(a))<Math.abs(f(b))?a:b,candidate=x-f(x)/df(x);
  const accept=a+theta*(b-a)<=candidate&&candidate<=b-theta*(b-a);
  let t=(a+b)/2,kind='主动中点';
  if(mode==='newton'){if(accept){t=candidate;kind='接受牛顿';}else kind='拒绝，退回中点';}
  own=update(own,t);opponent=update(opponent,(opponent[0]+opponent[1])/2);n++;
  logs.push([n,fmt(own[1]-own[0]),fmt(opponent[1]-opponent[0]),kind]);render(kind+'。');
}
$('begin').onclick=()=>{if(!prediction())return;theta=Number($('theta').value);own=[1,2];opponent=[1,2];logs=[];n=0;reveal();render();$('notice').textContent='预测已保留，每轮选择一种操作。';};
$('newton').onclick=()=>step('newton');$('middle').onclick=()=>step('middle');
$('theta').onchange=lock;$('reset').onclick=()=>{$('theta').value='.1';$('theta').selectedIndex=0;own=[1,2];opponent=[1,2];n=0;logs=[];lock();};
