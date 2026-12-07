from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle
from PIL import Image, ImageOps, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'图示'
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei','SimHei','DejaVu Sans'],
                     'axes.unicode_minus':False,'font.size':13})
BLUE, GOLD, GREEN = '#2b6b9b', '#c58022', '#32826b'

def setup(title, limits=(-1.6,2.6,-1.45,1.45)):
    fig, ax = plt.subplots(figsize=(10,4.3),layout='constrained')
    ax.set_aspect('equal'); ax.axis('off')
    ax.set(xlim=limits[:2],ylim=limits[2:]); ax.set_title(title,loc='left',pad=16)
    return fig,ax

def save(fig,name):
    if name not in {'壳面','球体','做功','闸门','反演','检验','快速','谱系'}:
        plt.close(fig)
        return
    fig.savefig(OUT/(name+'.png'),dpi=160,facecolor='#fbfaf6')
    plt.close(fig)

def dot(ax,x,y,label,offset=(0.04,-0.18),color=BLUE):
    ax.plot(x,y,'o',color=color,ms=5)
    ax.text(x+offset[0],y+offset[1],label,color=color)

def shell(ax,q=0.5):
    ax.add_patch(Circle((0,0),1,fill=False,lw=2.5,color=BLUE))
    ax.axhline(0,lw=.7,color='#b2b2b2',xmin=.08,xmax=.93)
    dot(ax,0,0,'O'); dot(ax,q,0,'P',color=GOLD)

fig,ax=setup('从一层球壳开始，质点可以在壳内或壳外')
shell(ax,1.7)
ax.annotate('',(0,1),(0,0),arrowprops={'arrowstyle':'->','color':BLUE})
ax.text(.08,.5,'R'); ax.text(.7,-.38,'r')
ax.text(-1.45,1.12,'均匀薄壳，质量 M'); ax.text(1.35,.5,'测试质量 m')
save(fig,'开场')

fig,ax=setup('两块实际面积相等的小片，距离分别为 R+r 与 R-r')
shell(ax,.5)
for x,c in [(-1,BLUE),(1,GOLD)]:
    ax.plot([x,x],[-.12,.12],lw=8,color=c)
ax.annotate('',(-1,-.55),(.5,-.55),arrowprops={'arrowstyle':'<->','color':BLUE})
ax.annotate('',(.5,.5),(1,.5),arrowprops={'arrowstyle':'<->','color':GOLD})
ax.text(-.6,-.82,'R+r'); ax.text(.52,.65,'R-r')
ax.text(1.25,-.6,'这里只比较两片\n其余质量尚未相加')
save(fig,'近远')

fig,ax=setup('穿过 P 的弦与反向窄锥，两端法线沿半径')
shell(ax,.5)
t=.68; v=np.array([np.cos(t),np.sin(t)]); p=np.array([.5,0])
h=np.sqrt(1-.5**2*np.sin(t)**2)
A=p+(h-.5*np.cos(t))*v; B=p-(h+.5*np.cos(t))*v
for point,label in [(A,'A'),(B,'B')]:
    ax.plot([0,point[0]],[0,point[1]],color=GREEN,lw=1.8)
    dot(ax,*point,label,offset=(.07,.05))
ax.plot([B[0],A[0]],[B[1],A[1]],color=GOLD,lw=2)
for dt in [-.055,.055]:
    w=np.array([np.cos(t+dt),np.sin(t+dt)])
    hh=np.sqrt(1-.5**2*np.sin(t+dt)**2)
    aa=p+(hh-.5*np.cos(t+dt))*w; bb=p-(hh+.5*np.cos(t+dt))*w
    ax.plot([bb[0],aa[0]],[bb[1],aa[1]],color=GOLD,alpha=.5)
ax.text(1.15,.85,'OA = OB\n两个底角相等\n两端开口相同')
ax.text(1.15,-.65,'绿色为法线\n金色为射线束截面')
save(fig,'窄锥')

fig,ax=setup('同一圆环上的距离相同，横向分力成对抵消')
shell(ax,1.8)
x=.4; y=np.sqrt(1-x*x)
ax.plot([x,x],[-y,y],color=GOLD,lw=3)
ax.plot([x,1.8],[y,0],color=BLUE,lw=2)
ax.plot([x,1.8],[-y,0],color=BLUE,lw=1,ls='--')
dot(ax,x,y,'Q',offset=(-.18,.12)); dot(ax,x,0,'H')
ax.text(.85,.64,'s'); ax.text(.86,-.24,'r-x'); ax.text(-.16,.48,r'$\sqrt{R^2-x^2}$',fontsize=12)
ax.text(1.12,-1.03,'向内的投影因子 (r-x)/s')
save(fig,'圆环')

fig,ax=setup('靠近球面时，最近的一小片贡献变化很快')
shell(ax,.97)
ax.plot([1,1],[-.15,.15],lw=6,color=GOLD)
ax.annotate('最近距离 |R-r|',xy=(1.01,.05),xytext=(1.3,.65),
            arrowprops={'arrowstyle':'->','color':GOLD},color=GOLD)
ax.text(-1.25,-1.25,'比较相同圆环数下的远离壳面与接近壳面位置')
save(fig,'壳面')

fig,ax=setup('完整球面不变，分别改变距离指数或南北密度')
shell(ax,.3)
tt=np.linspace(-np.pi/2,np.pi/2,100)
ax.plot(np.cos(tt),np.sin(tt),color=GOLD,lw=8,alpha=.65)
ax.text(1.2,.75,r'$1/s^2\ \longrightarrow\ 1/s^p$')
ax.text(1.2,-.2,r'$\sigma(u)=\sigma_0(1+\epsilon u)$')
ax.text(1.2,-.7,'右侧较密或较疏\n总质量仍保持不变')
save(fig,'条件')

fig,ax=setup('质点半径 r 把同心薄层分成内外两组')
for radius in [.2,.4,.6,.8,1]:
    ax.add_patch(Circle((0,0),radius,fill=False,color=BLUE,alpha=.35+radius*.5,lw=1.8))
dot(ax,0,0,'O'); dot(ax,.55,0,'P',color=GOLD)
ax.plot([0,.55],[0,0],color=GOLD,lw=2)
ax.text(.17,.13,'r'); ax.text(1.15,.55,'a < r 的层'); ax.text(1.15,-.25,'a > r 的层')
ax.text(-1.25,-1.27,'体密度只随半径 a 变化，称为球对称')
save(fig,'球体')

fig,ax=setup('沿径向缓慢搬运，各段使用当地的力',(-.7,4,-1.3,1.3))
ax.add_patch(Circle((0,0),.55,color=BLUE,alpha=.25))
ax.plot([0,3.6],[0,0],color='grey',lw=1)
dot(ax,1.2,0,'aR',color=GOLD); dot(ax,3,0,'bR',color=GOLD)
ax.annotate('向外位移',xy=(2.9,.5),xytext=(1.2,.5),arrowprops={'arrowstyle':'->','color':GOLD})
for x,l in [(1.2,.5),(2,.28),(3,.13)]:
    ax.arrow(x,0,-l,0,width=.02,head_width=.1,length_includes_head=True,color=BLUE)
ax.text(.65,-.85,'蓝色箭头表示向内引力，距离越远力越小')
save(fig,'做功')

fig,ax=setup('水平窄条上深度相同，整块闸门从水面延伸到 H',(-.5,4,-2.8,.7))
ax.plot([-.2,3.6],[0,0],color=BLUE,lw=2); ax.text(2.7,.15,'水面')
ax.add_patch(Rectangle((.2,-2),1.4,2,fill=False,lw=2,color=BLUE))
ax.add_patch(Rectangle((.2,-1.3),1.4,.13,color=GOLD,alpha=.6))
ax.annotate('',(2,-2),(2,0),arrowprops={'arrowstyle':'<->','color':BLUE})
ax.text(2.12,-1,'H'); ax.text(1.75,-1.25,'h'); ax.text(.75,-2.27,'宽 b')
ax.text(2.5,-1.65,'越深压强越大\n力臂也越长')
save(fig,'闸门')

fig,ax=setup('多个源的引力有不同方向，需要按向量相加',(-1.5,3,-1.8,1.7))
for x,y,r in [(0,.75,.35),(0,-.75,.35)]:
    ax.add_patch(Circle((x,y),r,color=BLUE,alpha=.3))
    dot(ax,x,y,'源',offset=(-.12,-.05))
dot(ax,2,0,'P',color=GOLD)
for y in [.75,-.75]:
    ax.annotate('',(1.05,y*.48),(2,0),arrowprops={'arrowstyle':'->','color':BLUE,'lw':2})
ax.text(-1.2,-1.45,'两源对称只保证横向抵消，尚未保证等于中心质点')
save(fig,'多体')

fig,ax=setup('总质量相同，内部模型不同；测量可位于外部或内部',(-1.5,4.4,-1.5,1.5))
for x,c,label in [(0,1,'A 均匀球'),(2,.5,'B 小核心')]:
    ax.add_patch(Circle((x,0),1,fill=False,color=BLUE,lw=2))
    ax.add_patch(Circle((x,0),c,color=BLUE,alpha=.25))
    ax.text(x-.65,-1.3,label)
dot(ax,3.6,.1,'外部测量',offset=(-.2,.25),color=GOLD)
ax.plot([2,2.5],[0,0],color=GOLD); ax.text(2.1,.15,'cR')
save(fig,'反演')

fig,ax=plt.subplots(figsize=(10,4),layout='constrained'); ax.axis('off')
for x,label in [(.02,'选定质量形状\n与作用规律'),(.37,'计算装置的\n可测信号'),(.72,'与有限精度的\n观测作比较')]:
    ax.add_patch(Rectangle((x,.4),.25,.35,transform=ax.transAxes,fill=False,lw=2,color=BLUE))
    ax.text(x+.125,.575,label,transform=ax.transAxes,ha='center',va='center',fontsize=16)
for x in [.28,.63]:
    ax.annotate('',(x+.08,.575),(x,.575),xycoords='axes fraction',arrowprops={'arrowstyle':'->','lw':2,'color':GOLD})
ax.text(.5,.15,'需要辨别规律偏差、质量模型误差与测量误差',transform=ax.transAxes,ha='center',fontsize=15)
save(fig,'检验')

fig,ax=setup('近处保留细节，远处按允许误差合并',(-1.5,4,-1.4,1.4))
dot(ax,0,.45,'M/2',offset=(-.6,.08)); dot(ax,0,-.45,'M/2',offset=(-.6,-.22))
dot(ax,0,0,'中心',offset=(.13,-.08),color=GREEN)
dot(ax,3,0,'P',color=GOLD)
ax.add_patch(Rectangle((-.35,-.75),.7,1.5,fill=False,color=BLUE,ls='--'))
ax.plot([0,3],[0,0],color=GOLD); ax.text(1.5,.12,'r')
ax.text(.18,.3,'d'); ax.text(.35,-1.12,'尺寸与距离的比值决定近似是否够用')
save(fig,'快速')

fig,ax=plt.subplots(figsize=(12,5),layout='constrained'); ax.axis('off')
boxes=[(.01,.58,.25,.28,'球壳的内部配对\nNewton 1687，命题70'),
       (.36,.58,.27,.28,'球外的圆环积分\n现代符号重述'),
       (.73,.58,.25,.28,'同心薄层叠成球\nNewton，命题73'),
       (.01,.08,.25,.26,'内部反演\nScheeres 等 2020 [2]'),
       (.36,.08,.27,.26,'短程规律检验\nLee 等 2020 [3]'),
       (.73,.08,.25,.26,'快速引力求和\nBarnes–Hut 1986 [4]\nDehnen 2002 [5]')]
for x,y,w,h,label in boxes:
    # 图中文字用普通连接词，避免破折号式标题。
    label=label.replace('Barnes–Hut','Barnes 与 Hut')
    ax.add_patch(Rectangle((x,y),w,h,fill=False,lw=1.8,color=BLUE,transform=ax.transAxes))
    ax.text(x+w/2,y+h/2,label,transform=ax.transAxes,ha='center',va='center',fontsize=14)
for start,end in [((.26,.72),(.36,.72)),((.63,.72),(.73,.72)),((.855,.58),(.14,.34)),((.14,.58),(.49,.34)),((.855,.58),(.855,.34))]:
    ax.annotate('',end,start,xycoords='axes fraction',arrowprops={'arrowstyle':'->','color':GOLD,'lw':1.5})
ax.set_title('问题 → 方法 → 文献 → 今天的追问\n文献编号的题名与原文链接见本图上方参考文献',loc='left',fontsize=16,pad=14)
save(fig,'谱系')

images=[]
for p in sorted(OUT.glob('*.png')):
    im=Image.open(p).convert('RGB'); im.thumbnail((500,250))
    tile=Image.new('RGB',(520,290),'white'); tile.paste(im,((520-im.width)//2,10))
    images.append(tile)
contact=Image.new('RGB',(1040,290*((len(images)+1)//2)),'#eeeeee')
for i,tile in enumerate(images): contact.paste(tile,((i%2)*520,(i//2)*290))
contact.save(ROOT/'制作材料/图示总览.png')
print('PNG figures',len(images))
