from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Arc, FancyArrowPatch

ROOT=Path(__file__).resolve().parents[1]
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei'],'axes.unicode_minus':False,'font.size':12})
B='#146b82';O='#bd6b24';K='#203b48';G='#bdc9ce'

def new(title):
    fig,ax=plt.subplots(figsize=(8.3,3.3));ax.set_title(title,pad=10)
    ax.set_xlabel('x / m');ax.set_ylabel('y / m');ax.grid(alpha=.15)
    return fig,ax

def chain(ax,a=2,shift=0):
    x=np.linspace(-2,2,300);ax.plot(x,a*(np.cosh(x/a)-1)+shift,c=B,lw=2.4)
    return x

def save(fig,name):
    fig.tight_layout();fig.savefig(ROOT/'图示'/('F7-1-'+name+'.png'),dpi=170,bbox_inches='tight',facecolor='white');plt.close(fig)

def make_all():
    (ROOT/'图示').mkdir(exist_ok=True)
    fig,ax=new('支点相同，局部拉力怎样决定整条曲线')
    x=chain(ax);ax.scatter([-2,2],[2*(np.cosh(1)-1)]*2,c=K,s=40)
    ax.text(0,.5,'任取一段，能否平衡',ha='center');save(fig,'opening')
    fig,ax=new('等距位置上的两项高度，平均值留给实验计算')
    t=np.arange(-2,3)*np.log(2);ax.plot(t,np.exp(t),'o--',c=B,label='正向指数高度');ax.plot(t,np.exp(-t),'s:',c=O,label='反向指数高度')
    ax.set(xlabel='无量纲位置 t',ylabel='无量纲高度');ax.legend(ncol=2);save(fig,'history')
    for name,title in [('approx','固定最低点，比较中央附近的两种候选'),('residual','把检验位置从最低点移到两侧')]:
        fig,ax=new(title);x=np.linspace(-.8,.8,300);ax.plot(x,2*(np.cosh(x/2)-1),c=B,label='指数平均候选')
        ax.plot(x,x*x/4,'--',c=O,label='二次候选');ax.scatter([0],[0],c=K)
        ax.legend();save(fig,name)
    fig,ax=new('截出右半链段 OP，分别追踪水平与竖直外力')
    x=np.linspace(0,2,200);ax.plot(x,2*(np.cosh(x/2)-1),c=B,lw=3)
    py=2*(np.cosh(1)-1);ax.scatter([0,2],[0,py],c=K)
    ax.annotate('O',(0,0),xytext=(-.14,-.22));ax.annotate('P',(2,py),xytext=(1.8,py-.3))
    for start,end,label in [((0,0),(-.75,0),'H'),((2,py),(2.65,py+.65*np.sinh(1)),'T'),((1,.35),(1,-.55),'ws')]:
        ax.add_patch(FancyArrowPatch(start,end,arrowstyle='->',mutation_scale=15,color=O,lw=1.8));ax.text(end[0],end[1]+.08,label,c=O)
    ax.plot([2,2.8],[py,py],':',c=K);ax.add_patch(Arc((2,py),.8,.8,theta1=0,theta2=np.degrees(np.arctan(np.sinh(1)))))
    ax.text(2.44,py+.15,'θ');ax.text(.65,.55,'实际链长 s',c=B)
    ax.set(xlim=(-1,3),ylim=(-.8,2.2),aspect='equal');save(fig,'force')
    fig,ax=new('斜边组成折线，水平边组成投影')
    x=np.linspace(0,2,9);y=x*x/4;ax.plot(x,y,'o-',c=B,label='试验抛物线的折线近似')
    for i in range(8):ax.plot([x[i],x[i+1],x[i+1]],[y[i],y[i],y[i+1]],':',c=O)
    ax.plot([0,2],[0,0],'k--',label='水平距离');ax.text(.95,.05,'Δx');ax.text(1.8,.72,'Δy');ax.set_aspect('equal');ax.legend(loc='upper left');save(fig,'chord')
    fig,ax=new('每步沿旧切线前进，新位置重新计算斜率')
    xx=chain(ax);xs=[0];ys=[0];p=0;h=.5
    for _ in range(4):ys.append(ys[-1]+h*p);xs.append(xs[-1]+h);p+=h*np.sqrt(1+p*p)/2
    ax.plot(xs,ys,'o--',c=O,label='4段向前估计');ax.legend();save(fig,'step')
    fig,ax=new('先列零候选，再检查非零公式的定义区间')
    ax.axhline(0,c=K,ls='--',label='零候选');ax.axvline(-1,c=O,ls=':');ax.axvline(1,c=O,ls=':')
    ax.set(xlim=(-2,2),ylim=(-1.2,1.2),xlabel='x',ylabel='z');ax.text(0,.6,'分母 x²+C 可能为零',ha='center');ax.legend();save(fig,'zero')
    fig,axes=plt.subplots(1,2,figsize=(9,3.2))
    for ax,label in zip(axes,['固定 D、L，改变 w','固定 D、H，改变 w']):
        chain(ax);ax.set_title(label);ax.set(xlabel='x / m',ylabel='y / m');ax.grid(alpha=.15)
        ax.text(0,.6,'w1 → w2',ha='center',c=O)
    save(fig,'conditions')
    fig,ax=new('先有包围区间，再判断保留哪一半')
    xx=np.linspace(.2,1.6,200);ax.plot(xx,np.sinh(xx)/xx,c=B)
    ax.axhline(1.175,c=O,ls='--',label='给定 L/D');ax.axvspan(.5,1.4,alpha=.15)
    ax.set(xlabel='参数 t',ylabel='sinh(t)/t');ax.text(.7,1.35,'根在区间中');ax.legend();save(fig,'bisect')
    fig,ax=new('同一射线保持 y/x，相同初值还需检查沿途规则')
    for slope in [.6,1.2,2.0]:ax.plot([0,2],[0,2*slope],':',c=G)
    ax.scatter([1],[2],c=B);ax.text(1.07,2,'共同初始点 (1,2)');ax.set(xlim=(0,2),ylim=(0,4),xlabel='x',ylabel='y');save(fig,'ratio')
    fig,ax=new('先等待，再上升的候选，接合处仍须验证')
    xx=np.linspace(0,2,300)
    for c,ls in [(0,'--'),(.7,':'),(1.2,'-.')]:ax.plot(xx,np.maximum(xx-c,0)**2/4,ls,c=B,label=f'候选等待长度 {c:g}')
    ax.scatter([0],[0],c=O);ax.set(xlabel='x',ylabel='y');ax.legend();save(fig,'wait')
    for name,title in [('p1a','电缆两端安全，墙上方的整段是否安全'),('p1b','有限检查点之间，还有哪些位置没有检验')]:
        fig,ax=new(title);x=np.linspace(-2,2,300);y=2+2.15*(np.cosh(x/2.15)-np.cosh(2/2.15))
        ax.plot(x,y,c=B);ax.scatter([-2,2],[2,2],c=K)
        top=.8 if name=='p1a' else .9908223213925238
        ax.add_patch(Rectangle((-.2,0),.4,top,color=G))
        if name=='p1a':ax.text(.3,.7,'墙顶与要求净空',c=K)
        if name=='p1b':
            g=np.linspace(-.2,.2,6);ax.scatter(g,2+2.15*(np.cosh(g/2.15)-np.cosh(2/2.15)),c=O)
            ax.set(xlim=(-.3,.3),ylim=(.97,1.06));ax.text(-.25,1.045,'检查点未含 x=0')
        save(fig,name)
    fig,ax=new('矩形障碍与斜边障碍，约束位置可能不同')
    ax.add_patch(Rectangle((-.9,0),.6,.8,color=G));ax.plot([.4,1.4],[.2,1.2],c=O,lw=4)
    ax.set(xlim=(-1.5,1.8),ylim=(0,1.6));ax.text(-.6,1,'矩形',ha='center');ax.text(1,1.4,'斜边',ha='center');save(fig,'p1c')
    fig,ax=new('测量最低点高度，误差会怎样进入参数反求')
    x=np.linspace(-2,2,300);y=2+4*(np.cosh(x/4)-np.cosh(.5));ax.plot(x,y,c=B)
    low=2+4*(1-np.cosh(.5));ax.axhspan(low-.03,low+.03,color=O,alpha=.2)
    ax.plot([0,0],[low,2],'--',c=K);ax.text(.1,1.78,'观测垂度 f');ax.set(ylim=(1.2,2.15));save(fig,'p2a')
    fig,ax=new('共用支点与垂度，比较反求时使用的曲线模型')
    x=np.linspace(-2,2,300);low=2+2*(1-np.cosh(1));ax.plot(x,2+2*(np.cosh(x/2)-np.cosh(1)),c=B,label='精确形状')
    ax.plot(x,low+(2-low)*x*x/4,'--',c=O,label='同垂度二次形状');ax.legend();save(fig,'p2b')
    fig,ax=new('测量与近似分别在哪一步引入偏差')
    ax.axis('off')
    for x,label in [(.12,'真实形状'),(.48,'观测数据'),(.84,'反求拉力')]:
        ax.text(x,.55,label,transform=ax.transAxes,ha='center',bbox={'boxstyle':'round,pad=.5','fc':'#eff5f7','ec':B})
    for x in [.25,.61]:ax.annotate('',xy=(x+.1,.55),xytext=(x,.55),xycoords='axes fraction',arrowprops={'arrowstyle':'->'})
    ax.text(.3,.3,'观测误差',transform=ax.transAxes,ha='center',c=O);ax.text(.67,.3,'模型近似',transform=ax.transAxes,ha='center',c=O);save(fig,'p2c')
    fig,ax=new('同样位移幅度，比较运动周期')
    t=np.linspace(0,5,500)
    ax.plot(t,.05*np.sin(2*np.pi*.2*t),c=B,label='慢变化候选')
    ax.plot(t,.05*np.sin(2*np.pi*1*t),'--',c=O,label='快变化候选')
    ax.set(xlabel='t / s',ylabel='预设位移 / m');ax.legend();save(fig,'p3a')
    fig,ax=new('两种空间起伏叠加，少留一项会漏掉什么')
    u=np.linspace(0,1,400)
    ax.plot(u,np.sin(np.pi*u),c=B,label='缓变模式')
    ax.plot(u,.15*np.sin(5*np.pi*u),'--',c=O,label='细小起伏模式')
    ax.set(xlabel='归一化位置 u',ylabel='形变量 / m');ax.legend();save(fig,'p3b')
    fig,ax=new('降阶保留的形状，仍需与完整对象核对')
    u=np.linspace(0,1,400);ax.plot(u,np.sin(np.pi*u)+.15*np.sin(5*np.pi*u),c=B,label='待表示形状')
    ax.plot(u,np.sin(np.pi*u),'--',c=O,label='少量模式表示');ax.set(xlabel='归一化位置 u',ylabel='形变量 / m');ax.legend();save(fig,'p3c')
    fig,ax=plt.subplots(figsize=(11,2.8));ax.axis('off')
    blocks=[('1638 近似描形','Galileo 两门新科学 [H1]'),('1690 公开征题','伯努利问题 [H2]'),('1691 指数构造','Leibniz 自重柔线 [H3]'),('现代局部平衡','y′=s/a → 二阶方程')]
    for i,(title,body) in enumerate(blocks):
        xx=.125+i*.25;ax.text(xx,.65,title,ha='center',transform=ax.transAxes,color=B,fontsize=12)
        ax.text(xx,.35,body,ha='center',transform=ax.transAxes,fontsize=10)
        if i<3:ax.annotate('',xy=(xx+.17,.5),xytext=(xx+.09,.5),xycoords='axes fraction',arrowprops={'arrowstyle':'->','color':G})
    ax.text(.5,.06,'连线表示本节的教学关联，出处链接见图下注与参考文献',ha='center',transform=ax.transAxes)
    save(fig,'genealogy')

if __name__=='__main__':make_all()
