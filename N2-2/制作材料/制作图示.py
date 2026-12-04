from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'图示'; OUT.mkdir(exist_ok=True)
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei'],'axes.unicode_minus':False,'font.size':13})

def canvas(w=9,h=2.3):
    fig,ax=plt.subplots(figsize=(w,h),dpi=150)
    ax.set(xlim=(0,10),ylim=(0,3));ax.axis('off')
    return fig,ax

def box(ax,x,y,w,h,text,color='#edf3fa',fontsize=14):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.08',fc=color,ec='#7293af'))
    ax.text(x+w/2,y+h/2,text,ha='center',va='center',fontsize=fontsize)

def arrow(ax,a,b):ax.annotate('',xy=b,xytext=a,arrowprops={'arrowstyle':'->','lw':1.5,'color':'#537b9c'})
def save(fig,name):fig.savefig(OUT/(name+'.png'),bbox_inches='tight',facecolor='white');plt.close(fig)

fig,ax=canvas()
box(ax,.2,.9,2.6,1.25,r'$y=(2x+1)^3$'+'\n整个式子重新展开？')
arrow(ax,(3,1.5),(3.8,1.5))
box(ax,4,.9,2,1.25,r'$u=2x+1$'+'\n先保留一层关系')
arrow(ax,(6.2,1.5),(7,1.5))
box(ax,7.2,.9,2.5,1.25,r'$y=u^3$'+'\n已有计算能复用吗？')
save(fig,'开场')

fig,axes=plt.subplots(1,2,figsize=(9,2.9),dpi=150)
xs=np.linspace(2.4,3.6,200);t=np.linspace(.7,1.3,100)
axes[0].plot(xs,xs**3);axes[0].scatter([3],[27],color='#bd6544')
axes[0].annotate('同一个点 (3,27)',(3,27),xytext=(2.45,39),arrowprops={'arrowstyle':'->'})
axes[0].set(xlabel='横坐标 x',ylabel='纵坐标 y',title='同一条曲线 y=x³')
axes[1].plot(t,2*t+1,label='甲  x=2t+1');axes[1].plot(t,t+2,'--',label='乙  x=t+2')
axes[1].scatter([1],[3],color='#bd6544');axes[1].set(xlabel='时间 t',ylabel='横坐标 x',title='不同走法');axes[1].legend()
fig.tight_layout();save(fig,'流数')

fig,ax=plt.subplots(figsize=(8,2.9),dpi=150)
for x,y,w,h,c,label in [(0,0,2,1,'#aac8e0','原面积 uv'),(2,0,.5,1,'#9bcfa9','vΔu'),
                       (0,1,2,.6,'#edd492','uΔv'),(2,1,.5,.6,'#eaa19b','角块')]:
    ax.add_patch(Rectangle((x,y),w,h,fc=c,ec='white',lw=2));ax.text(x+w/2,y+h/2,label,ha='center',va='center',fontsize=12)
ax.text(1,-.15,'u',ha='center');ax.text(2.25,-.15,'Δu',ha='center');ax.text(-.12,.5,'v',ha='right');ax.text(-.12,1.3,'Δv',ha='right')
ax.text(3,1.2,'两边同时改变\n哪些区域参与面积变化？',va='center')
ax.text(3,.3,'图中只画正增量\n负增量稍后用代数判断',fontsize=11)
ax.set(xlim=(-.5,6),ylim=(-.4,1.9),aspect='equal');ax.axis('off');save(fig,'乘积')

fig,ax=canvas()
box(ax,.3,.8,3.3,1.4,r'$r(x)=\frac{x^2-1}{x-1}$'+'\n原式')
arrow(ax,(3.8,1.5),(5.7,1.5));ax.text(4.75,2.1,'约分',ha='center')
box(ax,5.9,.8,3.5,1.4,r'$s(x)=x+1$'+'\n化简后的式子')
ax.text(5,.15,'在 x=1 处，两者都能直接求导吗？',ha='center',fontsize=13)
save(fig,'规则')

fig,ax=canvas()
box(ax,.2,.9,1.6,1.2,'输入 x');arrow(ax,(2,1.5),(3,1.5))
box(ax,3.2,.9,3,1.2,'中间量 u=2x+1');arrow(ax,(6.4,1.5),(7.4,1.5))
box(ax,7.6,.9,2.2,1.2,'输出 y=u³')
ax.text(2.6,2.5,'u 对 x 怎样变化？',ha='center',fontsize=12)
ax.text(7.1,.25,'y 对 u 怎样变化？',ha='center',fontsize=12);save(fig,'链式')

fig,ax=canvas()
box(ax,.2,.9,2.4,1.25,'位置 s(t)\n单位 m');arrow(ax,(2.8,1.5),(3.6,1.5))
box(ax,3.8,.9,2.4,1.25,'速度 ds/dt\n单位 m/s');arrow(ax,(6.4,1.5),(7.2,1.5))
box(ax,7.4,.9,2.4,1.25,'加速度 d²s/dt²\n单位 m/s²')
ax.text(5,.2,'每次都对时间求导；换成另一个自变量会怎样？',ha='center',fontsize=12);save(fig,'二阶')

fig,ax=canvas(10,3)
box(ax,.2,1.6,2.5,1,'1671 牛顿\nMethodus fluxionum',fontsize=12)
box(ax,.2,.2,2.5,1,'1684 莱布尼茨\nNova methodus',fontsize=12)
box(ax,3.7,.9,2.6,1.2,'1816 拉克鲁瓦英译本\n译书、注释与考试',fontsize=12)
box(ax,7.3,.9,2.5,1.2,'2008 反向AD框架\nPearlmutter / Siskind',fontsize=12)
arrow(ax,(2.9,2),(3.5,1.7));arrow(ax,(2.9,.7),(3.5,1.2));arrow(ax,(6.5,1.5),(7.1,1.5))
ax.text(5,2.95,'问题 → 计算规则 → 学习传播 → 程序逐步求导',ha='center',fontsize=13)
ax.text(6.2,.1,'箭头表示本节的问题连接，文献链接见参考文献与P1。',ha='center',fontsize=10)
save(fig,'文献谱系')

fig,ax=canvas()
box(ax,.2,1.65,1.7,.9,'输入 x');box(ax,.2,.25,1.7,.9,'输入 b')
box(ax,3.8,.9,2.4,1.2,'u=ax+b\na 固定');box(ax,7.6,.9,2.1,1.2,'y=u³')
arrow(ax,(2.1,2),(3.6,1.65));arrow(ax,(2.1,.7),(3.6,1.35));arrow(ax,(6.4,1.5),(7.4,1.5))
ax.text(5,2.65,'同一中间结果，对不同输入分别求导',ha='center',fontsize=13);save(fig,'前沿P1')

fig,ax=canvas()
box(ax,.2,.9,2.4,1.2,'求值 y(t)\n误差不超过 δ')
box(ax,3.6,.9,2.6,1.2,'求值 y(t+h)\n误差不超过 δ')
arrow(ax,(6.4,1.5),(7.1,1.5));box(ax,7.3,.9,2.4,1.2,'两值相减，再除以 h')
ax.text(5,.2,'h 变小，原有求值误差会怎样传入差商？',ha='center',fontsize=12);save(fig,'前沿P2')

fig,axes=plt.subplots(1,2,figsize=(8,2.6),dpi=150)
xs=np.linspace(-1,1,150)
for ax,ys,label in [(axes[0],np.maximum(xs,0),'r(x)=max(x,0)'),(axes[1],np.maximum(-xs,0),'r(-x)=max(-x,0)')]:
    ax.plot(xs,ys,lw=2);ax.axhline(0,color='grey',lw=.5);ax.axvline(0,color='grey',lw=.5)
    ax.set(xlabel='x',title=label,ylim=(-.1,1.1))
fig.suptitle('两幅图在零点都有尖角，相减后的函数呢？',fontsize=12)
fig.tight_layout();save(fig,'前沿P3')
print('10 PNG images written')
