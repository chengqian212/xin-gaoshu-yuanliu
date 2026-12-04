function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a||1n}
function rat(n,d=1n){n=BigInt(n);d=BigInt(d);if(d===0n)throw Error('分母不能为0');if(d<0n){n=-n;d=-d}const g=gcd(n,d);return {n:n/g,d:d/g}}
const add=(a,b)=>rat(a.n*b.d+b.n*a.d,a.d*b.d);
const sub=(a,b)=>rat(a.n*b.d-b.n*a.d,a.d*b.d);
const mul=(a,b)=>rat(a.n*b.n,a.d*b.d);
const div=(a,b)=>rat(a.n*b.d,a.d*b.n);
const val=a=>Number(a.n)/Number(a.d);
const str=a=>a.d===1n?String(a.n):`${a.n}/${a.d}`;
const cmp=(a,b)=>Math.sign(Number(a.n*b.d-b.n*a.d));
const residual=a=>sub(mul(a,a),rat(2));
function transform(t){return div(mul(t,add(mul(t,t),rat(6))),add(mul(rat(3),mul(t,t)),rat(2)))}
function bracket(depth){let a=rat(1),b=rat(2);for(let i=0;i<depth;i++){let m=div(add(a,b),rat(2));if(cmp(residual(m),rat(0))<0)a=m;else b=m}return {a,b,m:div(add(a,b),rat(2))}}
function cubicRoots(C){
 const f=x=>x*x*x-x-C,critical=1/Math.sqrt(3),points=[-2,-critical,critical,2],roots=[];
 const push=x=>{if(!roots.some(y=>Math.abs(x-y)<1e-8))roots.push(x)};
 for(const x of points){if(Math.abs(f(x))<1e-12)push(x)}
 for(let i=0;i<3;i++){let a=points[i],b=points[i+1];if(f(a)*f(b)>=0)continue;for(let k=0;k<60;k++){const m=(a+b)/2;if(f(a)*f(m)<=0)b=m;else a=m}push((a+b)/2)}
 return roots.sort((a,b)=>a-b);
}

const $=s=>document.querySelector(s),kind=document.body.dataset.kind,canvas=$('#view'),ctx=canvas.getContext('2d');
const colors={teal:'#167c80',gold:'#c27d1d',ink:'#233c50',gray:'#617780'};
const output=rows=>{$('#output').replaceChildren(...rows.map(text=>{const p=document.createElement('p');p.textContent=text;return p}))};
function clear(){ctx.clearRect(0,0,1200,420);ctx.fillStyle='white';ctx.fillRect(0,0,1200,420);ctx.font=`${Math.max(22,Math.min(42,22*600/canvas.clientWidth))}px "Microsoft YaHei",sans-serif`;ctx.fillStyle=colors.ink;ctx.textBaseline='middle'}
function text(t,x,y,color=colors.ink,align='left'){ctx.fillStyle=color;ctx.textAlign=align;ctx.fillText(t,x,y)}
function line(x1,y1,x2,y2,color=colors.gray,width=2){ctx.beginPath();ctx.strokeStyle=color;ctx.lineWidth=width;ctx.moveTo(x1,y1);ctx.lineTo(x2,y2);ctx.stroke()}
function dot(x,y,color,r=8){ctx.beginPath();ctx.fillStyle=color;ctx.arc(x,y,r,0,2*Math.PI);ctx.fill()}
function ruler(lo,hi,y){const X=x=>70+(x-lo)/(hi-lo)*1060;line(70,y,1130,y);text(lo.toPrecision(7),70,y+38,colors.gray);text(hi.toPrecision(7),1130,y+38,colors.gray,'right');return X}
let depth=0,currentT=rat(3,2),currentC=0;
function drawBisection(){
 clear();const {a,b,m}=bracket(depth),root=Math.sqrt(2);text('总览 [1,2]',70,36);let X=ruler(1,2,100);line(X(val(a)),100,X(val(b)),100,colors.teal,10);dot(X(root),100,colors.gold);text('金点只示意 √2 的绘图近似',1130,36,colors.gray,'right');
 text('当前区间放大；刻度随区间改变',70,195);X=ruler(val(a),val(b),270);line(70,270,1130,270,colors.teal,7);dot(X(val(m)),270,colors.gold);text('中点 m',X(val(m)),318,colors.gold,'center');dot(70,270,colors.teal);dot(1130,270,colors.teal);
 $('#depth').value=depth;$('#depthValue').textContent=depth;$('#left').disabled=depth>=12;$('#right').disabled=depth>=12;
 output([`n=${depth}；区间 [${str(a)}, ${str(b)}]`,`中点 m=${str(m)}；m²−2=${str(residual(m))}`,`区间长度=${str(sub(b,a))}；中点误差保证=${str(div(sub(b,a),rat(2)))}`]);
}
function selectHalf(choice){const wanted=cmp(residual(bracket(depth).m),rat(0))>0?'L':'R';if(choice!==wanted){$('#feedback').textContent='这一半没有保住端点异号。请检查中点函数值的符号，当前层未推进。';return}depth++;$('#feedback').textContent='保住异号，进入下一层。';drawBisection()}
function drawCut(){
 clear();const t=currentT,u=transform(t),root=Math.sqrt(2);text('总览',70,35);let lo=Math.min(0,val(t)*.8),hi=Math.max(2,val(t)*1.1),X=ruler(lo,hi,100);dot(X(val(t)),100,colors.teal);dot(X(val(u)),100,colors.gold);line(X(root),70,X(root),125,colors.gray);text('候选 t（青）与新数 u（金）',1130,35,colors.gray,'right');
 const gap=Math.max(Math.abs(val(u)-root),1e-12);lo=Math.min(val(u),root)-gap*.3;hi=Math.max(val(u),root)+gap*.3;X=ruler(lo,hi,280);dot(X(val(u)),280,colors.gold);line(X(root),240,X(root),305,colors.gray);text('新数 u 与分界（局部放大）',70,195);text('√2',X(root),328,colors.gray,'center');
 const side=cmp(residual(t),rat(0))<0?'L':'U',direction=cmp(u,t)>0?'更大':'更小';
 output([`t=${str(t)}；u=${str(u)}；新数${direction}`,`t²−2=${str(residual(t))}`,`u²−2=${str(residual(u))}`,`精确检查：候选在 ${side}，新数仍在 ${cmp(residual(u),rat(0))<0?'L':'U'}。局部图不能代替一般证明。`]);
}
function readT(){const ns=$('#num').value,ds=$('#den').value;if(!/^\d+$/.test(ns)||!/^\d+$/.test(ds)||+ns<1||+ds<1||+ns>10000||+ds>10000){$('#feedback').textContent='分子、分母须为 1 到 10000 的整数；当前结果未改变。';return}currentT=rat(BigInt(ns),BigInt(ds));$('#feedback').textContent='已按当前候选精确计算一次。';drawCut()}
function drawTarget(){
 clear();const shifted=$('#shift').checked,roots=cubicRoots(currentC),yMin=shifted?-14:-8,yMax=shifted?14:8,X=x=>70+(x+2)/4*1060,Y=y=>355-(y-yMin)/(yMax-yMin)*300;
 for(const y of shifted?[-12,-6,0,6,12]:[-6,-3,0,3,6]){line(70,Y(y),1130,Y(y),'#e6ece9',1);text(String(y),55,Y(y),colors.gray,'right')}
 line(X(0),55,X(0),355,'#cedbd5',1);line(70,Y(shifted?0:currentC),1130,Y(shifted?0:currentC),colors.gold,2);
 ctx.beginPath();ctx.strokeStyle=colors.teal;ctx.lineWidth=3;for(let i=0;i<=800;i++){const x=-2+4*i/800,y=x*x*x-x-(shifted?currentC:0);i?ctx.lineTo(X(x),Y(y)):ctx.moveTo(X(x),Y(y))}ctx.stroke();
 for(const x of roots)dot(X(x),Y(shifted?0:currentC),colors.gold,6);
 text(canvas.clientWidth<600?(shifted?'g=f−C':'f=x³−x'):(shifted?'g(x)=f(x)−C，与零高度相交':'f(x)=x³−x，与目标高度 C 相交'),70,25);text(`C=${currentC.toFixed(4)}`,1130,25,colors.gold,'right');text('−2',70,387);text('2',1130,387,colors.ink,'right');text('同一个输入 x',600,387,colors.gray,'center');
 const guarantee=-6<currentC&&currentC<6;
 output([`f(−2)−C=${(-6-currentC).toFixed(6)}；f(2)−C=${(6-currentC).toFixed(6)}`,`严格介值条件：${guarantee?'满足，保证至少一个内部解':'不满足，不能据本次严格条件保证内部解'}`,`本例区间内交点近似个数=${roots.length}；输入≈${roots.length?roots.map(x=>x.toFixed(8)).join('，'):'无'}`]);
}
function setC(value){if(!Number.isFinite(value)||value< -7||value>7){$('#feedback').textContent='C 须为 −7 到 7 的数；当前图形未改变。';return}currentC=value;$('#height').value=value;$('#heightNumber').value=value;$('#feedback').textContent='';drawTarget()}
if(kind==='bisect'){$('#depth').addEventListener('input',e=>{depth=+e.target.value;$('#feedback').textContent='';drawBisection()});$('#left').onclick=()=>selectHalf('L');$('#right').onclick=()=>selectHalf('R');$('#reset').onclick=()=>{depth=0;$('#feedback').textContent='';drawBisection()};drawBisection()}
if(kind==='cut'){$('#calculate').onclick=readT;$('#presetLeft').onclick=()=>{$('#num').value=1;$('#den').value=1;readT()};$('#presetRight').onclick=()=>{$('#num').value=3;$('#den').value=2;readT()};$('#reset').onclick=()=>{$('#num').value=3;$('#den').value=2;$('#feedback').textContent='';currentT=rat(3,2);drawCut()};drawCut()}
if(kind==='target'){$('#height').oninput=e=>setC(+e.target.value);$('#heightNumber').oninput=e=>setC(e.target.value===''?NaN:+e.target.value);document.querySelectorAll('[data-c]').forEach(b=>b.onclick=()=>setC(+b.dataset.c));$('#shift').onchange=drawTarget;$('#reset').onclick=()=>{$('#shift').checked=false;setC(0)};drawTarget()}
window.addEventListener('resize',()=>{if(kind==='bisect')drawBisection();if(kind==='cut')drawCut();if(kind==='target')drawTarget()});
