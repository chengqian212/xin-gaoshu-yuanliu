from pathlib import Path
import math,re
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Arc

ROOT=Path(__file__).resolve().parents[1]
USED=set(re.findall(r'\.\./图示/([^\s)]+\.png)', '\n'.join(p.read_text(encoding='utf8') for p in (ROOT/'源稿').glob('*.md'))))
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei'],'axes.unicode_minus':False,'font.size':14,'axes.spines.top':False,'axes.spines.right':False})
B,O,G='#235a91','#c75a21','#168275'
def save(fig,name):
    if f'F7-2_{name}.png' not in USED:
        plt.close(fig)
        return
    fig.savefig(ROOT/'图示'/f'F7-2_{name}.png',dpi=160,bbox_inches='tight',facecolor='white');plt.close(fig)
def clean(ax):ax.set_aspect('equal');ax.grid(alpha=.15);ax.set(xlabel='x / m',ylabel='向下深度 y / m');ax.invert_yaxis()
def path(ax,r=.3,d=.8):
    X=math.pi/2
    ax.plot([0,X],[0,1],color=B,label='直线')
    ax.plot([0,r*X,X],[0,d,1],'o--',color=O,label='经C的折线')
    ax.text(0,-.07,'A');ax.text(X,1.12,'B');ax.text(r*X+.04,d,'C');clean(ax);ax.legend()

fig,ax=plt.subplots(figsize=(8,3.4),layout='constrained');path(ax);ax.set_title('同一A、B，从静止出发，先比较哪一段用时');save(fig,'path')
fig,ax=plt.subplots(figsize=(8,3.4),layout='constrained');X=math.pi/2
for d in [.25,.8,1.6]:ax.plot([0,.3*X,X],[0,d,1],ls='--',marker='o',label=f'C的深度 {d:g} m')
ax.axvline(.3*X,color='gray',lw=1);clean(ax);ax.legend();ax.set_title('只改变C的深度，端点与水平位置固定');save(fig,'depth')
fig,ax=plt.subplots(figsize=(8,3.4),layout='constrained');q=np.linspace(0,math.pi,301);a=.5;xx=a*(q-np.sin(q));yy=a*(1-np.cos(q));ax.plot(xx,yy,color=O,label='旋轮线');ax.plot(xx,(xx/(math.pi*a))**2,color=B,ls='--',label='同端点幂函数');clean(ax);ax.legend();ax.set_title('端点相同，局部斜率仍有待检验');save(fig,'candidates')
fig,ax=plt.subplots(figsize=(8,3.4),layout='constrained');q=np.linspace(0,math.pi,401);x=.5*(q-np.sin(q));y=.5*(1-np.cos(q));ax.plot(x,y,color=B);index=102;ax.plot(x[:index+1],y[:index+1],lw=5,color=O,label='被截去的一段，示意');ax.scatter([x[index]],[y[index]],color=O);ax.annotate(r'$\theta=\epsilon$',(x[index],y[index]),xytext=(.35,.22),arrowprops=dict(arrowstyle='->'));ax.annotate('A',(0,0),xytext=(-.1,-.03));clean(ax);ax.legend(loc='upper right',fontsize=11);ax.set_title('起点速度趋于0，计时积分怎样处理这一段',fontsize=14);save(fig,'endpoint')

def forcefig(name,horizontal=False):
    fig,ax=plt.subplots(figsize=(8,2.7),layout='constrained');ax.axis('off');ax.set(xlim=(-3,3),ylim=(-1.7,1.7));ax.add_patch(Circle((0,0),.2,color=B))
    if horizontal:
        ax.annotate('',(2,0),(.3,0),arrowprops=dict(arrowstyle='->',lw=3,color=B));ax.text(.8,.3,'正向速度 v')
        ax.annotate('',(-2,0),(-.3,0),arrowprops=dict(arrowstyle='->',lw=3,color=O));ax.text(-2, .3,r'阻力 $m(bv+cv^2)$')
        ax.text(0,-1,'竖直受力平衡，水平推力撤去',ha='center')
    else:
        ax.annotate('',(0,-1.4),(0,-.25),arrowprops=dict(arrowstyle='->',lw=3,color=B));ax.text(.2,-.8,'重力 mg，向下为正')
        ax.annotate('',(0,1.2),(0,.25),arrowprops=dict(arrowstyle='->',lw=3,color=O));ax.text(.2,.7,'阻力 kv，方向向上')
    save(fig,name)
forcefig('force');forcefig('coast',True)
fig,axes=plt.subplots(1,2,figsize=(10,3),layout='constrained');t=np.linspace(0,4,60)
axes[0].plot(t,np.full_like(t,9.8),label='恒定输入');axes[0].plot(t,9.8+2*t,'--',label='逐渐增强');axes[0].set(xlabel='t / s',ylabel='外部加速度 / (m/s²)');axes[0].legend()
axes[1].axis('off');axes[1].text(.05,.7,r'$v^{\prime}+bv=Q(t)$',fontsize=22);axes[1].annotate('乘什么可以合成一个乘积导数',(.1,.45));axes[1].text(.05,.15,r'$\mu v^{\prime}+\mu^{\prime}v=(\mu v)^{\prime}$',fontsize=20);save(fig,'factor')
fig,ax=plt.subplots(figsize=(8,2.8),layout='constrained');ax.axis('off')
for y,V,label in [(.75,19.6,'较高的自身极限'),(.3,9.8,'较低的自身极限')]:
    ax.plot([0,V],[y,y],lw=7,alpha=.25,color=B);ax.scatter([.95*V],[y],color=O,s=70);ax.text(V+.3,y,label);ax.text(.95*V,y+.1,'各自的95%',ha='center')
ax.set(xlim=(-1,29),ylim=(0,1.1));ax.text(0,.02,'目标值不同，比较实际速度与到达自身目标的时间');save(fig,'terminal')
fig,ax=plt.subplots(figsize=(8,3.2),layout='constrained');ts=np.linspace(0,1,150);v=8*np.exp(-.4*ts)/(1+3*(1-np.exp(-.4*ts)));ax.plot(ts,v,color=B);ax.plot([0,.2],[8,8-.2*(.4*8+.15*64)],'o--',color=O,label='按初始斜率走一步');ax.annotate('下一步只用当前斜率',(0.12,6.7),xytext=(.35,7.7),arrowprops=dict(arrowstyle='->'));ax.set(xlabel='t / s',ylabel='v / (m/s)',title='局部直线能近似曲线，步长需要多小');ax.legend();save(fig,'euler')
fig,axes=plt.subplots(1,2,figsize=(10,2.7),layout='constrained')
for ax,sgn in zip(axes,[1,-1]):
    ax.axis('off');ax.set(xlim=(-2.5,2.5),ylim=(-1,1));ax.add_patch(Circle((0,0),.15,color=B));ax.annotate('',(1.7*sgn,.3),(.1*sgn,.3),arrowprops=dict(arrowstyle='->',lw=3,color=B));ax.annotate('',(-1.7*sgn,-.3),(-.1*sgn,-.3),arrowprops=dict(arrowstyle='->',lw=3,color=O));ax.text(0,.75,'正向滑行' if sgn==1 else '反向滑行',ha='center');ax.text(0,-.9,'蓝箭头为速度，橙箭头为阻力',ha='center')
save(fig,'signed')
fig,ax=plt.subplots(figsize=(8,3),layout='constrained');t=np.linspace(0,2,200);v=19.6*(1-np.exp(-.5*t));ax.plot(t,v,color=B);tt=np.linspace(0,2,5);vv=19.6*(1-np.exp(-.5*tt));ax.plot(tt,vv,'o--',color=O);ax.fill_between(tt,vv,alpha=.17,color=O);ax.text(.45,1.1,'梯形面积相加');ax.set(xlabel='t / s',ylabel='v / (m/s)',title='速度曲线下的面积，怎样给出一段位移');save(fig,'area')

def diagram(name,head,labels,sub):
    fig,ax=plt.subplots(figsize=(10,2.8),layout='constrained');ax.axis('off');ax.set(xlim=(0,10),ylim=(0,2.5));ax.text(5,2.25,head,ha='center',fontsize=17)
    positions=np.linspace(.2,7.3,len(labels))
    for i,(pos,label) in enumerate(zip(positions,labels)):
        ax.add_patch(Rectangle((pos,.7),2.45,1.05,fill=False,ec=[B,O,G][i%3],lw=2));ax.text(pos+1.225,1.225,label,ha='center',va='center',fontsize=13)
        if i<len(labels)-1:ax.annotate('',(positions[i+1],1.2),(pos+2.5,1.2),arrowprops=dict(arrowstyle='->',color='gray'))
    ax.text(5,.15,sub,ha='center',fontsize=13);save(fig,name)

diagram('genealogy','从计时问题到运动方程，箭头表示本节的教学连接',
        ['1697 伯努利\n非均匀介质中的光线\n分层计时','旋轮线参数\n候选斜率关系\n整段时间积分','现代初值问题\n积分因子与换元\n降阶与初值'],
        '原典 Op. XXXVII；现代重述见 Liberzon §2.1.4；详细链接在文献表')

# P1 covers and each independent exploration have an object-specific image.
fig,ax=plt.subplots(figsize=(8,3.1),layout='constrained');path(ax);ax.annotate('摩擦与接触力',(0.4,.65),xytext=(.8,.62),fontsize=11,arrowprops=dict(arrowstyle='->',color=G));ax.set_title('形状改变后，沿途损失的能量也可能改变');save(fig,'P1')
fig,ax=plt.subplots(figsize=(8,3),layout='constrained')
for angle in [30,45,60]:
    X=1/math.tan(math.radians(angle));ax.plot([0,X],[0,1],label=f'{angle}°')
clean(ax);ax.legend();ax.set_title('相同落差1 m，沿斜面的重力与摩擦怎样竞争');save(fig,'P1a')
fig,ax=plt.subplots(figsize=(8,3),layout='constrained');s=np.linspace(0,1,100);kap=.35;z=math.pi/3;xx=(np.sin(z)-np.sin(z-kap*s))/kap;yy=(np.cos(z-kap*s)-math.cos(z))/kap;ax.plot(xx,yy,color=B);ix=50;ax.annotate('切线角沿弧长变化',(xx[ix],yy[ix]),xytext=(.25,.2),arrowprops=dict(arrowstyle='->'));clean(ax);ax.set_title('给定同一圆弧，只比较是否保留曲率损失项');save(fig,'P1b')
diagram('P1c','先解运动，再比较轨道',['固定轨道\n求 w(s) 与时间','改变整个轨道\n满足端点与接触条件','比较允许轨道\n需要极小值论证'],'一条轨道上的速度计算，不自动完成对全部轨道的优化')
fig,ax=plt.subplots(figsize=(8,3),layout='constrained');ax.plot([0,1.3,2.3,4],[0,.3,-.2,0],ls='--',color=B)
for x,y in [(1.3,.3),(2.3,-.2)]:ax.add_patch(Rectangle((x-.08,y-.3),.16,.6,fill=False,ec=O,lw=2))
ax.scatter([0,4],[0,0],color=B);ax.annotate('有限推力，转弯要改变方向',(2.3,-.2),xytext=(.5,-.65),arrowprops=dict(arrowstyle='->'));ax.set(xlim=(-.2,4.2),ylim=(-.9,.9),xlabel='水平位置示意',ylabel='高度示意',title='穿过门框的路线，还要能由动力学执行');save(fig,'P2')
diagram('P2a','把候选速度代回动力学',['候选 v(t)\nV 为可调参数','所需 A=v′+bv\n逐时刻检查','允许范围\n0 ≤ A ≤ Amax'],'图中的任务是检查推力上限，尚未选择完整航线')
fig,ax=plt.subplots(figsize=(8,2.6),layout='constrained');ax.plot([0,10],[0,0],color=B,lw=2);ax.scatter([0,10],[0,0],color=B);ax.annotate('到达时可以仍在运动',(10,0),xytext=(5,.5),arrowprops=dict(arrowstyle='->'));ax.set(xlim=(-1,11),ylim=(-.7,.8),xlabel='水平距离 / m',title='目标是到达10 m，暂未要求停住');ax.set_yticks([]);save(fig,'P2b')
diagram('P2c','补入终点和转弯要求',['到达目标位置\n保持正向运动','终点必须停住\n需要怎样制动','三维门框与姿态\n转子推力受限'],'比较缺失的约束，不要求实现三维优化器')
diagram('P3','近似轨迹与有保证的包围',['一组测量范围\nb 的允许取值','运动方程\n全部允许解','计算得到的范围\n还要包含数值误差'],'参数误差与算法误差来自不同的地方')
fig,ax=plt.subplots(figsize=(8,2.6),layout='constrained');ax.plot([.45,.55],[0,0],color=B,lw=7);ax.scatter([.45,.55],[0,0],color=B,s=65)
ax.annotate('哪些运动都必须包括？',(.5,0),xytext=(.475,.38),arrowprops=dict(arrowstyle='->'));ax.set(xlim=(.43,.57),ylim=(-.35,.65),xlabel='允许的阻力参数 b / (1/s)',title='只给参数范围，先判断解的上下边界');ax.set_yticks([]);save(fig,'P3a')
diagram('P3b','网格加密究竟缩小哪份不确定性',['测量给定\nb 在固定区间','算法选择\n8段或80段','分别比较\n运动族宽度与积分界'],'修改分段数时，不偷偷改小参数区间')
fig,axes=plt.subplots(1,2,figsize=(9,2.5),layout='constrained')
for ax in axes:ax.set(xlim=(-1,1),ylim=(-1,1),xlabel='状态分量1',ylabel='状态分量2');ax.grid(alpha=.15)
axes[0].scatter([0],[0],s=60,color=B);axes[0].set_title('单个初始点')
axes[1].add_patch(Rectangle((-.3,-.25),.6,.5,fc=B,alpha=.25));axes[1].set_title('初始集合');save(fig,'P3c')
print('仅保存当前正文与三张前沿卡实际引用的图示。')
