'use strict';
const model=document.body.dataset.model;
const $=id=>document.getElementById(id);
const fmt=v=>Math.abs(v)<1e-12?'0':Number(v.toPrecision(8)).toString();
const guess=$('guess'),reveal=$('reveal'),results=$('results'),feedback=$('feedback');
function validGuess(){return model==='product'?guess.value!=='':guess.value.trim()!==''&&Number.isFinite(Number(guess.value));}
function gate(){reveal.disabled=!validGuess();}
function numbers(rows){$('numbers').innerHTML=rows.map(([a,b])=>`<dt>${a}</dt><dd>${b}</dd>`).join('');}
function product(){
 const h=Number($('h').value),du=h,dv=2*h,s=140,L=40,B=230,u=2,v=1;
 $('hLabel').textContent=fmt(h);
 const rect=(x,y,w,z,color,extra='')=>`<rect x="${x}" y="${y}" width="${Math.max(0,w)}" height="${Math.max(0,z)}" fill="${color}" ${extra}/>`;
 $('diagram').innerHTML=rect(L,B-v*s,u*s,v*s,'#b3cde2')+
   rect(L+Math.min(u,u+du)*s,B-v*s,Math.abs(du)*s,v*s,'#8bc6a0')+
   rect(L,B-Math.max(v,v+dv)*s,u*s,Math.abs(dv)*s,'#eed490')+
   rect(L+Math.min(u,u+du)*s,B-Math.max(v,v+dv)*s,Math.abs(du)*s,Math.abs(dv)*s,'#e99d97')+
   rect(L,B-(v+dv)*s,(u+du)*s,(v+dv)*s,'none','stroke="#284e6b" stroke-width="2"')+
   `<text x="40" y="270" font-size="17">蓝色原矩形　绿色与黄色为带　红色角块</text>`;
 numbers([['Δu',fmt(du)],['Δv',fmt(dv)],['角块面积 ΔuΔv',fmt(du*dv)],
   ['角块 / h',h===0?'无定义':fmt(du*dv/h)],['完整 ΔA/h',h===0?'无定义':fmt(5+2*h)]]);
 $('interpretation').textContent=h===0?'h=0 时不作除法，拖到邻近非零值观察。':h<0?'两边缩短，带按负的变化计算；角块面积与角块/h的符号分别判断。':'角块面积为2h²，除以h后为2h。观察两种缩放速度的差别。';
}
function state(){
 const kind=$('kind').value,a=Number($('a').value),b=Number($('b').value),x=Number($('x0').value);
 const g=z=>kind==='affine'?a*z+b:kind==='square'?z*z:b;
 const gp=kind==='affine'?a:kind==='square'?2*x:0,u=g(x),outer=3*u*u;
 return{kind,a,b,x,g,gp,u,outer,target:outer*gp};
}
function labels(){
 for(const id of ['a','b','x0'])$(id+'Label').textContent=fmt(Number($(id).value));
 $('a').disabled=$('kind').value!=='affine';$('b').disabled=$('kind').value==='square';
}
function chain(){
 const q=state();numbers([['当前 x',fmt(q.x)],['中间量 u',fmt(q.u)],['du/dx',fmt(q.gp)],['dy/du',fmt(q.outer)],['dy/dx',fmt(q.target)]]);
 const points=Array.from({length:101},(_,i)=>{const x=q.x-.5+i/100;return[x,q.g(x)**3];});
 let low=Math.min(...points.map(p=>p[1])),high=Math.max(...points.map(p=>p[1]));
 if(high-low<1e-8){low-=1;high+=1;}else{const pad=(high-low)*.15;low-=pad;high+=pad;}
 const px=x=>50+(x-(q.x-.5))*420,py=y=>285-(y-low)/(high-low)*135;
 const curve=points.map(p=>`${px(p[0])},${py(p[1])}`).join(' ');
 const tangent=[q.x-.5,q.x+.5].map(x=>`${px(x)},${py(q.u**3+q.target*(x-q.x))}`).join(' ');
 $('diagram').innerHTML=`<defs><clipPath id="plot"><rect x="50" y="140" width="420" height="150"/></clipPath></defs><text x="35" y="35" font-size="19">x=${fmt(q.x)} → u=${fmt(q.u)} → y=${fmt(q.u**3)}</text><text x="35" y="77" font-size="17">du/dx=${fmt(q.gp)}　　dy/du=${fmt(q.outer)}</text><text x="35" y="110" font-size="17">两层相乘 dy/dx=${fmt(q.target)}</text><line x1="50" x2="470" y1="285" y2="285" stroke="#8ca0b0"/><g clip-path="url(#plot)"><polyline points="${curve}" fill="none" stroke="#357ba6" stroke-width="3"/><polyline points="${tangent}" fill="none" stroke="#b77731" stroke-width="2"/><circle cx="${px(q.x)}" cy="${py(q.u**3)}" r="4" fill="#223346"/></g><text x="50" y="310" font-size="13">x 从 ${fmt(q.x-.5)} 到 ${fmt(q.x+.5)}，纵轴范围 ${fmt(low)} 至 ${fmt(high)}</text>`;
}
guess.addEventListener('input',gate);guess.addEventListener('change',gate);
reveal.addEventListener('click',()=>{
 if(!validGuess())return;
 if(model==='product'){
  feedback.textContent=guess.value==='B'?'预测正确。现在比较面积与差商贡献。':'先保留原来的理由，再看两种缩放为何不同。';product();
 }else{
  const q=state(),ok=Math.abs(Number(guess.value)-q.target)<=1e-8*Math.max(1,Math.abs(q.target));
  feedback.textContent=ok?'预测正确。对照两层因子解释原因。':'预测与当前结果不同。检查中间量的取值和内层因子。';chain();
 }
 results.hidden=false;
});
function reset(){
 guess.value='';feedback.textContent='';results.hidden=true;
 if(model==='product')$('h').value='.2';
 else{$('kind').value='affine';$('a').value='2';$('b').value='1';$('x0').value='1';labels();}
 gate();
}
$('reset').addEventListener('click',reset);
if(model==='product')$('h').addEventListener('input',product);
else{
 for(const id of ['kind','a','b','x0'])$(id).addEventListener('input',()=>{labels();results.hidden=true;guess.value='';feedback.textContent='参数已改变，请重新预测。';gate();});
 labels();
}
gate();
