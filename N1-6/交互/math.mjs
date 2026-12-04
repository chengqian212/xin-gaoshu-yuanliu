export function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a||1n}
export function rat(n,d=1n){n=BigInt(n);d=BigInt(d);if(d===0n)throw Error('分母不能为0');if(d<0n){n=-n;d=-d}const g=gcd(n,d);return {n:n/g,d:d/g}}
export const add=(a,b)=>rat(a.n*b.d+b.n*a.d,a.d*b.d);
export const sub=(a,b)=>rat(a.n*b.d-b.n*a.d,a.d*b.d);
export const mul=(a,b)=>rat(a.n*b.n,a.d*b.d);
export const div=(a,b)=>rat(a.n*b.d,a.d*b.n);
export const val=a=>Number(a.n)/Number(a.d);
export const str=a=>a.d===1n?String(a.n):`${a.n}/${a.d}`;
export const cmp=(a,b)=>Math.sign(Number(a.n*b.d-b.n*a.d));
export const residual=a=>sub(mul(a,a),rat(2));
export function transform(t){return div(mul(t,add(mul(t,t),rat(6))),add(mul(rat(3),mul(t,t)),rat(2)))}
export function bracket(depth){let a=rat(1),b=rat(2);for(let i=0;i<depth;i++){let m=div(add(a,b),rat(2));if(cmp(residual(m),rat(0))<0)a=m;else b=m}return {a,b,m:div(add(a,b),rat(2))}}
export function cubicRoots(C){
 const f=x=>x*x*x-x-C,critical=1/Math.sqrt(3),points=[-2,-critical,critical,2],roots=[];
 const push=x=>{if(!roots.some(y=>Math.abs(x-y)<1e-8))roots.push(x)};
 for(const x of points){if(Math.abs(f(x))<1e-12)push(x)}
 for(let i=0;i<3;i++){let a=points[i],b=points[i+1];if(f(a)*f(b)>=0)continue;for(let k=0;k<60;k++){const m=(a+b)/2;if(f(a)*f(m)<=0)b=m;else a=m}push((a+b)/2)}
 return roots.sort((a,b)=>a-b);
}
