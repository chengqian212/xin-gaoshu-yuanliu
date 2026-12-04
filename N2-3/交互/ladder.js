
const $=id=>document.getElementById(id);
function value(id){return Number($(id).value)}
function finiteGuess(){return $('guess').value.trim()!==''&&Number.isFinite(value('guess'))}
function fmt(x){return Math.abs(x)<1e-10?'0':Math.abs(x)>1e5?x.toExponential(6):x.toFixed(6)}
function reset(){ document.body.classList.remove('revealed'); $('guess').value='';$('controls').disabled=true;$('result').hidden=true;$('feedback').textContent=''; }

let atEndpoint=false;
function draw(){
 let x=atEndpoint?5:value('position'),y=Math.sqrt(Math.max(0,25-x*x)),mode=$('model').value;
 let vx=mode==='base'?.6:.2*y,vy=mode==='base'?(y===0?null:-.6*x/y):-.2*x;
 let X=z=>55+58*z,Y=z=>315-58*z;
 $('plot').innerHTML='<path d="M55 20V315H400" stroke="#789" fill="none"/>'+
 '<path d="M'+X(0)+' '+Y(y)+'L'+X(x)+' '+Y(0)+'" stroke="#177e88" stroke-width="5"/>'+
 '<circle cx="'+X(x)+'" cy="'+Y(0)+'" r="5" fill="#bd6420"/>'+
 '<circle cx="'+X(0)+'" cy="'+Y(y)+'" r="5" fill="#183447"/>'+
 '<text x="390" y="340">x（米）</text><text x="8" y="20">y（米）</text>';
 let text='x='+fmt(x)+' 米，y='+fmt(y)+' 米\n底端速度 '+fmt(vx)+' 米每秒\n';
 text+=vy===null?'顶端速度无相容的有限值\n端点约束要求 5×底端速度=0；当前假设冲突。':'顶端速度 '+fmt(vy)+' 米每秒\n下降速率 '+fmt(Math.abs(vy))+' 米每秒';
 $('numbers').textContent=text+'\n约束 x²+y²='+fmt(x*x+y*y)+' 平方米\n坐标轴采用相同尺度。';
}
$('reveal').onclick=()=>{
 if(!finiteGuess()){$('feedback').textContent='请先填写有限实数作为速度预测。';return}
 $('feedback').textContent=Math.abs(value('guess')+.45)<=1e-8?'预测吻合，默认速度为 -0.45 米每秒。':'已记录预测。默认速度为 -0.45 米每秒，负号表示高度下降。';
 document.body.classList.add('revealed');$('controls').disabled=false;$('result').hidden=false;draw();
};
$('model').onchange=draw;
$('position').oninput=()=>{atEndpoint=false;draw()};
$('endpoint').onclick=e=>{e.preventDefault();atEndpoint=true;draw()};
$('reset').onclick=()=>{$('model').value='base';$('position').value='3';atEndpoint=false;reset()};
