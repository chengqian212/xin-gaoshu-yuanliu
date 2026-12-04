"""Recreate the question diagrams; no archived files are required."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/'图示'
OUT.mkdir(exist_ok=True)
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei','SimHei','DejaVu Sans'],
                     'axes.unicode_minus':False,'font.size':11})
blue,orange,green='#28678a','#bc6b33','#27877c'
f=lambda x:x**3-x-1

def finish(fig,name):
    fig.tight_layout()
    fig.savefig(OUT/(name+'.png'),dpi=155,bbox_inches='tight')
    plt.close(fig)

fig,ax=plt.subplots(figsize=(7.4,2.5))
x=np.linspace(1,2,300);ax.plot(x,f(x),color=blue)
ax.scatter([1,2],[-1,5],color=orange);ax.axhline(0,color='grey',lw=.8)
ax.annotate('(1, -1)',(1,-1),xytext=(1.08,-.6));ax.annotate('(2, 5)',(2,5),xytext=(1.72,4.7))
ax.set(xlabel='横坐标 x',ylabel='方程左边的值',title='端点之间，曲线在何处穿过横轴？')
finish(fig,'开场')

fig,ax=plt.subplots(figsize=(7.4,2.2));ax.set_axis_off()
ax.plot([.08,.92],[.45,.45],color=blue,transform=ax.transAxes)
for t,label in [(.08,'2'),(.92,'2.2')]:
    ax.plot([t,t],[.4,.5],color=blue,transform=ax.transAxes);ax.text(t,.28,label,ha='center',transform=ax.transAxes)
ax.annotate('',xy=(.64,.65),xytext=(.08,.65),xycoords='axes fraction',arrowprops={'arrowstyle':'<->','color':orange})
ax.text(.36,.76,'未知修正 p',ha='center',transform=ax.transAxes)
ax.scatter([.64],[.45],s=55,facecolors='white',edgecolors=orange,transform=ax.transAxes)
ax.text(.64,.23,'y = 2 + p',ha='center',transform=ax.transAxes)
ax.text(.08,.96,'把未知根改写成基点与小修正，尚未算出 p',transform=ax.transAxes)
finish(fig,'小量修正')

fig,ax=plt.subplots(figsize=(7.4,2.8));x=np.linspace(1.05,1.9,300);a=1.6
ax.plot(x,f(x),label='曲线',color=blue);ax.plot(x,f(a)+(3*a*a-1)*(x-a),'--',label='A 点切线',color=orange)
ax.scatter([a],[f(a)],color=orange);ax.annotate('A',(a,f(a)),xytext=(a+.03,f(a)))
ax.axhline(0,color='grey',lw=.8);ax.set(xlabel='横坐标',ylabel='高度',title='切线怎样把高度差换成横向修正？');ax.legend()
finish(fig,'切线问题')

fig,ax=plt.subplots(figsize=(7.4,2.5));x=np.linspace(1,2,300)
ax.plot(x,f(x),color=blue,label='递增曲线');ax.axhline(0,color='grey',lw=.8)
ax.scatter([1.9],[f(1.9)],color=orange);ax.annotate('当前点',(1.9,f(1.9)),xytext=(1.64,4.3))
ax.text(1.25,.4,'根在区间内，下一步在哪里？',fontsize=10)
ax.set(xlabel='横坐标',ylabel='高度',title='需控制每一步，而不只看前几步');ax.legend(loc='upper left')
finish(fig,'收敛问题')

fig,axs=plt.subplots(1,3,figsize=(9,2.4))
for ax,fn,interval,title in [(axs[0],f,(-.2,1.3),'斜率可能为零'),(axs[1],lambda x:x**3-2*x+2,(-.3,1.3),'可计算的下一步'),(axs[2],lambda x:(x-1)**2,(0,2),'曲线接触横轴')]:
    x=np.linspace(*interval,240);ax.plot(x,fn(x),color=blue);ax.axhline(0,color='grey',lw=.7);ax.set_title(title);ax.set_xlabel('x')
axs[0].scatter([1/np.sqrt(3)],[f(1/np.sqrt(3))],color=orange)
axs[1].scatter([0],[2],color=orange);axs[1].annotate('初值0',(0,2),xytext=(.2,2.2))
finish(fig,'失败问题')

fig,ax=plt.subplots(figsize=(7.4,2));ax.set_axis_off()
ax.axvspan(.16,.84,ymin=.35,ymax=.65,color='#dceee9')
ax.plot([.08,.92],[.5,.5],color=blue,transform=ax.transAxes)
for t,label in [(.08,'a'),(.16,'a+θ(b-a)'),(.84,'b-θ(b-a)'),(.92,'b')]:
    ax.plot([t,t],[.43,.57],transform=ax.transAxes,color=blue)
    ax.text(t,.22,label,transform=ax.transAxes,ha='center',fontsize=10)
ax.text(.5,.74,'候选点须落在中央区域；否则改取中点',ha='center',transform=ax.transAxes)
finish(fig,'保护问题')

roots=np.array([1,complex(-.5,np.sqrt(3)/2),complex(-.5,-np.sqrt(3)/2)])
fig,ax=plt.subplots(figsize=(6.4,3));ax.axhline(0,color='grey',lw=.7);ax.axvline(0,color='grey',lw=.7)
ax.scatter(roots.real,roots.imag,marker='*',s=140,color=blue,label='已知的三个根')
ax.scatter([-1.6,-.8,.5,1.6],[0]*4,facecolors='white',edgecolors=orange,label='实轴起点')
z=1.2*roots;ax.scatter(z.real,z.imag,marker='s',facecolors='white',edgecolors=green,label='旋转起点')
ax.set(xlabel='实部 u',ylabel='虚部 v',title='两种初值安排，尚未计算各自去向');ax.axis('equal');ax.legend(loc='upper left',fontsize=9)
finish(fig,'初值问题')

fig,axs=plt.subplots(1,2,figsize=(7.4,2.5))
for ax,scale in zip(axs,[1,1e-12]):
    x=np.linspace(0,1.3,100);ax.plot(x,scale*(x-1),color=blue);ax.axhline(0,color='grey',lw=.7);ax.scatter([0],[-scale],color=orange)
    ax.set_title('f(x) = x - 1' if scale==1 else r'$f(x)=10^{-12}(x-1)$');ax.set_xlabel('x')
axs[0].set_ylabel('残差对应的高度');finish(fig,'认证问题')

fig,ax=plt.subplots(figsize=(7.4,2.3));ax.set_axis_off()
for y,a,b,label in [(.65,.1,.9,'原区间'),(.27,.25,.75,'显示到较少位，端点可能移动')]:
    ax.plot([a,b],[y,y],lw=6,color=blue,transform=ax.transAxes)
    ax.text(.5,y+.14,label,ha='center',transform=ax.transAxes)
    ax.scatter([a,b],[y,y],s=30,color=orange,transform=ax.transAxes)
ax.text(.5,.02,'检查新端点是否仍向外包住原区间',ha='center',transform=ax.transAxes)
finish(fig,'舍入问题')

fig,ax=plt.subplots(figsize=(7.4,2.5));ax.set_axis_off()
for i,y in enumerate([.2,.5,.8]):
    ax.scatter([.83],[y],s=130,marker='*',color=blue,transform=ax.transAxes)
    ax.text(.9,y,'根'+str(i+1),va='center',transform=ax.transAxes)
for i,y in enumerate(np.linspace(.15,.85,7)):
    ax.scatter([.12],[y],s=30,facecolors='white',edgecolors=orange,transform=ax.transAxes)
ax.text(.3,.92,'起点很多，仍需检查不同根的覆盖',transform=ax.transAxes)
ax.text(.45,.48,'待核对的去向',transform=ax.transAxes,ha='center')
finish(fig,'漏根问题')
