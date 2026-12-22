const fs=require("fs"),path=require("path"),assert=require("assert");
const {JSDOM,VirtualConsole}=require("jsdom");
const root=path.resolve(__dirname,".."),file=path.join(root,"交互/H7-2a_同端点轨道的下滑比赛.html");
let html=fs.readFileSync(file,"utf8");
html=html.replace('<script src="H7-2a_轨道数据.js"></script>',"<script>"+fs.readFileSync(path.join(root,"交互/H7-2a_轨道数据.js"),"utf8")+"</script>");
const failures=[],checks=[];let queue=new Map(),rid=0;
const vc=new VirtualConsole();vc.on("jsdomError",e=>failures.push(e.message));
const dom=new JSDOM(html,{runScripts:"dangerously",pretendToBeVisual:true,virtualConsole:vc,beforeParse(w){
 w.HTMLCanvasElement.prototype.getContext=()=>new Proxy({}, {get:(o,k)=>o[k]||(()=>{}),set:(o,k,v)=>(o[k]=v,true)});
 w.HTMLCanvasElement.prototype.getBoundingClientRect=()=>({width:650,height:360});
 w.requestAnimationFrame=fn=>{queue.set(++rid,fn);return rid;};
 w.cancelAnimationFrame=id=>queue.delete(id);
}});
const d=dom.window.document,$=id=>d.getElementById(id);
function ck(name,ok){assert(ok,name);checks.push(name);}
function change(id,val){$(id).value=val;$(id).dispatchEvent(new dom.window.Event("change"));}
function ticks(){for(let t=100;t<=10000;t+=100){const jobs=[...queue.values()];queue.clear();jobs.forEach(fn=>fn(t));}}
ck("预测前不显示控制与结果",$("controls").hidden&&$("results").hidden);
$("enter").click();ck("空预测有反馈",$("message").textContent.includes("请先选择"));
change("guess","1");$("enter").click();ck("任何有效预测都可进入",!$("controls").hidden&&!$("results").hidden);
ck("未播放不揭晓时间",$("times").textContent.includes("未到达"));
$("play").click();ticks();
ck("默认三轨时间与独立期望一致",["0.841秒","0.728秒","0.710秒"].every(x=>$("times").textContent.includes(x)));
ck("比赛后揭示旋轮线名称",$("cname").textContent.includes("旋轮线"));
$("back").click();ck("回起点清零",$("clock").textContent.includes("0.000")&&$("times").textContent.includes("未到达"));
$("play").click();let jobs=[...queue.values()];queue.clear();jobs.forEach(fn=>fn(100));jobs=[...queue.values()];queue.clear();jobs.forEach(fn=>fn(300));
$("pause").click();const clock=$("clock").textContent;ticks();ck("暂停后时间不动",$("clock").textContent===clock);
$("scrub").value="0.2";$("scrub").dispatchEvent(new dom.window.Event("input"));ck("拖动时间更新时钟",$("clock").textContent.includes("0.200"));
for(const [H,times] of [["0.5",["1.053秒","0.770秒","0.741秒"]],["2",["0.812秒","0.772秒","0.763秒"]]]){
 change("height",H);ck("改落差"+H+"重新预测",$("prediction").hidden===false&&$("results").hidden===true);
 change("guess","3");$("enter").click();$("play").click();ticks();
 ck("落差"+H+"三轨结果",times.every(x=>$("times").textContent.includes(x)));
}
$("reset").click();ck("重置清预测",$("guess").value===""&&!$("prediction").hidden);
ck("事件执行无异常",failures.length===0);
const report={version:"R7",result:"passed",scope:"jsdom事件模拟；canvas为替身，不代表真实浏览器显示或播放",count:checks.length,checks,failures};
fs.writeFileSync(path.join(root,"制作材料/证据/R7_HTML事件模拟.json"),JSON.stringify(report,null,2));
console.log(JSON.stringify({count:checks.length,result:"passed",frontend:"not_tested"}));
dom.window.close();
