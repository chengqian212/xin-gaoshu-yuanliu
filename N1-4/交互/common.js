const $=id=>document.getElementById(id);
const fmt=(x,d=8)=>Number(x).toFixed(d);
const sinc=x=>x===0?1:Math.sin(x)/x;
const compound=(n,r=1)=>Math.exp(n*Math.log1p(r/n));
function decimalFraction(value){
  const text=String(value).trim().toLowerCase();
  if(!/^[+-]?(\d+(\.\d*)?|\.\d+)(e[+-]?\d+)?$/.test(text))throw Error('请输入有限的小数。');
  let [base,exponent='0']=text.split('e');
  const negative=base.startsWith('-');base=base.replace(/^[+-]/,'');
  const parts=base.split('.'),digits=(parts[0]||'0')+(parts[1]||'');
  const power=(parts[1]||'').length-Number(exponent);
  if(Math.abs(power)>100)throw Error('小数的指数超出本面板范围。');
  let numerator=BigInt(digits)*(negative?-1n:1n),denominator=1n;
  if(power>=0)denominator=10n**BigInt(power);else numerator*=10n**BigInt(-power);
  return [numerator,denominator];
}
function certified(delta,eps){
  const [dn,dd]=decimalFraction(delta),[en,ed]=decimalFraction(eps);
  return dn>0n&&dn<=dd&&dn*dn*ed<=2n*en*dd*dd;
}
window.addEventListener('error',event=>{document.body.dataset.scriptError=event.message;});
