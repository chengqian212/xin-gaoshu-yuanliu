from pathlib import Path
import math,subprocess,sys,shutil
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parents[1];V=R/'制作材料/证据/视频';V.mkdir(parents=True,exist_ok=True)
FF=shutil.which('ffmpeg');font={n:ImageFont.truetype(r'C:\Windows\Fonts\msyh.ttc',n) for n in [20,24,28,34]}
def frame(sec):
 x=.5*math.exp(-sec*math.log(5)/18) if sec<18 else .1 if sec<22 else .1*math.exp(-(sec-22)/6)
 xi=2*x/3;Q=1+x;D=1+1.5*x
 im=Image.new('RGB',(1280,720),'#f5f7fa');d=ImageDraw.Draw(im)
 def text(a,b,v,n=24,c='#18384b'):d.text((a,b),v,font=font[n],fill=c)
 text(35,18,'端点靠近0，共同点也被夹向0',34)
 text(35,72,'f(t)=t²+t³，g(t)=t²；比较区间[0,x]内的同一个ξ。')
 X=lambda u:80+460*u;Y=lambda v:465-v*210
 d.line((80,140,80,465,560,465),fill='#879dab',width=2)
 pts=[(X((i/160)**2),Y((i/160)**2+x*(i/160)**3)) for i in range(161)]
 d.line(pts,fill='#168989',width=4);d.line((X(0),Y(0),X(1),Y(Q)),fill='#c77620',width=3)
 U=4/9;W=4/9+8*x/27
 d.line((X(.2),Y(W+Q*(.2-U)),X(.78),Y(W+Q*(.78-U))),fill='#8663a8',width=4)
 d.ellipse((X(U)-5,Y(W)-5,X(U)+5,Y(W)+5),fill='#8663a8');text(X(U)+10,Y(W)-35,'t=ξ',20,c='#8663a8')
 text(90,120,'横轴g/x²，纵轴f/x²',20);text(65,470,'0',20);text(525,470,'1',20)
 text(650,140,f'x={x:.6f}，ξ=2x/3={xi:.6f}',24)
 text(650,200,f'原比值 Q=1+x={Q:.8f}',28,c='#c77620')
 text(650,255,f'端点导数比 D(x)={D:.8f}',28)
 text(650,310,f'共同点导数比 D(ξ)={Q:.8f}',28,c='#8663a8')
 text(650,380,'Q=D(ξ)，有限x时已精确成立。',24)
 text(650,424,'Q与D(x)一般不同，但极限同为1。',24)
 text(35,530,'下方按固定尺度看参数区间；上图随x调整两坐标共同尺度。',20)
 B=lambda t:100+900*t
 d.line((B(0),600,B(.5),600),fill='#879dab',width=2)
 d.line((B(0),600,B(x),600),fill='#c77620',width=5)
 for t,l,c in [(0,'0','#18384b'),(xi,'ξ','#8663a8'),(x,'x','#c77620')]:
  d.ellipse((B(t)-5,595,B(t)+5,605),fill=c)
  if t>0:d.line((B(t),600,B(t),580 if l=='ξ' else 620),fill=c,width=2)
 text(85,609,'0',20);text(550,609,'0.5',20);text(650,565,f'0 < ξ={xi:.5f} < x={x:.5f}',24)
 subtitle='在基点0，两个导数都是0；到附近寻找共同点。' if sec<10 else '割线与ξ处切线平行，同一个ξ同时用于分子和分母。' if sec<18 else '暂停，x=0.1，ξ=1/15，原比值1.1，端点导数比1.15。' if sec<22 else '区间越来越短；ξ也趋0，共同点导数比因此趋1。'
 d.rectangle((0,655,1280,720),fill='#18384b');text(35,672,subtitle,24,c='white')
 return im
def encode(out,start,length):
 p=subprocess.Popen([FF,'-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','20','-i','-','-an','-c:v','libx264','-preset','fast','-crf','23','-pix_fmt','yuv420p','-movflags','+faststart',str(out)],stdin=subprocess.PIPE)
 for i in range(length*20):p.stdin.write(frame(start+i/20).tobytes())
 p.stdin.close();assert p.wait()==0
if '--preview' in sys.argv:
 for sec in [0,12,18,38]:frame(sec).save(V/f'video-{sec:02}.png')
 encode(V/'preview.mp4',17,3);print('Video key frames and 3s preview ready')
else:encode(R/'视频/V3-2a.mp4',0,44);print('44s video exported')
