const roots=[[1,0],[-.5,Math.sqrt(3)/2],[-.5,-Math.sqrt(3)/2]],colors=[[184,184,184],[40,103,138],[188,107,51],[39,135,124]];
let center=[0,0],half=1.8,budget=30,selected=[1.2,0],ready=false,frameData=null;
function orbit(a,b,limit=budget){
  const path=[[a,b]];
  for(let n=0;n<=limit;n++){
    for(let k=0;k<3;k++)if(Math.hypot(a-roots[k][0],b-roots[k][1])<1e-6)return{k,n,path};
    const r=a*a+b*b;if(n===limit||r<1e-28||!Number.isFinite(r)||r>1e20)break;
    const na=2*a/3+(a*a-b*b)/(3*r*r),nb=2*b/3-2*a*b/(3*r*r);a=na;b=nb;path.push([a,b]);
  }return{k:-1,n:path.length-1,path};
}
function paint(){
  const canvas=$('plane'),ctx=canvas.getContext('2d'),w=canvas.width,h=canvas.height,image=ctx.createImageData(w,h);
  let grey=0;for(let j=0;j<h;j++)for(let i=0;i<w;i++){
    const a=center[0]+(i/(w-1)*2-1)*half,b=center[1]+(1-j/(h-1)*2)*half;
    const q=orbit(a,b),color=colors[q.k+1],p=4*(j*w+i);if(q.k<0)grey++;
    image.data[p]=color[0];image.data[p+1]=color[1];image.data[p+2]=color[2];image.data[p+3]=255;
  }frameData=image;ctx.putImageData(image,0,0);$('notice').textContent='本图步数预算 '+budget+'；未判定采样点 '+grey+'；中心 ('+fmt(center[0])+', '+fmt(center[1])+')，横纵半宽 '+fmt(half)+'。点击图或输入坐标后观察。';
}
function markSelected(){
  if(!frameData)return;
  const canvas=$('plane'),ctx=canvas.getContext('2d');ctx.putImageData(frameData,0,0);
  const x=((selected[0]-center[0])/half+1)/2*canvas.width,y=(1-(selected[1]-center[1])/half)/2*canvas.height;
  ctx.strokeStyle='white';ctx.lineWidth=3;ctx.beginPath();ctx.arc(x,y,7,0,2*Math.PI);ctx.stroke();
  ctx.strokeStyle='black';ctx.lineWidth=1;ctx.beginPath();ctx.arc(x,y,9,0,2*Math.PI);ctx.stroke();
  ctx.fillStyle='rgba(255,255,255,.9)';ctx.fillRect(0,0,98,24);ctx.fillRect(canvas.width-98,canvas.height-24,98,24);
  ctx.fillStyle='#203746';ctx.font='14px sans-serif';ctx.fillText('虚部向上',7,17);ctx.fillText('实部向右',canvas.width-92,canvas.height-7);
}
function observe(){
  try{selected=[numberInput('real',-100,100),numberInput('imag',-100,100)];const q=orbit(...selected);
    $('out').textContent=(q.k<0?'预算内未判定':'预算内靠近根'+(q.k+1))+'；已算 '+q.n+' 步。';
    $('rows').innerHTML=q.path.slice(0,14).map((p,n)=>'<tr><td>'+n+'</td><td>'+fmt(p[0])+'</td><td>'+fmt(p[1])+'</td></tr>').join('');markSelected();
  }catch(e){$('out').textContent=e.message;}
}
$('begin').onclick=()=>{if(!prediction())return;budget=Number($('budget').value);ready=true;reveal();paint();observe();};
$('plane').onclick=e=>{if(!ready)return;const r=$('plane').getBoundingClientRect();$('real').value=center[0]+((e.clientX-r.left)/r.width*2-1)*half;$('imag').value=center[1]+(1-(e.clientY-r.top)/r.height*2)*half;observe();};
$('point').onclick=observe;$('zoom').onclick=()=>{if(half<=.005){$('notice').textContent='已到本次观察的放大上限。';return;}center=[...selected];half/=2;paint();observe();};
$('budget').onchange=()=>{ready=false;lock();};
$('reset').onclick=()=>{center=[0,0];half=1.8;budget=30;ready=false;selected=[1.2,0];$('budget').value='30';$('real').value='1.2';$('imag').value='0';lock();};
