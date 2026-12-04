'use strict';
let shown=false,timer=null,visible=Infinity;
function params(){return {N:intInput('N',1,4000),view:intInput('view',20,5000),e:positiveInput('epsilon','0.0001','0.5'),model:$('model').value}}
function distance(n,m){if(m==='甲')return .01+1/n;if(m==='丙')return n%2?1:0;return 3*(n%2?-1:1)/(n+2)}
function stop(){clearInterval(timer);timer=null;$('play').textContent='逐项播放'}
function draw(){
    if(!shown)return cover();
    const p=params(),ctx=canvasBase(),x=n=>65+780*n/p.view,y=e=>230-175*e;
    ctx.fillStyle='#dcefed';ctx.fillRect(65,y(real(p.e)),780,350*real(p.e));
    segment(ctx,65,230,845,230);segment(ctx,65,45,65,415);
    for(const v of [-1,0,1])label(ctx,String(v),15,y(v)+8);
    for(const n of [0,Math.round(p.view/2),p.view])label(ctx,String(n),x(n)-15,442);
    if(p.N<=p.view){ctx.setLineDash([8,6]);segment(ctx,x(p.N),45,x(p.N),415,'#bc641d');ctx.setLineDash([]);label(ctx,`N=${p.N}`,Math.min(x(p.N)+8,710),60,'#bc641d')}
    for(let n=1;n<=Math.min(p.view,visible);n++)point(ctx,x(n),y(distance(n,p.model)),'#087c80',p.view>800?2:4);
    label(ctx,`${p.model}列，误差 ${exact(p.e)}`,90,28);
    $('values').textContent=`当前看前 ${Math.min(p.view,visible)} 项；位置 N=${p.N}。图外的后项请用公式检查。`;
}
function safeDraw(){try{draw();return true}catch(e){stop();status(e.message,'error');return false}}
$('reveal').onclick=()=>{if($('prediction').value==='')return status('请先留下预测。','error');try{params();shown=true;visible=Infinity;draw();status('图形已经显示。先观察，再用公式检查整个尾部。')}catch(e){status(e.message,'error')}};
$('check').onclick=()=>{
    if(!shown)return status('请先选择预测并显示图形。');
    try{
        const p=params();let ok=false,why='';
        if(p.model==='乙'){
            const d=rat(3n,BigInt(p.N+3));ok=cmp(d,p.e)<0;
            why=`首个后项n=${p.N+1}的距离为 ${exact(d)}，须严格小于 ${exact(p.e)}。`;
        }else if(p.model==='甲'){
            const d=add(rat(1n,100n),rat(1n,BigInt(p.N+1)));ok=cmp(d,p.e)<0;
            why=`首个后项距离为 ${exact(d)}，后续递减但始终大于0.01。`;
        }else{
            const witness=p.N%2===0?p.N+1:p.N+2;
            why=`后面仍有n=${witness}，到2的距离为1，不满足当前误差。`;
        }
        status((ok?'当前N能保证全部后项。':'当前N不能保证全部后项。')+why,ok?'pass':'fail');
    }catch(e){status(e.message,'error')}
};
for(const id of ['model','epsilon','N','view'])$(id).oninput=()=>{stop();visible=Infinity;if(safeDraw())status('条件已改变，请重新检查尾部。')};
$('play').onclick=()=>{if(!shown)return status('请先显示图形。');if(timer)return stop();try{const p=params();visible=0;$('play').textContent='暂停';timer=setInterval(()=>{visible=Math.min(p.view,visible+Math.max(1,Math.ceil(p.view/100)));safeDraw();if(visible>=p.view)stop()},60)}catch(e){status(e.message,'error')}};
$('reset').onclick=()=>{stop();shown=false;visible=Infinity;$('prediction').value='';$('model').value='乙';$('epsilon').value='0.1';$('N').value='27';$('view').value='80';$('values').textContent='结果尚未显示。';status('先预测乙能否满足全部后项的要求。');draw()};
$('reset').click();
