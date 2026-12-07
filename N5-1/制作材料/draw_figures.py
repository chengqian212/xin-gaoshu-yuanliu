from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon,Rectangle
ROOT=Path(__file__).resolve().parents[1]
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei','SimHei','DejaVu Sans'],'axes.unicode_minus':False,'font.size':12})
B,O,K='#3b779d','#d58a31','#263c4b'
OUT=ROOT/'图示';OUT.mkdir(exist_ok=True)
def save(fig,name):
    fig.savefig(OUT/f'{name}.png',dpi=170,bbox_inches='tight');plt.close(fig)
def panel(cols=1):
    return plt.subplots(1,cols,figsize=(8.4,3.5),layout='constrained',squeeze=False)
def axes(ax,xlabel='x',ylabel='高度'):
    ax.set_xlabel(xlabel);ax.set_ylabel(ylabel);ax.spines[['top','right']].set_visible(False)

fig,aa=panel();ax=aa[0,0];x=np.linspace(-1,1,401)
ax.fill_between(x,0,1-x*x,color=B,alpha=.15);ax.plot(x,1-x*x,color=K)
ax.add_patch(Polygon([(-1,0),(0,1),(1,0)],fill=False,edgecolor=O,lw=2))
ax.add_patch(Rectangle((-1,0),2,1,fill=False,edgecolor=B,ls='--'))
ax.text(-.95,1.08,'外包矩形');ax.text(-.23,.2,'中央三角形');axes(ax);ax.set_ylim(-.05,1.25);save(fig,'F-opening')

fig,aa=panel();ax=aa[0,0]
ax.plot(x,1-x*x,color=K);ax.fill_between(x,0,1-x*x,color=B,alpha=.12)
ax.add_patch(Polygon([(-1,0),(0,1),(1,0)],color=B,alpha=.4))
for u,v in [(-1,0),(0,1)]:
    m=(u+v)/2;ax.add_patch(Polygon([(u,1-u*u),(m,1-m*m),(v,1-v*v)],color=O,alpha=.65))
for a,b,label in [(-1,0,'P'),(0,1,'R'),(1,0,'Q')]:ax.annotate(label,(a,b),xytext=(4,6),textcoords='offset points')
axes(ax);ax.set_ylim(-.05,1.18);save(fig,'F1')

fig,aa=panel();ax=aa[0,0];x=np.linspace(-1,0,301)
ax.plot(x,1-x*x,color=K);ax.plot(x,x+1,color=B)
ax.add_patch(Polygon([(-1,0),(-.5,.75),(0,1)],color=O,alpha=.3))
ax.plot([-.5,-.5],[.5,.75],color='#b33f3f',lw=3)
ax.plot([-1,0],[.5,.5],ls='--',color=K,lw=.8)
for a,b,label,off in [(-1,0,'P=(-1,0)',(3,4)),(0,1,'R=(0,1)',(-90,8)),(-.5,.75,'U=(-1/2,3/4)',(-125,7)),(-.5,.5,'V=(-1/2,1/2)',(8,-3))]:
    ax.scatter([a],[b],color=K,s=18);ax.annotate(label,(a,b),xytext=off,textcoords='offset points')
ax.text(-.88,.35,'水平高 1/2');ax.text(-.34,.35,'水平高 1/2');axes(ax);ax.set_ylim(-.06,1.2);save(fig,'F1-detail')

fig,aa=panel();ax=aa[0,0];u,v=-.5,0;x=np.linspace(u,v,301);line=1+u*v-(u+v)*x;h=(v-u)**2/4
ax.fill_between(x,line,line+h,color=O,alpha=.3);ax.plot(x,line,color=B,label='弦');ax.plot(x,1-x*x,color=K,label='抛物线弧')
ax.plot(x,line+h,color=O,label='弦上移最大高差');ax.annotate('竖直高差 h',(-.25,.91),(-.17,.84),arrowprops={'arrowstyle':'->'})
axes(ax);ax.legend(loc='upper left');save(fig,'F1-bound')

fig,aa=panel(2);t=np.linspace(0,2*np.pi,401)
for ax,n in zip(aa[0],[6,12]):
    angles=np.arange(n)*2*np.pi/n;out=angles+np.pi/n
    ax.add_patch(Polygon(np.c_[np.cos(out),np.sin(out)]/np.cos(np.pi/n),facecolor=O,edgecolor=O,alpha=.3))
    ax.add_patch(Polygon(np.c_[np.cos(angles),np.sin(angles)],facecolor=B,edgecolor=B,alpha=.4))
    ax.plot(np.cos(t),np.sin(t),color=K);ax.set(aspect='equal',xlim=(-1.3,1.3),ylim=(-1.3,1.3),title=f'同一个单位圆，n={n}')
    axes(ax,'x','y')
save(fig,'F2')

fig,aa=panel(2)
for ax,s in zip(aa[0],[0,1.4]):
    ax.add_patch(Polygon([(0,0),(2,0),(2+s,1),(s,1)],facecolor=B,alpha=.2,edgecolor=B))
    for y in [.2,.5,.8]:ax.plot([s*y,2+s*y],[y,y],color=O,lw=2)
    ax.set(xlim=(-.2,3.7),ylim=(-.1,1.2),title='原来的一叠纸' if s==0 else '各层只作水平移动');axes(ax,'水平位置','高度 y')
save(fig,'F3')

fig,aa=panel();ax=aa[0,0];x=np.linspace(0,1,301);ax.plot(x,x*x,color=K,label='x²')
for a,b in zip(np.linspace(0,1,5)[:-1],np.linspace(0,1,5)[1:]):
    ax.axvline(a,color=B,alpha=.3);ax.scatter([a,(a+b)/2,b],[a*a,((a+b)/2)**2,b*b],color=[B,O,K],s=24)
ax.text(.04,.85,'蓝点为左端，橙点为中点，深色点为右端');axes(ax);save(fig,'F4')

fig,aa=panel(2)
for ax,p,title in zip(aa[0],[np.linspace(0,1,9),np.r_[np.linspace(0,.5,8),1]],['每段一起变窄','左半边加分点，右半边保留']):
    ax.plot(x,x*x,color=K)
    for a in p:ax.axvline(a,color=B,alpha=.45)
    if p[-2]==.5:ax.axvspan(.5,1,color=O,alpha=.18)
    ax.set(title=title,xlim=(0,1),ylim=(0,1.05));axes(ax)
save(fig,'F5')

fig,aa=panel();ax=aa[0,0];n=5
for a in np.linspace(0,1,n+1):ax.axvline(a,color=B,lw=.8,alpha=.4)
ax.scatter((np.arange(n)+.25)/n,np.ones(n),color=B,label='有理取点的类别示意')
ax.scatter((np.arange(n)+np.sqrt(2)/2)/n,np.zeros(n),color=O,marker='x',label='无理取点的类别示意')
ax.set(xlim=(0,1),ylim=(-.3,1.5),yticks=[0,1]);axes(ax,'x','候选高度');ax.legend(loc='upper center',ncol=2,fontsize=10)
ax.text(.03,.42,'只画有限代表，不表示两类点的数量比例');save(fig,'F6')

fig,aa=panel();ax=aa[0,0];t=np.linspace(0,1,301);v=2*t-1
ax.plot(t,v,color=K);ax.fill_between(t,0,v,where=v<=0,color=O,alpha=.3);ax.fill_between(t,0,v,where=v>=0,color=B,alpha=.3)
ax.axhline(0,color=K,lw=.8);ax.text(.06,-.75,'负方向运动');ax.text(.65,.65,'正方向运动');axes(ax,'时间/秒','速度/(米/秒)');save(fig,'F7')

fig,aa=panel(2)
aa[0,0].plot(x,x*x,color=B);aa[0,0].fill_between(x,0,x*x,color=B,alpha=.15)
aa[0,0].axhline(.55,color=O,ls='--');aa[0,0].text(.04,.58,'候选高度 h，尚待确定');aa[0,0].set_title('高度连续变化')
aa[0,1].plot([0,.5],[0,0],color=B);aa[0,1].plot([.5,1],[1,1],color=B)
aa[0,1].scatter([.5],[0],facecolor='white',edgecolor=B);aa[0,1].scatter([.5],[1],color=B);aa[0,1].set_title('只有0、1两种高度')
for ax in aa[0]:axes(ax);ax.set_ylim(-.1,1.15)
save(fig,'F8')

fig,aa=panel();ax=aa[0,0];ax.plot(x,x*x,color=K)
ax.axvspan(0,.5,color=B,alpha=.12);ax.axvspan(.5,1,color=O,alpha=.12)
ax.axvline(.5,color=K,ls='--');ax.text(.12,.8,'左段');ax.text(.7,.3,'右段');axes(ax);save(fig,'FP1')
fig,aa=panel();ax=aa[0,0];xx=np.linspace(.15,.45,501);ax.plot(xx,np.maximum(1-abs(xx-.3)/.01,0),color=K)
tags=(np.arange(8)+.5)/8;ax.scatter(tags,np.zeros(8),color=B,label='取样位置');ax.set(xlim=(.15,.45),ylim=(-.1,1.15));axes(ax);ax.legend();save(fig,'FP1-narrow')

fig,aa=panel();ax=aa[0,0];ax.axhline(0,color=K);ax.scatter([1/3],[0],color=O,s=90,label='待包住的 q=1/3')
for q in [.332,.333,.334,.335]:ax.plot([q,q],[-.06,.06],color=B)
ax.set(xlim=(.3318,.3352),ylim=(-.4,.4),yticks=[],xticks=[.332,.333,.334,.335],xlabel='保留3位小数的候选端点')
ax.legend();ax.spines[['left','top','right']].set_visible(False);save(fig,'FP2')

fig,aa=panel(2);rng=np.random.default_rng(9)
for ax,p,title in zip(aa[0],[rng.random(12),(np.arange(12)+rng.random(12))/12],['独立随机点','每段各随机取1点']):
    for a in np.linspace(0,1,13):ax.axvline(a,color=B,alpha=.12)
    ax.scatter(p,np.zeros(12),color=B);ax.axvspan(.29,.31,color=O,alpha=.4);ax.set(title=title,xlim=(0,1),ylim=(-.4,.4),yticks=[]);ax.set_xlabel('x；橙带是窄峰所在区域')
save(fig,'FP3')
fig,aa=panel(2)
for ax,d in zip(aa[0],[1,2]):
    for i in range(5):ax.axvline(i/4,color=B,alpha=.5)
    if d==2:
        for i in range(5):ax.axhline(i/4,color=B,alpha=.5)
    ax.set(xlim=(0,1),ylim=(0,1),aspect='equal',title='每个方向分4段；'+('1个输入变量' if d==1 else '2个输入变量'))
    axes(ax,'x1','另一方向' if d==1 else 'x2')
save(fig,'FP3-grid')

fig,ax=plt.subplots(figsize=(10,6),layout='constrained');ax.axis('off');ax.set(xlim=(0,10),ylim=(0,6))
items=[(.2,5,'弯边面积如何确定'),(.2,3.7,'阿基米德，公元前3世纪\n《抛物线求积》\n添三角形，控制余量'),(5.1,3.7,'刘徽，263年\n《九章算术注》方田\n割圆，追踪损失'),
(.2,2.05,'卡瓦列里，1635年\n《不可分量几何学》\n对应截线比较'),(5.1,2.05,'柯西，1823年\n微积分讲义第21讲\n连续函数细分求和'),
(.2,.4,'黎曼，1854年作、1867年刊\n论三角级数表示，第4节\n一般函数的可积条件'),(5.1,.4,'现代形式\n最大宽度控制误差\n任意取点得到同一累积量')]
for a,b,s in items:ax.text(a,b,s,va='center',bbox={'boxstyle':'round,pad=.5','facecolor':'#edf3f7','edgecolor':B},fontsize=11)
for p,q in [((1,4.3),(1,4.7)),((6,4.3),(3.4,4.9)),((1,2.7),(1,3.1)),((4.8,2.05),(3.4,2.05)),((1,1.1),(6,1.5)),((4.8,.4),(3.9,.4))]:
    ax.annotate('',xy=p,xytext=q,arrowprops={'arrowstyle':'->','color':O})
save(fig,'F-genealogy')
print('generated',len(list(OUT.glob('*.png'))),'PNG figures')
