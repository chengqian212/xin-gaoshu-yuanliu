"""从明确对象与参数画问题图，不读取旧版文件或Notebook正文。"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle

ROOT = Path(__file__).resolve().parents[1]
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei'],'axes.unicode_minus':False,
                     'font.size':13,'axes.spines.top':False,'axes.spines.right':False})
B,O,G='#186a8d','#ba5b2d','#527447'

def spring(ax,x=.5,y=.5,length=2,tag='k',mass='m',velocity=None):
    ax.plot([x,x],[y-.35,y+.35],c='#555',lw=3)
    z=np.linspace(x,x+length,150)
    ax.plot(z,y+.12*np.sin(np.linspace(0,12*np.pi,150)),c=B,lw=2)
    ax.add_patch(Rectangle((x+length,y-.25),.6,.5,fc=B,alpha=.8))
    ax.text(x+length/2,y+.35,tag,ha='center');ax.text(x+length+.3,y,mass,ha='center',va='center',color='white')
    if velocity:
        dx,label=velocity
        ax.annotate('',xy=(x+length+.3+dx,y-.48),xytext=(x+length+.3,y-.48),arrowprops={'arrowstyle':'->','color':O,'lw':2})
        ax.text(x+length+.3+dx/2,y-.75,label,ha='center',color=O)

def base(title):
    fig,ax=plt.subplots(figsize=(9,2.8),constrained_layout=True)
    ax.set(xlim=(0,10),ylim=(0,3));ax.axis('off');ax.set_title(title,pad=10)
    return fig,ax

def arrow(ax,a,b,label=''):
    ax.annotate('',xy=b,xytext=a,arrowprops={'arrowstyle':'->','color':'#567','lw':1.8})
    if label:ax.text((a[0]+b[0])/2,(a[1]+b[1])/2+.2,label,ha='center',fontsize=11)

def box(ax,xy,text,w=2.3,h=.7):
    x,y=xy;ax.add_patch(Rectangle((x,y),w,h,ec=B,fc='#edf3f6',lw=1.4));ax.text(x+w/2,y+h/2,text,ha='center',va='center',fontsize=12)

def save(fid,title,kind,labels=()):
    fig,ax=base(title)
    if kind=='loads':
        for i in range(3):
            x=1+2.5*i;end=1.6-.25*i
            yy=np.linspace(2.7,end,150)
            ax.plot(x+.08*np.sin(np.linspace(0,12*np.pi,150)),yy,c=B,lw=2);ax.add_patch(Rectangle((x-.25,end-.15*(i+1)),.5,.15*(i+1),fc=O))
            ax.text(x,2.85,f'{i+1}份载荷',ha='center');ax.text(x,.25,'测量伸长',ha='center')
        ax.axhline(1.85,xmin=.03,xmax=.7,c='#aaa',ls='--',lw=.8)
        ax.text(9,1.5,'放手后\n位置怎样变？',ha='center',va='center')
    elif kind=='spring':
        first = (-.5,'v0=−2 m/s') if fid=='FX06' else None
        second = (-1.5,'v0=−6 m/s') if fid=='FX06' else ((1,'v0=2 m/s') if fid in ['F02','FX03'] else None)
        spring(ax,.4,2,2,labels[0] if labels else 'k',velocity=first)
        spring(ax,5.1,2,2,labels[1] if len(labels)>1 else 'k',velocity=second)
        ax.text(5,.25,labels[2] if len(labels)>2 else '质量相同，比较条件写在题面',ha='center')
    elif kind=='sample':
        ax.axis('on');ax.set(xlim=(0,2.1),ylim=(0,1),xlabel='伸长 x / m',ylabel='载荷 F / N')
        x=np.array([.05,.1,.15]);ax.scatter(x,4*x+2*x**3,c=B,label='小伸长测量，α=2')
        ax.axvline(2,ls='--',c=O);ax.text(1.9,.65,'待预测\nx=2 m',ha='right',color=O)
        ax.legend(loc='upper left');ax.grid(alpha=.2)
    elif kind=='steps':
        box(ax,(.2,1.15),'当前 x、v');box(ax,(3.65,1.15),'由 −4x 算加速度');box(ax,(7.1,1.15),'下一步 x、v')
        arrow(ax,(2.5,1.5),(3.65,1.5),'步长 h');arrow(ax,(5.95,1.5),(7.1,1.5),'更新顺序？')
        ax.text(5,.45,'相同受力规律，比较两种数值操作',ha='center')
    elif kind=='sum':
        spring(ax,.4,2.2,1.7,'位移 x1');spring(ax,5.1,2.2,1.7,'位移 x2')
        ax.text(5,.65,'比较 a(x1+x2) 与 a(x1)+a(x2)',ha='center',fontsize=15)
        ax.text(5,.15,'线性项 −4x；额外项 −αx³',ha='center')
    elif kind=='residual':
        box(ax,(.2,1.2),'候选 x(t)');box(ax,(3.6,1.2),"求 x''+4x");box(ax,(7,1.2),'减去 cos(Ωt)')
        arrow(ax,(2.5,1.55),(3.6,1.55));arrow(ax,(5.9,1.55),(7,1.55))
        ax.text(5,.4,'余弦候选与 t乘正弦候选，谁能使结果恒为0？',ha='center')
    elif kind=='window':
        short,end=(4,24) if fid in ['F05','FX09'] else (16,80)
        ax.axis('on');ax.set(xlim=(0,end),ylim=(-1.1,1.1),xlabel='物理时间 t / s',ylabel='早期位移示意 / m')
        t=np.linspace(0,1.5,100)
        xx=1.25*np.sin(2*t)-2.5/np.sqrt(3.96)*np.exp(-.2*t)*np.sin(np.sqrt(3.96)*t) if fid in ['F05','FX09'] else t*np.sin(2*t)/4
        ax.plot(t,xx,c=B)
        ax.axvspan(0,short,color=B,alpha=.08);ax.axvline(short,c=B,ls='--');ax.axvline(end,c=O,ls='--')
        ax.text(short/2,.75,'短观察窗',ha='center');ax.text(end*.6,.75,'后续运动待计算',ha='center');ax.grid(alpha=.2)
    elif kind=='grid':
        ax.axis('on');ax.set(xlim=(0,4),ylim=(0,1),xlabel='外力角频率 Ω / (rad/s)',ylabel='响应 R 待测')
        xx=np.linspace(0,4,21);ax.scatter(xx,np.full_like(xx,.25),c=B);ax.text(2,.7,'只在这些频率读取数值，峰会落在哪里？',ha='center');ax.set_yticks([])
    elif kind=='feedback':
        box(ax,(.2,1.5),'物体运动 x、v');box(ax,(7,1.5),'受力规律')
        arrow(ax,(2.5,1.85),(7,1.85),'恢复力与阻力');arrow(ax,(7,.85),(2.5,.85),'反馈项随 v 改变')
        ax.text(5,.2,'另一个比较对象是事先规定的 cos(Ωt)',ha='center')
    elif kind=='material':
        for i in range(3):
            x=.4+3.1*i;ax.add_patch(Rectangle((x,.6),2.7,1.8,ec='#777',fc='#edf3f6'))
            ax.add_patch(Circle((x+1.35,1.5),.45,fc=O));ax.text(x+1.35,1.5,'m',ha='center',va='center',color='white')
            ax.text(x+1.35,2.6,'可变弹性层 k',ha='center',fontsize=11)
        ax.text(5,.2,'主体材料中的内部振子，传播与单振子频率不同',ha='center',fontsize=12)
    elif kind=='ratio':
        spring(ax,.4,2,2,'k','m');spring(ax,5.1,2,2,'s·k','m')
        ax.text(2,.55,labels[0] if labels else '原频率100 Hz',ha='center');ax.text(7.4,.55,labels[1] if len(labels)>1 else '目标120 Hz',ha='center')
    elif kind=='transmission':
        box(ax,(.3,1.2),'入射振动');box(ax,(3.6,1.2),'含内部振子的材料');box(ax,(7,1.2),'末端观测')
        arrow(ax,(2.6,1.55),(3.6,1.55));arrow(ax,(5.9,1.55),(7,1.55));ax.text(5,.45,'频率改变后，传输强弱也需要重新测量',ha='center')
    elif kind=='coupled':
        box(ax,(.7,1.35),'源端振子\n电源提供增益',w=2.8,h=1);box(ax,(6.5,1.35),'接收振子\n负载产生损耗',w=2.8,h=1)
        arrow(ax,(3.5,1.85),(6.5,1.85),'耦合随距离变化');ax.text(5,.5,'完整研究包含两个相互作用的系统',ha='center')
    elif kind=='gain':
        ax.axis('on');xx=np.linspace(-3,3,400);ax.plot(xx,.8/(1+xx**2),c=B,label='a(x)，L=1 m');ax.axhline(.4,c=O,ls='--',label='固定阻力系数 c')
        ax.set(xlim=(-3,3),ylim=(0,.9),xlabel='位移 x / m',ylabel='系数 / (N·s/m)');ax.grid(alpha=.2);ax.legend()
    elif kind=='data':
        ax.axis('on');tt=np.linspace(0,3,55);yy=np.exp(-.2*tt)*np.cos(2*tt)
        ax.plot(tt,yy,c=B);ax.scatter(tt[::3],yy[::3]+(0 if fid=='FP3a' else .03*np.sin(35*tt[::3])),c=O,s=15)
        ax.set(xlim=(0,3),ylim=(-1.1,1.1),xlabel='记录时间 / s',ylabel='位移 x / m');ax.grid(alpha=.2)
        ax.text(2,.7,'由记录寻找 p、q',ha='center')
    elif kind=='noise':
        ax.axis('on');xx=np.array([-.04,0,.04]);yy=np.array([.02,-.02,.015])
        ax.scatter(xx,yy,c=O);ax.axhline(0,c=B);ax.vlines(xx,0,yy,color=O)
        ax.set(xlim=(-.06,.06),ylim=(-.05,.05),xlabel='相对时间 / s',ylabel='测量误差 / m');ax.text(0,.035,'相邻读数误差进入二阶差分',ha='center');ax.grid(alpha=.2)
    elif kind=='library':
        box(ax,(.5,1.2),'候选项 x、v');box(ax,(6.2,1.2),'真实力可能含 x³',w=3)
        arrow(ax,(2.8,1.55),(6.2,1.55),'需要新幅度的数据检验')
    elif kind=='genealogy':
        plt.close(fig);fig,ax=plt.subplots(figsize=(10,4.4),constrained_layout=True);ax.set(xlim=(0,10),ylim=(0,4));ax.axis('off')
        ax.set_title('问题、尝试、文献与现代形式')
        rows=[('拉开需要多大力','逐次悬重比较','1678 Hooke\nDe Potentia Restitutiva [1]','F = kx'),
              ('放手后如何变化','恢复力配合初值','现代教学推导\n本节受力假设','mx\'\' + cx\' + kx = F(t)'),
              ('增长来自哪种力','比较外力与反馈','1940 Tacoma事件\nWSDOT调查史料 [2]','反馈可改变有效阻尼')]
        for j,row in enumerate(rows):
            yy=3.1-1.1*j
            for i,txt in enumerate(row):box(ax,(.1+2.5*i,yy),txt,2.25,.75)
            for i in range(3):arrow(ax,(2.35+2.5*i,yy+.375),(2.6+2.5*i,yy+.375))
        ax.text(5,.1,'箭头表示本节教学连接，不表示已经证实的直接历史传承',ha='center',fontsize=11)
    fig.savefig(ROOT/'图示'/f'{fid}.png',dpi=155,bbox_inches='tight',facecolor='white');plt.close(fig)

specs=[('F00','从胡克悬重比较走向放手后的运动','loads',()),
('F01','相同比例在更大伸长处还成立吗','loads',()),
('F02','相同弹簧，不同初始位置与速度','spring',('k','同一个 k','初始状态决定哪一种变化？')),
('F03','引入阻力后仍需匹配两个初值','spring',('恢复力 −kx','再加阻力 −cv','质量、刚度、初值相同，改变阻力系数')),
('F04','外力节拍与系统固有节拍','spring',('固有角频率 ω0','外力角频率 Ω','外力给定以后，能否继续使用余弦候选？')),
('F05','启动过程与等待之后的运动','window',()),('F06','大桥问题中的运动与气动力反馈','feedback',()),
('FX01','用小伸长数据预测更远处','sample',()),('FX02','先更新谁，会改变数值轨迹吗','steps',()),
('FX03','初始速度与刚度分开改变','spring',('k=4 N/m','k=4或9 N/m','先保持刚度，改变初始速度')),
('FX04','相加以前，检查受力的加法关系','sum',()),
('FX05','同一出发状态，比较阻尼2和3','spring',('β=2 /s','β=3 /s','x0=1 m，v0=0，观察时刻另行改变')),
('FX06','有向中心的初速度，还会经过0吗','spring',('β=3 /s','同一个 β','v0分别取 −2、−6 m/s')),
('FX07','残差检验候选函数的适用性','residual',()),('FX08','短窗里的相像能延续多久','window',()),
('FX09','在4秒与24秒观察同一系统','window',()),('FX10','网格点之间是否漏掉响应峰','grid',()),('FX11','增长运动的两种供能方式','feedback',()),
('F_genealogy','谱系与教学连接','genealogy',()),
('FP1','把可调内部振子放进主体材料','material',()),('FP1a','频率比与刚度倍数的关系','ratio',()),
('FP1b','复用正文的两种刚度比较','ratio',('k=4 N/m','k=5.76 N/m')),
('FP1c','单振子频率与整段材料的传输','transmission',()),
('FP2','增益与损耗分处两个耦合系统','coupled',()),('FP2a','常量增益是否限制振幅','feedback',()),
('FP2b','位移增大时，供能系数怎样变','gain',()),('FP2c','从一个振子走向两个相互作用的电路','coupled',()),
('FP3','由曲线反向寻找受力关系','data',()),('FP3a','已知模型产生理想记录','data',()),
('FP3b','测量误差怎样进入差分计算','noise',()),('FP3c','函数库少一项会怎样','library',())]
for spec in specs: save(*spec)
print(f'生成 {len(specs)} 张PNG')
