
const $=id=>document.getElementById(id);
function value(id){return Number($(id).value)}
function finiteGuess(){return $('guess').value.trim()!==''&&Number.isFinite(value('guess'))}
function fmt(x){return Math.abs(x)<1e-10?'0':Math.abs(x)>1e5?x.toExponential(6):x.toFixed(6)}
function reset(){ document.body.classList.remove('revealed'); $('guess').value='';$('controls').disabled=true;$('result').hidden=true;$('feedback').textContent=''; }

function draw(){
 let a=value('scale'),key=$('point').value,tv=2**(-1/3),th=2**(1/3);
 let t={one:1,half:.5,left:tv-1e-6,vertical:tv,right:tv+1e-6,horizontal:th,'zero-t':0,'zero-u':0}[key];
 let x=3*a*t/(1+t**3),y=3*a*t*t/(1+t**3),dx=3*a*(1-2*t**3)/(1+t**3)**2,dy=3*a*t*(2-t**3)/(1+t**3)**2;
 if(key==='vertical')dx=0;if(key==='horizontal')dy=0;
 if(key==='zero-u'){[x,y]=[y,x];[dx,dy]=[dy,dx]}
 let X=z=>60+175*z/a,Y=z=>310-175*z/a,curve='';
 for(let i=0;i<=400;i++){let ph=i/400*Math.PI/2,c=Math.cos(ph),s=Math.sin(ph),den=c*c*c+s*s*s;curve+=(i?'L':'M')+X(3*a*c*c*s/den)+','+Y(3*a*c*s*s/den)}
 let norm=Math.hypot(dx,dy),vx=dx/norm,vy=dy/norm;
 $('plot').innerHTML='<defs><clipPath id="clip"><rect x="40" y="15" width="370" height="310"/></clipPath></defs>'+
 '<path d="M60 20V310H410" stroke="#789" fill="none"/>'+
 '<path d="'+curve+'" fill="none" stroke="#177e88" stroke-width="3"/>'+
 '<line clip-path="url(#clip)" x1="'+X(x-a*vx)+'" y1="'+Y(y-a*vy)+'" x2="'+X(x+a*vx)+'" y2="'+Y(y+a*vy)+'" stroke="#bd6420" stroke-width="2"/>'+
 '<circle cx="'+X(x)+'" cy="'+Y(y)+'" r="5" fill="#183447"/><text x="410" y="340">x</text><text x="30" y="25">y</text>';
 let slope=dx===0?'无有限 dy/dx（竖直切线）':fmt(dy/dx);
 let implicit=key.startsWith('zero')?'0/0，参数式延拓选分支；坐标比值在原点无定义':key==='vertical'?'分母为零，改用 dx/dy=0':fmt((a*y-x*x)/(y*y-a*x));
 $('numbers').textContent='参数 '+fmt(t)+'\n当前点 ('+fmt(x)+', '+fmt(y)+')\nx′='+fmt(dx)+'，y′='+fmt(dy)+'\n参数切线斜率 '+slope+'\n隐式分式 '+implicit+'\n坐标轴采用相同尺度。';
}
$('reveal').onclick=()=>{
 if(!finiteGuess()){$('feedback').textContent='请先填写有限实数作为预测。';return}
 $('feedback').textContent=Math.abs(value('guess')+1)<=1e-8?'预测吻合，默认斜率为 -1。':'已记录预测。默认斜率为 -1，请比较射线与切线。';
 document.body.classList.add('revealed');$('controls').disabled=false;$('result').hidden=false;draw();
};
for(let id of ['scale','point'])$(id).onchange=draw;
$('reset').onclick=()=>{$('scale').value='1';$('point').value='one';reset()};
