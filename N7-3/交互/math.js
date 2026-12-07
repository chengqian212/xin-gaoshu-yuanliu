/* 与正文一致的实函数解。无网络或第三方依赖。 */
(function(root){
  function free(t,b,x0=1,v0=0){
    const d=b*b-4;
    if(Math.abs(d)<1e-12)return Math.exp(-b*t)*(x0+(v0+b*x0)*t);
    if(d<0){const w=Math.sqrt(-d);return Math.exp(-b*t)*(x0*Math.cos(w*t)+(v0+b*x0)*Math.sin(w*t)/w)}
    const s=Math.sqrt(d),r1=-b+s,r2=-b-s,C1=(v0-r2*x0)/(r1-r2);
    return C1*Math.exp(r1*t)+(x0-C1)*Math.exp(r2*t);
  }
  function forced(t,w){const u=(2-w)*t/2;return t/(2+w)*Math.sin((2+w)*t/2)*(Math.abs(u)<1e-10?1:Math.sin(u)/u)}
  function amplitude(w,b){return 1/Math.hypot(4-w*w,2*b*w)}
  function worst(b){const w=Math.sqrt(Math.max(0,4-2*b*b));return {w,R:amplitude(w,b)}}
  root.N73Math={free,forced,amplitude,worst};
})(typeof window==='undefined'?globalThis:window);
