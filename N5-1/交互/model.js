'use strict';
const mode = document.body.dataset.model;
const $ = id => document.getElementById(id);
const names = {
  strips: {id:'5-1-Y2', title:'取点高度怎样改变矩形', prompt:'在[0,1]上给x²作等分，右端点矩形和与真实面积相比会怎样？', options:['高估','低估','无法判断'], correct:'0', observation:'固定分割，移动取点位置；看每条矩形与曲线的相对位置。', explanation:'x²递增，右端点是每段最高值，所以右端点和高估，左端点和低估。中点和也夹在两者之间。'},
  mesh: {id:'5-1-Y5', title:'分段多了，每一段都变窄了吗', prompt:'只在左半边不断加分点，右半边仍是一整段。右半段的上下矩形差会怎样？', options:['被左边新增分点消除','始终保留'],correct:'1',observation:'先保持分界为0.5，再增大左侧段数；随后移动分界，观察最大宽度和界差。',explanation:'只有右侧段本身变窄，才会减小它承担的界差。增加别处的分点不会改变右侧高度差乘宽度的贡献。'},
  dirichlet: {id:'5-1-Y3',title:'同一分割，换一类取样点',prompt:'每段全选有理数与全选无理数，狄利克雷函数的两套和在细分后会怎样？',options:['逐渐靠近','保持差别'],correct:'1',observation:'切换取样类别并增大段数。这里按数学类别设置高度，不通过浮点数判别无理性。',explanation:'任意正长度区间内都能找到两类实数。全取有理数的和为1，全取无理数的和为0；细分不能消除差别。'}
};
const item=names[mode];
$('title').textContent=item.title;$('question-id').textContent=item.id;$('prompt').textContent=item.prompt;
item.options.forEach((s,i)=>{let o=document.createElement('option');o.value=String(i);o.textContent=s;$('guess').appendChild(o)});
$('observation').textContent=item.observation;$('explanation').textContent=item.explanation;
$('strips-controls').hidden=mode!=='strips';$('mesh-controls').hidden=mode!=='mesh';$('dirichlet-controls').hidden=mode!=='dirichlet';
const line=(x1,y1,x2,y2,col='#263c4b')=>`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${col}"/>`;
const label=(x,y,s)=>`<text x="${x}" y="${y}" font-size="15" fill="#263c4b">${s}</text>`;
const px=x=>45+480*x,py=y=>285-225*y;
function draw(){
 let n=Number($('n').value),p=[],result='',svg=line(45,25,45,285)+line(45,285,545,285)+label(30,307,'0')+label(525,307,'1');
 $('nv').textContent=String(n);
 if(mode==='strips'){
  const t=Number($('tag').value);$('tagv').textContent=t.toFixed(2);p=Array.from({length:n+1},(_,i)=>i/n);
  let s=0;
  for(let i=0;i<n;i++){let a=p[i],b=p[i+1],h=(a+t*(b-a))**2;s+=h*(b-a);svg+=`<rect x="${px(a)}" y="${py(h)}" width="${480*(b-a)}" height="${225*h}" fill="#9cc2d9" fill-opacity=".6" stroke="#3b779d"/>`;}
  const lo=(n-1)*(2*n-1)/(6*n*n),hi=(n+1)*(2*n+1)/(6*n*n);
  result=`段数 ${n}\n取点位置 ${t.toFixed(2)}（0为左端，1为右端）\n矩形和 ${s.toFixed(8)}\n下和 ${lo.toFixed(8)}\n上和 ${hi.toFixed(8)}\n界差 ${(hi-lo).toFixed(8)}`;
 }else if(mode==='mesh'){
  const c=Number($('cut').value);$('cutv').textContent=c.toFixed(2);p=Array.from({length:n+1},(_,i)=>c*i/n);p.push(1);
  let gap=0;
  for(let i=0;i<p.length-1;i++){let a=p[i],b=p[i+1],w=b-a;gap+=(b*b-a*a)*w;svg+=`<rect x="${px(a)}" y="${py(b*b)}" width="${480*w}" height="${225*b*b}" fill="#edc391"/><rect x="${px(a)}" y="${py(a*a)}" width="${480*w}" height="${225*a*a}" fill="#9cc2d9"/>`;}
  result=`总段数 ${n+1}\n最大宽度 ${Math.max(c/n,1-c).toFixed(8)}\n右段界差 ${((1-c*c)*(1-c)).toFixed(8)}\n总界差 ${gap.toFixed(8)}`;
 }else{
  const rational=$('kind').value==='rational',h=rational?1:0;
  for(let i=0;i<n;i++)svg+=line(px((i+.5)/n),py(h)-5,px((i+.5)/n),py(h)+5,rational?'#3b779d':'#d58a31');
  result=`段数 ${n}\n当前取点类别 ${rational?'有理数':'无理数'}\n每段高度 ${h}\n矩形和 ${h}\n两套和之差 1\n\n竖线仅是有限代表，类别由数学定义给出。`;
  svg+=label(50,38,'函数在两类点分别取1与0')+label(15,65,'1');
 }
 if(mode!=='dirichlet'){
  let path='';for(let i=0;i<=200;i++){let x=i/200;path+=(i?' L':'M')+px(x)+' '+py(x*x)}svg+=`<path d="${path}" fill="none" stroke="#263c4b" stroke-width="2.3"/>`;
 }
 $('plot').innerHTML=svg;$('values').textContent=result;
}
$('reveal').addEventListener('click',()=>{
 if(!$('guess').value){$('feedback').textContent='请先选择一个预测，再揭晓。';return;}
 $('feedback').textContent=$('guess').value===item.correct?'预测与结果一致。改一改参数，看看这个关系是否保持。':'先记住刚才的理由，再对照图形和解析，看看哪一步需要调整。';
 $('experiment').hidden=false;draw();
});
function reset(){
 $('guess').value='';$('feedback').textContent='';$('experiment').hidden=true;$('n').value='8';$('nv').textContent='8';$('tag').value='1';$('tagv').textContent='1.00';$('cut').value='.5';$('cutv').textContent='0.50';$('kind').value='rational';document.querySelectorAll('details').forEach(d=>d.open=false);
}
$('reset').addEventListener('click',reset);
for(const id of ['n','tag','cut','kind'])$(id).addEventListener('input',()=>{if(!$('experiment').hidden)draw()});
reset();
