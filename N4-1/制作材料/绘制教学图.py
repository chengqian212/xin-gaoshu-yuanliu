from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch

ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/'图示';OUT.mkdir(exist_ok=True)
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei','DejaVu Sans'],
                     'axes.unicode_minus':False,'font.size':12})
BLUE='#176594';ORANGE='#b4660d';GRAY='#718696';PURPLE='#9a4987'

def save(fig,name):
    fig.savefig(OUT/('F4-1-'+name+'.png'),dpi=160,bbox_inches='tight',facecolor='white')
    plt.close(fig)

def board(title,size=(10,2.8)):
    fig,ax=plt.subplots(figsize=size,constrained_layout=True)
    ax.set(xlim=(0,10),ylim=(0,3));ax.axis('off')
    fig.suptitle(title,fontsize=17)
    return fig,ax

def box(ax,xx,yy,w,h,text,color=BLUE):
    ax.add_patch(FancyBboxPatch((xx,yy),w,h,boxstyle='round,pad=.08',ec=color,fc='#f4f8fb',lw=1.5))
    ax.text(xx+w/2,yy+h/2,text,ha='center',va='center',fontsize=13,color='#172f43')

def arrow(ax,start,end,text=None):
    ax.add_patch(FancyArrowPatch(start,end,arrowstyle='->',mutation_scale=16,color=GRAY,lw=1.6))
    if text:ax.text((start[0]+end[0])/2,(start[1]+end[1])/2+.18,text,ha='center',va='bottom')

fig,ax=board('同一段速度记录，怎样找回位置？')
ax.plot([.7,9.2],[1,1],c=GRAY,lw=3)
for xpos,label in [(1,'0米'),(3,'4米'),(8.6,'终点？')]:
    ax.plot(xpos,1,'o',color=BLUE if xpos<8 else ORANGE,ms=8)
    ax.text(xpos,.65,label,ha='center')
ax.add_patch(Rectangle((2.75,1.07),.5,.24,facecolor=BLUE))
arrow(ax,(3.6,1.5),(7.4,1.5),'v(t)=2t+1　　0≤t≤3秒')
ax.text(5,2.45,'起点已知，途中每一时刻的速度也已知',ha='center')
save(fig,'opening')

fig,ax=board('增量记录完整，起始数值缺失')
for j in range(4):
    box(ax,.6+2.4*j,1.2,1.25,.8,'?' if j==0 else f'第{j}项')
for j,inc in enumerate([1,3,5]):arrow(ax,(1.95+2.4*j,1.6),(2.9+2.4*j,1.6),f'+{inc}')
ax.text(5,.4,'换一个起点，这份变化记录还能沿用吗？',ha='center')
save(fig,'history')

xx=np.linspace(0,2,300)
fig,axs=plt.subplots(1,2,figsize=(9,2.8),constrained_layout=True)
axs[0].plot(xx,xx**2,c=BLUE,label=r'要求的变化率 $x^2$')
axs[1].plot(xx,xx**3,c=ORANGE,label=r'甲 $x^3$')
axs[1].plot(xx,xx**3/3,c=BLUE,label=r'乙 $x^3/3$')
for ax in axs:ax.set_xlabel('x');ax.grid(alpha=.2);ax.legend()
axs[0].set_title('给出变化率');axs[1].set_title('选择变化之前的函数')
save(fig,'symbol')

fig,ax=board('速度记录相同，出发刻度不同')
for y,label,start in [(2.1,'甲',1),(1,'乙',3)]:
    ax.plot([.7,9.3],[y,y],c='#ccd8e0',lw=3)
    ax.scatter(start,y,s=85,color=BLUE)
    ax.text(.2,y,label,va='center')
    ax.text(start,y-.3,'0米' if label=='甲' else '4米',ha='center')
    arrow(ax,(start+.3,y+.12),(7,y+.12),'v(t)=2t+1')
    ax.text(8.6,y,'位置？',ha='center',va='center',color=ORANGE)
save(fig,'primitive')

xx=np.linspace(-1.5,1.5,300)
fig,axs=plt.subplots(1,3,figsize=(10,2.6),constrained_layout=True)
axs[0].plot(xx,xx**2,c=BLUE);axs[0].set_title(r'$f(x)=x^2$')
axs[1].plot(xx,np.cos(xx),c=ORANGE);axs[1].set_title(r'$g(x)=\cos x$')
axs[2].axis('off');axs[2].text(.5,.62,r'$3f(x)+2g(x)$',ha='center',fontsize=18)
axs[2].text(.5,.25,'原函数怎样组合？',ha='center',fontsize=14)
for ax in axs[:2]:ax.set_xlabel('x');ax.grid(alpha=.2)
save(fig,'rules')

fig,ax=board('复合函数有两层变化')
box(ax,.3,1,1.4,1,'x')
box(ax,3.4,1,2.1,1,r'$u=ax^2$')
box(ax,7.1,1,2.4,1,r'$\sin u$')
arrow(ax,(1.9,1.5),(3.2,1.5),'内层变化')
arrow(ax,(5.7,1.5),(6.9,1.5),'外层变化')
ax.text(5,.3,'反求时，怎样补偿两层变化率？',ha='center')
save(fig,'substitution')

theta=np.linspace(-np.pi/2,3*np.pi/2,700)
fig,ax=plt.subplots(figsize=(9,2.7),constrained_layout=True)
ax.plot(theta,np.sin(theta),c=GRAY)
first=theta<=np.pi/2
ax.plot(theta[first],np.sin(theta[first]),c=BLUE,lw=3,label='第一分支，正弦递增')
ax.plot(theta[~first],np.sin(theta[~first]),c=ORANGE,lw=3,label='第二分支，正弦递减')
ax.axhline(.5,c=PURPLE,ls='--',label='同一个x=1/2')
for t in [np.pi/6,5*np.pi/6]:ax.plot(t,.5,'o',c=PURPLE)
ax.set_xticks([-np.pi/2,0,np.pi/2,np.pi,3*np.pi/2],['−π/2','0','π/2','π','3π/2'])
ax.set(xlabel='θ，单位为弧度',ylabel='x=sin θ',ylim=(-1.15,1.3))
ax.legend(loc='lower center',ncol=3,fontsize=10);ax.grid(alpha=.2)
save(fig,'branches')

fig,axs=plt.subplots(1,2,figsize=(9,3),constrained_layout=True)
ax=axs[0]
u,v,du,dv=2,2.2,.5,.45
for xy,w,h,c in [((0,0),u,v,'#c5d2dc'),((u,0),du,v,'#e69f00'),((0,v),u,dv,'#56b4e9'),((u,v),du,dv,'#bd7cad')]:
    ax.add_patch(Rectangle(xy,w,h,fc=c,ec='white'))
ax.text(1,1.1,'原矩形',ha='center');ax.text(2.25,2.43,'?',ha='center',fontsize=19,color='white')
ax.text(1,-.25,'u',ha='center');ax.text(-.2,1.1,'v',va='center');ax.text(2.25,-.25,'Δu',ha='center')
ax.text(-.25,2.43,'Δv',va='center')
ax.set(xlim=(-.5,2.9),ylim=(-.5,3));ax.set_aspect('equal');ax.axis('off')
axs[1].axis('off');axs[1].text(.05,.78,'两条边带相加',fontsize=17,color=BLUE)
axs[1].text(.05,.51,'还要算角落吗？',fontsize=17,color=PURPLE)
axs[1].text(.05,.22,'长度标记为示意\n面积关系由边长相乘给出',fontsize=12,color=GRAY)
save(fig,'parts')

fig,ax=plt.subplots(figsize=(9,2.6),constrained_layout=True)
ax.set(xlim=(-.05,1.05),ylim=(-1,1),xlabel='x',ylabel='导数残差')
ax.axhline(0,c='#c6d4df');ax.scatter([0,.5,1],[0,0,0],c=BLUE,s=60,zorder=3)
for z in [0,.5,1]:ax.text(z,.15,'检查值为0',ha='center',fontsize=11)
ax.text(.25,.65,'点间？',ha='center',fontsize=18,color=ORANGE)
ax.text(.75,-.65,'点间？',ha='center',fontsize=18,color=ORANGE)
ax.set_yticks([0]);ax.grid(axis='x',alpha=.2)
save(fig,'check')

fig,ax=board('同一个反求问题的两种造题方向')
box(ax,.3,1.4,2.3,.8,'先选 F')
box(ax,6.6,1.4,2.9,.8,'得到 f=F′')
arrow(ax,(2.8,1.8),(6.4,1.8),'求导产生一对样本')
box(ax,.3,.15,2.3,.8,r'已知 $\int xe^x$')
box(ax,6.6,.15,2.9,.8,r'新题 $\int x^2e^x$')
arrow(ax,(2.8,.55),(6.4,.55),'用分部公式接下一题')
save(fig,'P1')

fig,axs=plt.subplots(2,1,figsize=(9,2.6),constrained_layout=True)
for ax,lo,hi,label in [(axs[0],-1,1,r'残差范围一，单位 $10^{-12}$'),(axs[1],1,2,r'残差范围二，单位 $10^{-6}$')]:
    ax.axhline(0,c='#cbd8e2');ax.plot([lo,hi],[0,0],c=BLUE,lw=9,solid_capstyle='round');ax.plot(0,0,'o',c=ORANGE,ms=9)
    ax.set(xlim=(-1.5,2.5),ylim=(-.5,.8));ax.set_yticks([]);ax.set_title(label,fontsize=12)
save(fig,'P2')

xx=np.linspace(-1.5,1.5,400)
fig,ax=plt.subplots(figsize=(9,2.6),constrained_layout=True)
ax.plot(xx,2*xx*np.exp(-xx**2),label=r'$2xe^{-x^2}$',c=BLUE)
ax.plot(xx,np.exp(-xx**2),label=r'$e^{-x^2}$',c=ORANGE)
ax.axhline(0,c='#cbd8e2');ax.set(xlabel='x',ylabel='被积函数的值')
ax.grid(alpha=.2);ax.legend();ax.set_title('只差一个因子，反求的难度会怎样改变？')
save(fig,'P3')

fig,ax=board('求和笔记与现代原函数',size=(10,3.4))
box(ax,.2,1.65,2.5,.75,'原问题\n恢复变化前的量')
box(ax,3.55,1.65,2.7,.75,'有限尝试\n差分与求和')
box(ax,7.1,1.5,2.6,1.05,'1675年10月29日\n莱布尼茨求和笔记\n长S与幂函数')
arrow(ax,(2.9,2),(3.35,2));arrow(ax,(6.45,2),(6.9,2))
box(ax,3.2,.25,3.7,.8,'现代定义\nF′=f，原函数族F+C')
arrow(ax,(8.2,1.3),(6.2,1.1))
ax.text(.1,-.05,'Child英译本1920，The Early Mathematical Manuscripts of Leibniz，印刷页80至81\n原文链接见图下注释，现代定义为今天的重述。',fontsize=9,color=GRAY,va='top')
save(fig,'genealogy')
print('已生成13张教学PNG')
