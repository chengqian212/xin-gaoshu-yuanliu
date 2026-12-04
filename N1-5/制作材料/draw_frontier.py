"""Compact, non-revealing diagrams for the three frontier cards."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT=Path(__file__).resolve().parents[1]/'图示'
OUT.mkdir(parents=True,exist_ok=True)
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei'],'axes.unicode_minus':False,'font.size':12})
BLUE='#286599'; GREEN='#43836b'; RED='#b54a44'

def canvas():
    fig,ax=plt.subplots(figsize=(9,1.45),dpi=150)
    ax.set(xlim=(0,10),ylim=(0,1.6));ax.axis('off')
    return fig,ax

def box(ax,x,text,w=2.4):
    ax.add_patch(FancyBboxPatch((x,.4),w,.8,boxstyle='round,pad=0.04',facecolor='#f0f5fa',edgecolor=BLUE))
    ax.text(x+w/2,.8,text,ha='center',va='center',color=BLUE)

def arrow(ax,a,b):
    ax.annotate('',xy=(b,.8),xytext=(a,.8),arrowprops={'arrowstyle':'->','color':BLUE,'lw':1.5})

def save(fig,name):
    fig.tight_layout(pad=.5);fig.savefig(OUT/(name+'.png'),bbox_inches='tight');plt.close(fig)

fig,ax=canvas();box(ax,.1,'起点分差为正');arrow(ax,2.6,3.6);box(ax,3.7,'输入发生扰动 h');arrow(ax,6.2,7.2);box(ax,7.3,'还能保持领先吗？');save(fig,'card1')
fig,ax=canvas();box(ax,.1,'同一起点\nm(0)=1');arrow(ax,2.6,3.7);box(ax,3.8,'k=1 或 k=100');arrow(ax,6.3,7.3);box(ax,7.4,'零点与允许半径？');save(fig,'card1-step1')
fig,ax=canvas();box(ax,.1,'同一模型\nm(h)=1−kh');arrow(ax,2.6,3.7);box(ax,3.8,'变化上界\nL=k 或 L=10k');arrow(ax,6.3,7.3);box(ax,7.4,'比较半径\nr=1/(2L)');save(fig,'card1-step2')
fig,ax=canvas();box(ax,.1,'跳跃的目标函数');arrow(ax,2.6,3.7);box(ax,3.8,'改用连续过渡段');arrow(ax,6.3,7.3);box(ax,7.4,'平均误差\n最大误差');save(fig,'card2')
fig,ax=plt.subplots(figsize=(9,1.65),dpi=150)
x=np.linspace(-.5,.5,801);w=.2
ax.plot(x,np.clip(x/w,-1,1),color=BLUE,label='连续过渡段（示意 w=0.2）')
ax.plot([-.5,0],[-1,-1],'--',color=GREEN);ax.plot([0,.5],[1,1],'--',color=GREEN,label='目标阶跃')
ax.scatter([0],[-1],s=28,facecolors='white',edgecolors=GREEN,zorder=5);ax.scatter([0],[1],s=28,c=GREEN,zorder=5)
ax.set(xlim=(-.5,.5),ylim=(-1.3,1.3),xticks=[-.2,0,.2],xticklabels=['−w','0','w'],yticks=[-1,0,1]);ax.legend(loc='lower right',fontsize=10);ax.grid(alpha=.15);save(fig,'card2-step1')
fig,ax=plt.subplots(figsize=(9,1.4),dpi=150)
ax.plot([-1,-.2,0,.2,1],[0,0,1,0,0],color=RED);ax.fill_between([-.2,0,.2],[0,1,0],color=RED,alpha=.12)
ax.set(xlim=(-1,1),ylim=(0,1.3),xticks=[-1,-.2,0,.2,1],xticklabels=['−1','−w','0','w','1'],yticks=[])
ax.text(-.1,.2,'面积？',ha='center');ax.text(.1,.2,'面积？',ha='center');ax.text(.04,1.02,'高度由第一步核实',color=RED);ax.spines[['top','right','left']].set_visible(False);save(fig,'card2-step2')
fig,ax=canvas();box(ax,.1,'给每个输入规定值');arrow(ax,2.6,3.7);box(ax,3.8,'连续性仍要检查');arrow(ax,6.3,7.3);box(ax,7.4,'定理的前提\n当前是否满足？');save(fig,'card3')
fig,ax=canvas();ax.annotate('',xy=(8.9,.55),xytext=(.8,.55),arrowprops={'arrowstyle':'->','color':BLUE})
# Position the three positive inputs on a common linear axis.
for n,label in [(None,'0'),(3,r'$e^{-3}$'),(2,r'$e^{-2}$'),(1,r'$e^{-1}$')]:
    xloc=1.3+6.3*np.exp(-n)/np.exp(-1) if n is not None else 1.3
    ax.plot([xloc],[.55],'o',color=BLUE);ax.text(xloc,.18,label,ha='center')
ax.text(4.8,1.12,r'输入靠近 $0$，输出 $\ell(e^{-n})$ 怎样变化？',ha='center');save(fig,'card3-step1')
fig,ax=canvas();box(ax,.1,'x=0 或 π/2');arrow(ax,2.6,3.7);box(ax,3.8,'g(x)=sin x');arrow(ax,6.3,7.3);box(ax,7.4,'ℓ(g(x))\n非零条件满足吗？');save(fig,'card3-step2')
