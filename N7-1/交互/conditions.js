const el=id=>document.getElementById(id);
function parameter(L){
 let lo=0,hi=4;
 for(let i=0;i<60;i++){const t=(lo+hi)/2;if(Math.sinh(t)/t<L/4)lo=t;else hi=t;}
 return 2/((lo+hi)/2);
}
function draw(){
 const L=Number(el('length').value),a=parameter(L),b=parameter(L+.2);
 const f=q=>2*q*Math.sinh(1/q)**2,fa=f(a),fb=f(b);
 const c=document.querySelector('canvas'),g=c.getContext('2d');
 const X=x=>400+150*x,Y=y=>55-y*(270/Math.max(2,fb));
 g.clearRect(0,0,800,380);g.font='18px sans-serif';g.fillStyle='#203b48';
 g.fillText('支点高度 0 m',50,30);g.fillText('x / m',710,350);
 g.strokeStyle='#bccbd0';g.lineWidth=1;g.beginPath();g.moveTo(X(-2),Y(0));g.lineTo(X(2),Y(0));g.stroke();
 for(const [q,color] of [[a,'#146b82'],[b,'#bd6b24']]){
  g.beginPath();g.strokeStyle=color;g.lineWidth=3;
  for(let i=0;i<=300;i++){const x=-2+4*i/300,y=2*q*Math.sinh(x/(2*q))**2-f(q);i?g.lineTo(X(x),Y(y)):g.moveTo(X(x),Y(y));}g.stroke();
 }
 g.fillStyle='#203b48';for(const x of [-2,2]){g.beginPath();g.arc(X(x),Y(0),5,0,2*Math.PI);g.fill();}
 el('readout').textContent=`原链长 ${L.toFixed(2)} m，a=${a.toFixed(6)} m，垂度 ${fa.toFixed(6)} m；增加后链长 ${(L+.2).toFixed(2)} m，a=${b.toFixed(6)} m，垂度 ${fb.toFixed(6)} m。垂度增加 ${(fb-fa).toFixed(6)} m。`;
}
el('reveal').onclick=()=>{if(!el('prediction').value){alert('请先选择预测。');return}el('experiment').hidden=false;draw()};
el('length').oninput=draw;
el('reset').onclick=()=>{el('length').value='4.7';el('prediction').value='';el('experiment').hidden=true;el('readout').textContent=''};
