'use strict';
const $=id=>document.getElementById(id),mode=document.body.dataset.mode;
const canvas=document.querySelector('canvas'),ctx=canvas.getContext('2d');
const defaults=Object.fromEntries([...document.querySelectorAll('input,select')].map(el=>[el.id,el.value]));
let bounds;
function graph(xmin,xmax,ymin,ymax){
 bounds={xmin,xmax,ymin,ymax};ctx.clearRect(0,0,920,380);ctx.font='16px Microsoft YaHei';
 ctx.fillStyle='#263950';ctx.fillText('输入 x（增量实验为 h）',650,365);ctx.fillText('输出',8,20);
 line([[xmin,0],[xmax,0]],'#aab4c0');line([[0,ymin],[0,ymax]],'#aab4c0');
 for(let i=0;i<=4;i++){let x=xmin+(xmax-xmin)*i/4;ctx.fillText(x.toPrecision(3),px(x)-16,350);}
}
function px(x){return 65+(x-bounds.xmin)/(bounds.xmax-bounds.xmin)*820;}
function py(y){return 325-(y-bounds.ymin)/(bounds.ymax-bounds.ymin)*290;}
function line(points,color='#2876b8',width=2){ctx.save();ctx.beginPath();ctx.rect(65,35,820,290);ctx.clip();ctx.beginPath();points.forEach(([x,y],i)=>i?ctx.lineTo(px(x),py(y)):ctx.moveTo(px(x),py(y)));ctx.strokeStyle=color;ctx.lineWidth=width;ctx.stroke();ctx.restore();}
function dot(x,y,color='#c34040',hollow=false){if(y<bounds.ymin||y>bounds.ymax)return;ctx.beginPath();ctx.arc(px(x),py(y),5,0,Math.PI*2);ctx.fillStyle=hollow?'white':color;ctx.fill();ctx.strokeStyle=color;ctx.stroke();}
function curve(fn,a,b){const points=[];for(let i=0;i<=2200;i++){let x=a+(b-a)*i/2200;points.push([x,fn(x)]);}line(points);}
// Decimal parameters are converted to exact integer fractions before verdicts.
function rational(s){if(!/^(?:\d+\.?\d*|\.\d+)$/.test(s))throw Error('请填普通正小数');const [a,b='']=s.split('.');return [BigInt((a||'0')+b),10n**BigInt(b.length)];}
function exactSafe(e,d){const [a,b]=rational(e),[c,f]=rational(d);return (2n*c*f+c*c)*b<=a*f*f;}
function validError(){let e=Number($('epsilon').value),d=Number($('delta').value);if(!(e>0&&e<=10&&d>0&&d<=2))throw Error('请保持 0<ε≤10 且 0<δ≤2');return [e,d];}
function gcd(a,b){while(b){[a,b]=[b,a%b];}return a;}
function render(){try{
 if(mode==='error'){const [e,d]=validError();graph(-d,d,0,Math.max(e,2*d+d*d)*1.15);curve(h=>Math.abs(2*h+h*h),-d,d);line([[-d,e],[d,e]],'#c34040');ctx.fillStyle='#c34040';ctx.fillText('允许误差 ε='+e,70,28);}
 if(mode==='repair'){const c=Number($('point').value),z=Number($('zoom').value),k=$('kind').value;$('pointValue').value=c;graph(-z,z,-3,3);const fn=x=>k==='removable'?(x<0?x+1:x*x+1):k==='jump'?(x<0?-1:1):k==='infinite'?1/x:Math.sin(1/x);curve(fn,-z,-z/5000);curve(fn,z/5000,z);dot(0,c);if(k==='removable')dot(0,1,'#2876b8',true);if(k==='jump'){dot(0,-1,'#2876b8',true);dot(0,1,'#2876b8',true);}dot(0,c);}
 if(mode==='thomae'){const qmax=Number($('denom').value),e=Number($('epsilon').value),a=$('target').value==='irrational'?Math.SQRT1_2:.5,z=Number($('zoom').value);$('denomValue').value=qmax;graph(Math.max(0,a-z),Math.min(1,a+z),0,.55);for(let q=2;q<=qmax;q++)for(let p=1;p<q;p++)if(gcd(p,q)===1){let x=p/q;if(x<bounds.xmin||x>bounds.xmax)continue;let color=1/q>=e?'#c34040':'#98aec5';line([[x,0],[x,1/q]],color,1);dot(x,1/q,color);}line([[bounds.xmin,e],[bounds.xmax,e]],'#c34040');line([[a,0],[a,.55]],'#338b59');ctx.fillStyle='#263950';ctx.fillText('红色为高度不低于 ε 的已显示点',70,28);}
 }catch(err){$('feedback').textContent=err.message;}}
function reveal(){if(!$('guess').value){$('feedback').textContent='请先选择一个预测，再揭晓。';return;}try{
 let yes,why;
 if(mode==='error'){let [e,d]=validError();yes=exactSafe($('epsilon').value,$('delta').value);why=yes?'精确比较得到 2δ+δ²≤ε。因为 |h|<δ，实际误差严格小于这个上界，整个开区间都有保证。':'2δ+δ²>ε。正侧误差随 h 增大而增大，在足够接近 δ 的区间内会超过 ε，因此这个范围不够。';}
 if(mode==='repair'){yes=$('kind').value==='removable';why=yes?'两侧都趋于 1，恰在 c=1 时可修补。当前 c='+$('point').value+'。移动一个点不会改变左右曲线。':$('kind').value==='jump'?'左右极限为 −1 和 1，没有同一个点值能接上两边。':$('kind').value==='infinite'?'1/x 在零附近无界，补一个有限值不能改变附近行为。':'两列输入分别给出恒定输出 1 与 −1，趋于零的输入没有共同输出极限。有限图形只作辅助。';}
 if(mode==='thomae'){yes=$('target').value==='irrational';const e=Number($('epsilon').value),needed=Math.floor(1/e),qmax=Number($('denom').value);why=yes?'√2/2 与每个有理候选点都不同。全部高候选点只有有限个，可取正的最小距离。':'1/2 本身就是高候选点，无法避开；更直接地，附近无理点值为零，与 T(1/2)=1/2 相差固定量。';why+=' 当前 Q='+qmax+'，覆盖全部高度不低于 ε 的点需 Q≥'+needed+'。'+(qmax<needed?'这幅图还漏了部分高点。':'图中已覆盖全部高点，但精确距离请看正文计算。');}
 render();canvas.hidden=false;
 $('feedback').textContent=($('guess').value===(yes?'yes':'no')?'预测符合结论。':'请对照自己的预测重新想一想。')+why;
 }catch(err){$('feedback').textContent=err.message;}}
function conceal(){canvas.hidden=true;if($('pointValue'))$('pointValue').value=$('point').value;if($('denomValue'))$('denomValue').value=$('denom').value;}
document.querySelectorAll('input,select').forEach(el=>{if(el.id!=='guess')el.addEventListener('input',()=>{$('feedback').textContent='参数已改变，图形已收起。请重新预测并揭晓。';$('guess').value='';conceal();});});
$('reveal').addEventListener('click',reveal);
$('reset').addEventListener('click',()=>{for(const [id,value]of Object.entries(defaults))$(id).value=value;$('feedback').textContent='已重置，图形已收起。请先作预测。';conceal();});conceal();
