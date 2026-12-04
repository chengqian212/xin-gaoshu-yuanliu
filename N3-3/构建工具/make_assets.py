"""Original PNG diagrams for each of the six sections and three frontier cards."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch, Rectangle

ROOT=Path(__file__).resolve().parents[1]
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei'],'axes.unicode_minus':False,
                     'font.size':12,'savefig.dpi':160})
BLUE='#276c94'; ORANGE='#b86a31'; INK='#243c48'; GREEN='#26715b'
def save(fig,name):
    fig.savefig(ROOT/'图示'/f'{name}.png',bbox_inches='tight',facecolor='white');plt.close(fig)
def box(ax,x,y,w,h,text,color=BLUE):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.05',ec=color,fc='#f0f5f8',lw=1.4))
    ax.text(x+w/2,y+h/2,text,ha='center',va='center',color=INK)
def arrow(ax,start,end,text=''):
    ax.annotate('',xy=end,xytext=start,arrowprops={'arrowstyle':'->','color':INK,'lw':1.5})
    if text:ax.text((start[0]+end[0])/2,(start[1]+end[1])/2+.08,text,ha='center',fontsize=11)

fig,ax=plt.subplots(figsize=(9,2.4));ax.set(xlim=(0,10),ylim=(0,2.3));ax.axis('off')
box(ax,.1,.7,2.2,1,r'$\sqrt{1+u}$'+'\n'+r'$u=z^2/c^2$')
box(ax,3.2,.7,2.9,1,r'$1+bu+du^2$'+'\n待定的两个系数')
box(ax,7,.7,2.7,1,r'$Q(u)^2\ \ ?\ \ 1+u$'+'\n比较低次项')
arrow(ax,(2.4,1.2),(3.1,1.2));arrow(ax,(6.2,1.2),(6.9,1.2))
ax.text(5,.15,'开方不易直接算，先让平方后的低次项匹配',ha='center');save(fig,'newton')

fig,axes=plt.subplots(1,2,figsize=(9,2.6),layout='constrained')
xx=np.linspace(-1.5,1.5,300)
axes[0].plot(xx,np.sin(xx),color=BLUE,label='原函数')
axes[0].plot(xx,xx,color=ORANGE,linestyle='--',label='中心的切线')
axes[0].scatter([0],[0],color=INK);axes[0].annotate('中心 a',(0,0),(.35,-.55),arrowprops={'arrowstyle':'->'})
axes[0].set(xlabel='x',ylabel='函数值');axes[0].legend(fontsize=10)
axes[1].axis('off');axes[1].set(xlim=(0,1),ylim=(0,1))
box(axes[1],.1,.2,.8,.6,'中心的函数值\n一阶变化率\n二阶及后续变化率')
axes[1].text(.5,.03,'这些数据怎样决定多项式？',ha='center');save(fig,'taylor')

fig,ax=plt.subplots(figsize=(9,2.5),layout='constrained')
xx=np.linspace(0,1,300);ax.plot(xx,np.exp(xx),color=BLUE,label='函数')
ax.plot(xx,1+xx,color=ORANGE,linestyle='--',label='中心的一阶近似')
ax.axvspan(0,1,alpha=.07,color=GREEN);ax.scatter([0],[1],color=INK)
ax.annotate('中心匹配',(0,1),(.06,1.6),arrowprops={'arrowstyle':'->'})
ax.annotate('目标处的误差待控制',(1,2.3),(.42,2.55),arrowprops={'arrowstyle':'->'})
ax.set(xlabel='中心至目标的整段',ylabel='函数值');ax.legend(loc='upper left');save(fig,'remainder')

fig,ax=plt.subplots(figsize=(9,2.4));ax.set(xlim=(0,10),ylim=(0,2.5));ax.axis('off')
box(ax,.2,.65,3.3,1.2,'选择非零项数 m\n'+r'$T_{2m}=T_{2m-1}$')
box(ax,6.4,.65,3.3,1.2,'给定允许误差\n'+r'$\varepsilon$')
ax.text(5,1.55,r'$B_m=|x|^{2m+1}/(2m+1)!$',ha='center')
ax.text(5,.9,'是否不超过预算？',ha='center',color=GREEN)
arrow(ax,(3.6,1.2),(4.2,1.2));arrow(ax,(5.8,1.2),(6.3,1.2))
ax.text(5,.12,'近似数值容易算，停止还需要误差保证',ha='center');save(fig,'accuracy')

fig,ax=plt.subplots(figsize=(9,2.4));ax.set(xlim=(0,10),ylim=(0,2.4));ax.axis('off')
box(ax,.1,.8,2.6,1,r'$\sin x$'+'\n与 x 很接近')
box(ax,3.7,.8,2.6,1,r'$\sin x-x$'+'\n低阶项相消')
box(ax,7.2,.8,2.6,1,r'$(\sin x-x)/x^3$'+'\n差异被放大')
arrow(ax,(2.8,1.3),(3.6,1.3),'减 x');arrow(ax,(6.4,1.3),(7.1,1.3),r'除 $x^3$')
ax.text(5,.15,'要比较三次尺度，原来的一阶信息够用吗？',ha='center');save(fig,'peano')

fig,ax=plt.subplots(figsize=(9,2.5),layout='constrained')
ax.set(xlim=(-.18,.8),ylim=(-.1,1));ax.axhline(0,color='gray',lw=1)
ax.scatter([0,.5],[0,0],color=[BLUE,ORANGE]);ax.set_yticks([]);ax.set_xlabel('x')
ax.text(0,.65,'中心数据\n函数值及每阶导数',ha='center',color=BLUE)
ax.text(.5,.65,'目标点\n函数值是否被决定？',ha='center',color=ORANGE)
ax.annotate('',xy=(.45,.35),xytext=(.05,.35),arrowprops={'arrowstyle':'->','color':INK})
ax.text(.25,.4,'只给中心数据',ha='center');save(fig,'flat')

fig,ax=plt.subplots(figsize=(9,2.5),layout='constrained')
points=np.linspace(0,1,7);ax.scatter(points,np.zeros_like(points),color=BLUE,s=35)
ax.plot([0,1],[0,0],color='gray');ax.axvspan(points[2],points[3],alpha=.14,color=ORANGE)
ax.text(.42,.6,'相邻采样点之间\n仍有连续区间',ha='center',color=ORANGE)
ax.text(.75,-.45,'需要保证所有点的误差',ha='center',color=BLUE)
ax.set(xlim=(-.04,1.04),ylim=(-.7,1),xlabel='工作区间');ax.set_yticks([]);save(fig,'P1')

fig,ax=plt.subplots(figsize=(9,2.5),layout='constrained')
xx=np.linspace(-1,1,300);ax.plot(xx,np.sin(xx),color=BLUE,label='sin x')
ax.plot(xx,xx,color=ORANGE,linestyle='--',label='中心处的切线 x')
ax.axvspan(-1,1,alpha=.06,color=BLUE);ax.scatter([0],[0],color=INK)
ax.set(xlabel='整个工作区间',ylabel='函数值');ax.legend(loc='upper left');save(fig,'P2')

fig,ax=plt.subplots(figsize=(9,2.4));ax.set(xlim=(0,10),ylim=(0,2.4));ax.axis('off')
box(ax,.1,.7,2.5,1,'密文输入\n工作范围受限')
box(ax,3.6,.7,2.7,1,r'$e^t\approx T_n(t)$'+'\n先控制这一小步')
box(ax,7.3,.7,2.5,1,'归一化\n还会传播误差')
arrow(ax,(2.7,1.2),(3.5,1.2));arrow(ax,(6.4,1.2),(7.2,1.2))
ax.text(5,.12,'低次近似、输入范围与最终精度需要一起考虑',ha='center');save(fig,'P3')
print('Generated 9 explanatory PNGs')
