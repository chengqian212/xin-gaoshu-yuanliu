function makePlot(canvas,b){
 const ctx=canvas.getContext("2d"),W=canvas.width,H=canvas.height,p={l:70,r:30,t:35,b:60};
 const X=x=>p.l+(x-b.x0)/(b.x1-b.x0)*(W-p.l-p.r);
 const Y=y=>H-p.b-(y-b.y0)/(b.y1-b.y0)*(H-p.t-p.b);
 ctx.clearRect(0,0,W,H);ctx.font="20px Microsoft YaHei, sans-serif";
 ctx.lineWidth=1;ctx.strokeStyle="#e1e8ef";ctx.fillStyle="#536878";
 for(let i=0;i<=4;i++){
  let x=b.x0+(b.x1-b.x0)*i/4,y=b.y0+(b.y1-b.y0)*i/4;
  ctx.beginPath();ctx.moveTo(X(x),p.t);ctx.lineTo(X(x),H-p.b);ctx.stroke();
  ctx.beginPath();ctx.moveTo(p.l,Y(y));ctx.lineTo(W-p.r,Y(y));ctx.stroke();
  ctx.fillText(Number(x.toFixed(2)).toString(),X(x)-17,H-p.b+29);
  ctx.fillText(Number(y.toFixed(2)).toString(),8,Y(y)+7);
 }
 ctx.fillText("x",W-22,H-p.b+29);ctx.fillText("y",p.l-27,25);
 function curve(f,color,from=b.x0,to=b.x1,width=4){
  ctx.save();ctx.beginPath();ctx.rect(p.l,p.t,W-p.l-p.r,H-p.t-p.b);ctx.clip();
  ctx.strokeStyle=color;ctx.lineWidth=width;ctx.beginPath();
  for(let i=0;i<=350;i++){let x=from+(to-from)*i/350,y=f(x);if(i===0)ctx.moveTo(X(x),Y(y));else ctx.lineTo(X(x),Y(y));}
  ctx.stroke();ctx.restore();
 }
 function point(x,y,color,open=false,label=""){
  ctx.fillStyle=open?"white":color;ctx.strokeStyle=color;ctx.lineWidth=3;
  ctx.beginPath();ctx.arc(X(x),Y(y),7,0,Math.PI*2);ctx.fill();ctx.stroke();
  if(label){ctx.fillStyle=color;ctx.fillText(label,X(x)+12,Y(y)-12);}
 }
 return {curve,point,label:(s,x,y,c="#183347")=>{ctx.fillStyle=c;ctx.fillText(s,X(x),Y(y));}};
}
