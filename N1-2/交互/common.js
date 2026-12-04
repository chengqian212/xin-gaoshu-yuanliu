'use strict';
const $=id=>document.getElementById(id);
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a||1n};
function rat(a,b=1n){a=BigInt(a);b=BigInt(b);if(b===0n)throw Error('分母不能为零');if(b<0n){a=-a;b=-b}const g=gcd(a,b);return {a:a/g,b:b/g}}
function parseRat(raw){raw=String(raw).trim();if(/^[+-]?\d+\/[+-]?\d+$/.test(raw)){const [a,b]=raw.split('/');return rat(a,b)}if(!/^[+-]?(?:\d+(?:\.\d*)?|\.\d+)$/.test(raw))throw Error('请输入有限十进制数或整数分数');const sign=raw.startsWith('-')?-1n:1n;raw=raw.replace(/^[+-]/,'');const [a,b='']=raw.split('.');return rat(sign*BigInt((a||'0')+b),10n**BigInt(b.length))}
const add=(x,y)=>rat(x.a*y.b+y.a*x.b,x.b*y.b);
const sub=(x,y)=>rat(x.a*y.b-y.a*x.b,x.b*y.b);
const cmp=(x,y)=>{const d=x.a*y.b-y.a*x.b;return d<0n?-1:d>0n?1:0};
const real=x=>Number(x.a)/Number(x.b);
const exact=x=>x.b===1n?String(x.a):`${x.a}/${x.b}`;
function intInput(id,lo,hi){const s=$(id).value.trim(),n=Number(s);if(!/^\d+$/.test(s)||!Number.isSafeInteger(n)||n<lo||n>hi)throw Error(`整数须在 ${lo} 至 ${hi} 之间`);return n}
function positiveInput(id,lo,hi){const q=parseRat($(id).value);if(cmp(q,parseRat(lo))<0||cmp(q,parseRat(hi))>0)throw Error(`数值须在 ${lo} 至 ${hi} 之间`);return q}
function status(text,state='info'){$('result').textContent=text;$('result').dataset.state=state}
function canvasBase(){const c=$('plot'),ctx=c.getContext('2d');ctx.clearRect(0,0,c.width,c.height);ctx.font='24px "Microsoft YaHei",sans-serif';ctx.fillStyle='#20384d';return ctx}
function label(ctx,text,x,y,color='#20384d'){ctx.fillStyle=color;ctx.fillText(text,x,y)}
function segment(ctx,x,y,u,v,color='#778da0',width=2){ctx.beginPath();ctx.strokeStyle=color;ctx.lineWidth=width;ctx.moveTo(x,y);ctx.lineTo(u,v);ctx.stroke()}
function point(ctx,x,y,color='#087c80',r=4){ctx.beginPath();ctx.fillStyle=color;ctx.arc(x,y,r,0,2*Math.PI);ctx.fill()}
function cover(){const ctx=canvasBase();label(ctx,'先留下预测，再显示动态图',170,200);label(ctx,'改变参数后，可以重新比较',170,250,'#536b7c')}
