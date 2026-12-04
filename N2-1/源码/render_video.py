"""Controlled mathematical animation, Chinese subtitles, 40s / 20 fps.
Preview first: --preview writes the same renderer's key frames and 3s clip.
"""
from pathlib import Path
import math, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
R=Path(__file__).resolve().parents[1]
OUT=R/'视频';OUT.mkdir(exist_ok=True)
FF=Path(r'D:\Qian_Cheng\Tools\ffmpeg\ffmpeg.exe')
font=lambda n:ImageFont.truetype(r'C:\Windows\Fonts\msyh.ttc',n)
F={n:font(n) for n in [19,22,25,30,38]}
def frame(t):
    im=Image.new('RGB',(1280,720),'#f5f7fa');d=ImageDraw.Draw(im)
    def text(x,y,s,n=25,col='#163347'): d.text((x,y),s,font=F[n],fill=col)
    text(45,25,'两点靠近，斜率留下什么？',38)
    text(45,82,'y=x²    P=(2,4)    Q=(2+h,(2+h)²)',25)
    # Nonzero increments on each side; fixed point and fixed coordinate scale.
    if t<18:h=.8*math.exp(-t/4.5)
    elif t<34:h=-.8*math.exp(-(t-18)/4)
    else:h=.008
    X=lambda x:85+145*x;Y=lambda y:590-29*y
    d.line((X(0),Y(16),X(0),Y(0),X(4),Y(0)),fill='#8297a5',width=2)
    for x in range(5):text(X(x)-6,600,str(x),19)
    for y in [4,8,12,16]:text(42,Y(y)-10,str(y),19)
    text(675,600,'x',22);text(65,108,'y',22)
    d.line([(X(i/80),Y((i/80)**2)) for i in range(321)],fill='#1962a5',width=4)
    for k,col in [(4+h,'#168989'),(4,'#c77620')]:
        # Bound line segment to chart y range [0,16].
        left=max(0,2-4/k);right=min(4,2+12/k)
        d.line((X(left),Y(4+k*(left-2)),X(right),Y(4+k*(right-2))),fill=col,width=3)
    for x,y,l in [(2,4,'P'),(2+h,(2+h)**2,'Q')]:
        xx,yy=X(x),Y(y);d.ellipse((xx-6,yy-6,xx+6,yy+6),fill='#163347')
        text(xx+8,yy-(30 if l=='Q' else -4),l,22)
    text(770,145,f'h = {h:+.5f}',30)
    text(770,200,f'Δx = {h:+.5f}',25)
    text(770,245,f'Δy = {4*h+h*h:+.5f}',25)
    text(770,310,f'割线斜率 = {4+h:.5f}',30,col='#168989')
    text(770,365,'切线斜率 = 4',30,col='#c77620')
    text(770,435,'青色为割线',22,col='#168989');text(770,472,'橙色为切线',22,col='#c77620')
    subtitle=('h 保持非零，先计算两点间的增量之比。' if t<8 else
              'Δy=4h+h²，除以 h 得到 4+h。' if t<18 else
              '从左边靠近时，h 为负；斜率也趋于 4。' if t<28 else
              '两个增量都趋于 0，比值趋于同一个有限数 4。' if t<34 else
              '切线经过 (2,4)，方程为 y−4=4(x−2)。')
    d.rectangle((0,653,1280,720),fill='#163347');text(45,667,subtitle,25,col='white')
    return im
def encode(path,start,duration):
    args=[str(FF),'-y','-loglevel','error','-f','rawvideo','-vcodec','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','20','-i','-','-an','-c:v','libx264','-preset','fast','-crf','23','-pix_fmt','yuv420p','-movflags','+faststart',str(path)]
    proc=subprocess.Popen(args,stdin=subprocess.PIPE)
    for i in range(int(duration*20)):proc.stdin.write(frame(start+i/20).tobytes())
    proc.stdin.close()
    if proc.wait():raise RuntimeError('ffmpeg encode failed')
if '--preview' in sys.argv:
    for t in [0,16,24,36]:frame(t).save(OUT/f'video-{t:02}.png')
    encode(OUT/'preview.mp4',14,3)
    print('Preview + 4 key frames ready')
else:
    encode(R/'视频/V2-1a.mp4',0,40)
    print('Final 40-second video ready')
