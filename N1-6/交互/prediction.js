// 所有原有计算与绘图保持不变；本层只控制“先预测、再揭晓”。
const prediction=document.querySelector('#prediction');
const workspace=document.querySelector('#workspace');
const guess=document.querySelector('#guess');
const submit=document.querySelector('#reveal');
const predictionMessage=document.querySelector('#predictionMessage');
const given=document.querySelector('#predictionGiven');
let lastQuestion='';
function keyForPrediction(){
    if(kind==='bisect')return 'n='+depth;
    if(kind==='cut')return str(currentT);
    return 'C='+currentC;
}
function lockPrediction(force=false){
    const key=keyForPrediction();
    if(!force&&key===lastQuestion)return;
    lastQuestion=key;workspace.hidden=true;guess.value='';
    prediction.dataset.state='waiting';guess.disabled=false;submit.disabled=false;
    predictionMessage.textContent='先选定一个预测，再点“提交预测并揭晓”。预测不一致也可以继续观察。';
    if(kind==='bisect'){
        const {a,b}=bracket(depth);
        given.textContent=`当前范围 [${str(a)}, ${str(b)}]，寻找 x²−2=0 的输入。下一次应保留中点左侧还是右侧，才能继续把所求位置夹住？`;
    }else if(kind==='cut'){
        given.textContent=`当前正分数候选 t=${str(currentT)}。按正文的同一候选规则生成新数 u，你预测它会怎样变化？先猜，暂不显示新数或局部图。`;
    }else{
        given.textContent=`输入限于 [−2,2]，输出规则为 x³−x，目标高度 C=${currentC}。你预测区间内有多少个输入能达到这个高度？先选一类，暂不显示曲线或求根结果。`;
    }
}
function revealPrediction(){
    if(!guess.value){predictionMessage.textContent='还没有选择预测，请先选一项。';return}
    let actual,description;
    if(kind==='bisect'){
        actual=cmp(residual(bracket(depth).m),rat(0))>0?'L':'R';
        description=actual==='L'?'应保留左半':'应保留右半';
    }else if(kind==='cut'){
        const u=transform(currentT),same=cmp(residual(u),rat(0))===cmp(residual(currentT),rat(0));
        actual=same?(cmp(u,currentT)>0?'bigger':'smaller'):'cross';
        description=actual==='bigger'?'新数更大且仍在原类':actual==='smaller'?'新数更小且仍在原类':'新数进入另一类';
    }else{
        const n=cubicRoots(currentC).length;actual=n===0?'none':n===1?'one':'many';
        description=`本例区间内近似交点数为 ${n}`;
    }
    const label=guess.options[guess.selectedIndex].text;
    predictionMessage.textContent=`你的预测是“${label}”。${guess.value===actual?'与结果一致':'与结果不一致'}，${description}。请比较下方证据，再解释差异。`;
    prediction.dataset.state='revealed';workspace.hidden=false;guess.disabled=true;submit.disabled=true;
    if(kind==='bisect')drawBisection();else if(kind==='cut')drawCut();else drawTarget();
}
const originalBisection=drawBisection,originalCut=drawCut,originalTarget=drawTarget;
drawBisection=function(){originalBisection();lockPrediction()};
drawCut=function(){originalCut();lockPrediction()};
drawTarget=function(){originalTarget();lockPrediction()};
submit.addEventListener('click',revealPrediction);
document.querySelector('#reset').addEventListener('click',()=>lockPrediction(true));
lockPrediction(true);
