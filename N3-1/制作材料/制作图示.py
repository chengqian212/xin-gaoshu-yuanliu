from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch,Rectangle
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'图示'
OUT.mkdir(exist_ok=True)
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei','SimHei','DejaVu Sans'],
                     'axes.unicode_minus':False,'font.size':12,'figure.facecolor':'white'})
blue,orange,ink='#137F8E','#BC721D','#253F4D'
def save(fig,name):
    fig.savefig(OUT/name,dpi=180,bbox_inches='tight');plt.close(fig)
def canvas(title):
    fig,ax=plt.subplots(figsize=(9,2.6),constrained_layout=True)
    ax.set(xlim=(0,10),ylim=(0,3));ax.axis('off');ax.set_title(title,loc='left',weight='bold',pad=14)
    return fig,ax
def arrow(ax,a,b):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle='->',mutation_scale=14,color=ink,lw=1.3))

fig,ax=canvas('只有两处记录，途中发生了什么？')
for x,text in [(1,'驶入\n0 min，0 km'),(9,'驶出\n5 min，10 km')]:
    ax.plot([x,x],[1,2.2],color=blue,lw=3);ax.text(x,0.55,text,ha='center',va='center')
ax.plot([1,9],[1.5,1.5],color='gray',ls='--');ax.text(5,2,'10 km 单向路段',ha='center')
ax.text(5,0.7,'中途的位置 s(t) 与速度尚未记录',ha='center',color=ink)
save(fig,'F3-1开场.png')

fig,ax=plt.subplots(1,2,figsize=(9,2.8),constrained_layout=True)
x=np.linspace(0.8,3.2,500);p=(x-1)*(x-2)*(x-3)
ax[0].plot(x,p,color=blue);ax[0].axhline(0,color='gray',lw=0.7)
ax[0].scatter([1,2,3],[0,0,0],color=orange,zorder=4)
ax[0].set(xlabel='x',ylabel='P(x)',title='已知三次多项式的根')
ax[1].set(xlim=(0.8,3.2),ylim=(-1,1),xlabel='x',title='降次后的根在哪里？')
ax[1].axhline(0,color='gray',lw=0.7)
for lo,hi in [(1,2),(2,3)]:ax[1].axvspan(lo,hi,color=blue,alpha=0.08)
ax[1].text(1.5,0.3,'斜率为零？',ha='center');ax[1].text(2.5,0.3,'斜率为零？',ha='center')
for a in ax:a.grid(alpha=0.15)
save(fig,'F3-1根.png')

fig,ax=canvas('实际车与匀速参照车，起终点相同')
for y,color,label in [(2,blue,'实际车'),(1,orange,'参照车')]:
    arrow(ax,(1,y),(9,y));ax.text(0.1,y,label,va='center',color=color)
    ax.scatter([1,9],[y,y],color=color,zorder=4)
    ax.text(1,y+0.2,'同时出发',ha='center');ax.text(9,y+0.2,'同时到达',ha='center')
ax.text(5,2.3,'中途允许快慢变化',ha='center',color=blue)
ax.text(5,1.3,'始终以 2 km/min 前进',ha='center',color=orange)
ax.text(5,0.25,'同一时刻的位置差，是否曾暂时不变？',ha='center')
save(fig,'F3-1两车.png')

fig,ax=plt.subplots(figsize=(8.5,2.8),constrained_layout=True)
ax.set(xlim=(-1.2,1.2),ylim=(-0.5,1.6),xlabel='x',ylabel='f(x)',title='两端等高，内部怎样连接才能检验条件？')
ax.scatter([-1,1],[1,1],color=blue,s=50);ax.axhline(1,color='gray',ls=':',lw=1)
ax.axvspan(-0.95,0.95,color=blue,alpha=0.06)
ax.text(0,0.35,'请自己画出连续的连接\n题面允许有转角',ha='center',linespacing=1.7)
ax.text(-1,1.16,'(-1,1)',ha='center');ax.text(1,1.16,'(1,1)',ha='center')
save(fig,'F3-1条件.png')

fig,ax=plt.subplots(1,2,figsize=(9,2.8),constrained_layout=True)
t=np.linspace(1,2,300)
ax[0].plot(t,t*t,label='F(t)=t²',color=blue);ax[0].plot(t,t**3,label='f(t)=t³',color=orange)
ax[0].set(xlabel='t (s)',ylabel='长度 (m)',title='两条记录共享时间');ax[0].legend()
ax[1].plot(t*t,t**3,color=blue);ax[1].plot([1,4],[1,8],'--',color=orange)
ax[1].scatter([1,4],[1,8],color=ink)
ax[1].set(xlabel='F(t) (m)',ylabel='f(t) (m)',title='同一个t生成横、纵坐标')
for a in ax:a.grid(alpha=0.2)
save(fig,'F3-1共同点.png')

fig,ax=plt.subplots(1,2,figsize=(9,2.8),constrained_layout=True)
ax[0].axhspan(1,3,color=blue,alpha=0.12)
ax[0].axhline(1,color=blue,ls='--');ax[0].axhline(3,color=blue,ls='--')
ax[0].text(2.5,2,'实际速度曲线未知\n但每一点都在此范围内',ha='center',va='center',linespacing=1.7)
ax[0].set(xlim=(0,5),ylim=(0,4),xlabel='t (min)',ylabel='速度 (km/min)',title='已知每一刻的速度范围')
ax[1].scatter([0],[0],color=blue,zorder=4)
ax[1].scatter([5],[20],facecolors='white',edgecolors=orange,s=65,zorder=4)
ax[1].annotate('5 min后能到20 km吗？',(5,20),xytext=(1.1,14),arrowprops={'arrowstyle':'->','color':orange})
ax[1].set(xlim=(-0.2,5.5),ylim=(-1,23),xlabel='t (min)',ylabel='位置 (km)',title='待判断的整体变化')
for a in ax:a.grid(alpha=0.15)
save(fig,'F3-1变化界.png')

fig,ax=plt.subplots(figsize=(8,2.8),constrained_layout=True)
x=np.linspace(1.32,1.48,400);ax.plot(x,x*x-2,color=blue);ax.axhline(0,color='gray',lw=0.8)
ax.scatter([1.4],[1.4**2-2],color=orange,zorder=4)
ax.plot([1.4,1.4],[0,1.4**2-2],':',color=orange)
ax.axvspan(1.38,1.44,color=blue,alpha=0.07)
ax.annotate('残差是纵向偏离',(1.4,-0.035),xytext=(1.325,-0.15),arrowprops={'arrowstyle':'->'})
ax.set(xlabel='x',ylabel='q(x)',title='小残差能否给出可靠的根位置范围？');ax.grid(alpha=0.15)
save(fig,'F3-1P1.png')

fig,ax=canvas('两次位置测量，读数各有误差')
for x,tag in [(2,'s(t) ± ε'),(8,'s(t+h) ± ε')]:
    ax.plot([x,x],[0.8,2],color=blue,lw=2);ax.text(x,2.25,tag,ha='center')
    ax.add_patch(Rectangle((x-0.25,1.05),0.5,0.7,color=orange,alpha=0.3))
arrow(ax,(2.4,0.9),(7.6,0.9));ax.text(5,0.5,'时间间隔 h 缩短，位置读数的误差幅度保持不变',ha='center')
ax.text(5,1.65,'作差后还要除以 h',ha='center')
save(fig,'F3-1P2.png')

fig,ax=plt.subplots(figsize=(8,2.8),constrained_layout=True)
ax.set(xlim=(-0.1,1.5),ylim=(-0.1,1.5),xlabel='输入',ylabel='输出',title='给输入一个小变化，能否约束所有可能的输出？')
ax.add_patch(Rectangle((0.5,0.2),0.6,1,color=blue,alpha=0.08))
ax.scatter([0.5],[0.7],color=blue);ax.text(0.15,0.8,'已知输出 f(x)')
ax.plot([0.5,1.1],[0.1,0.1],color=orange,lw=2);ax.text(0.8,0.17,'输入变化范围',ha='center')
ax.text(1.12,0.95,'输出变化\n需要多大上界？',ha='left');ax.grid(alpha=0.15)
save(fig,'F3-1P3.png')
