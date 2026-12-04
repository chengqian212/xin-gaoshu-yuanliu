"""Original mathematical diagrams for seven sections and three frontier cards."""
from pathlib import Path
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Wedge, FancyBboxPatch

root=Path(__file__).resolve().parent.parent
out=root/'图示';out.mkdir(exist_ok=True)
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei','SimHei','DejaVu Sans'],
                     'axes.unicode_minus':False,'font.size':12})
blue='#246786';teal='#25857d';orange='#cc7e2c';purple='#8a65a5'

def save(fig,name):
    fig.savefig(out/(name+'.png'),dpi=180,bbox_inches='tight',facecolor='white')
    plt.close(fig)

def boxes(name,title,labels,footer=None):
    fig,ax=plt.subplots(figsize=(9,2.65));ax.set(xlim=(0,10),ylim=(0,3));ax.axis('off')
    ax.text(5,2.8,title,ha='center',va='center',fontsize=15,color=blue)
    count=len(labels);width=8.9/count-.3
    for j,label in enumerate(labels):
        x=.55+j*(9/count)
        ax.add_patch(FancyBboxPatch((x,.85),width,1.15,boxstyle='round,pad=.1',
                                   facecolor='#eef5f8',edgecolor=blue,lw=1.3))
        ax.text(x+width/2,1.43,label,ha='center',va='center',linespacing=1.65,fontsize=12)
        if j<count-1:
            ax.annotate('',xy=(x+9/count-.18,1.43),xytext=(x+width+.13,1.43),
                        arrowprops={'arrowstyle':'->','color':orange,'lw':1.8})
    if footer:ax.text(5,.25,footer,ha='center',va='center',fontsize=11,color='#48606d')
    save(fig,name)

fig,ax=plt.subplots(figsize=(9,3.2),layout='constrained')
for n,color in [(1,blue),(2,teal),(4,orange)]:
    t=np.arange(n+1)/n;y=(1+1/n)**np.arange(n+1)
    ax.step(t,y,where='post',marker='o',color=color,label=f'结息 {n} 次，每段利率 1/{n}')
ax.set(xlabel='时间 / 年',ylabel='金额 / 初始本金',title='同一本金、同一年度、同一名义年利率')
ax.legend(loc='upper left');ax.grid(alpha=.2);save(fig,'S1_结息过程')

boxes('S2_展开与上界','把难比较的乘积，拆成可对应的正项',
      ['n 次展开\n1 + 1 + 后续正项','相同项号 k\n比较每个 (1−j/n)','n+1 次展开\n共有项 + 新末项'],
      '同时追问每项怎样变化，以及能否用不依赖 n 的量控制总和')

fig,axes=plt.subplots(1,3,figsize=(10,3.7),layout='constrained');x=.7
O=(0,0);A=(1,0);B=(np.cos(x),np.sin(x));C=(np.cos(x),0);D=(1,np.tan(x))
for ax,kind in zip(axes,['内三角形','扇形','外三角形']):
    ax.plot([0,1,1,0],[0,0,D[1],0],color=purple,lw=1.1)
    ax.add_patch(Wedge(O,1,0,np.degrees(x),fill=False,edgecolor=orange,lw=2))
    ax.plot([0,B[0],1],[0,B[1],0],color=blue,lw=1.2)
    if kind=='内三角形':ax.add_patch(Polygon([O,A,B],color=teal,alpha=.3))
    elif kind=='扇形':ax.add_patch(Wedge(O,1,0,np.degrees(x),color=orange,alpha=.3))
    else:ax.add_patch(Polygon([O,A,D],color=purple,alpha=.2))
    ax.plot([C[0],B[0]],[0,B[1]],'--',color=blue)
    for label,p,dx,dy in [('O',O,-.05,-.07),('A',A,.02,-.07),('B',B,-.03,.025),('C',C,-.03,-.07),('D',D,.02,.015)]:
        ax.text(p[0]+dx,p[1]+dy,label,fontsize=11)
    ax.text(.18,.05,'x');ax.set(aspect='equal',xlim=(-.12,1.15),ylim=(-.14,1.0),title=kind);ax.axis('off')
fig.suptitle('同一单位圆，x = 0.7 弧度；BC 与整弦 AB 分别辨认',fontsize=14)
save(fig,'S3_弧弦与面积')

fig,axes=plt.subplots(1,2,figsize=(9,3.2),layout='constrained')
xx=np.linspace(-.6,.6,602);sx=np.sinc(xx/np.pi)
axes[0].plot(xx,np.cos(xx),color=teal,label='cos x');axes[0].plot(xx,sx,color=blue,label='sin x / x')
axes[0].axhline(1,color=orange,label='1');axes[0].plot(0,1,'o',mfc='white',mec=blue)
axes[0].set(xlabel='x / 弧度',ylabel='比值',title='两侧共用一份边界');axes[0].legend(fontsize=9)
axes[1].plot(xx,abs(1-sx),color=blue,label='比值误差');axes[1].plot(xx,xx**2/2,'--',color=orange,label='二次上界')
axes[1].plot(0,0,'o',mfc='white',mec=blue);axes[1].set(xlabel='x / 弧度',ylabel='绝对误差',title='要选多大的整段范围？');axes[1].legend(fontsize=9)
for ax in axes:ax.grid(alpha=.2)
save(fig,'S4_夹逼与邻域')

fig,ax=plt.subplots(figsize=(9,2.5));ax.set(xlim=(0,10),ylim=(0,3));ax.axis('off')
ax.plot([1,9],[1.25,1.25],color=blue)
for x,label in [(1,'n'),(4.2,'y'),(9,'n+1')]:
    ax.plot(x,1.25,'o',color=orange if label=='y' else blue);ax.text(x,.8,label,ha='center',fontsize=16)
ax.text(5,2.5,'n ≤ y < n+1',ha='center',fontsize=17)
ax.text(5,1.85,'底数与正指数分别找上下界',ha='center',fontsize=13)
ax.text(5,.2,'整数点的结果，还要延伸到整个整数区间',ha='center',color='#48606d')
save(fig,'S5_整数之间')

boxes('S6_内部变量','先找出内部趋零量，再核对改写恒等',
      ['正弦中看整个角\nsin(ax) 的角是 ax','分母或指数配齐\nsin(u)/u 与 (1+u)^(1/u)','外部还留下什么？\n系数、固定幂与定义域'])
boxes('S7_两种结息规则','只改结息次数时，哪一个利率保持不变？',
      ['同一初始本金 P\n期限都是 1 年','A 每段给 r/n\nP × (1+r/n)^n','B 每段都给 r\nP × (1+r)^n'],
      '先核对每段约定，再比较年末金额')

boxes('P1_微小增量','微小增量与机器可表示数的间隔',
      ['真实数值\n1 与 1+1/n 不同','机器只存有限位数\n在相邻浮点数间舍入','送入乘幂之前\n增量是否还在？'])
boxes('P1_计算路径','同一个表达式，两种计算路径',
      ['直接计算\n先算 1+1/n，再取 n 次幂','稳定改写\n先算 n·log1p(1/n)，再 exp'],
      '比较相同输入，不把更稳定自动理解为绝对精确')
boxes('P1_相减与改写','接近的数相减，误差会怎样显现？',
      ['原式\n1 − cos x','同一个真实数\n2 sin²(x/2)'],
      '两种公式数学上相等，机器执行的运算不同')
boxes('P2_包含范围','保存一段范围，需要保住两个端点',
      ['下端点\n向下舍入','真实结果\n仍须留在区间内','上端点\n向上舍入'])
boxes('P2_有限项与尾项','有限项与余下部分分别控制',
      ['固定 m\n先加到 1/m!','余下正项\n从 1/(m+1)! 开始','找统一上界\n再让 n 增大'],
      '每项趋近与整个和的趋近之间，需要余项估计')
boxes('P2_变量关联','重复的 x 能否当作两个独立输入？',
      ['同一个输入 x\nx 属于 [1,2]','表达式 x−x\n两次取值应相同','分成两个子区间\n[1,1.5] 与 [1.5,2]'])
boxes('P3_联动更新','一小步同时更新两个量',
      ['输入列向量\n$v_1$ 与 $v_2$','变化规则 Av\n第一量还受第二量影响','步长 1/n\nv + Av/n'])
boxes('P3_步数与比较','小步更新与一个独立对照',
      ['重复 n 次\n(I+A/n)^n v','相同初始向量\n比较最终两个输出','对照矩阵\ne^A v'],
      '绝对误差与相对误差分别观察')
boxes('P3_算法区别','两种算法，要用各自的误差分析',
      ['本卡\n分成许多小步直接乘积','论文算法\n缩放后用分式，再反复平方'],
      '相同目标不等于相同实现，课堂实验不能冒充论文复现')
print('Created 16 explanatory PNG figures; the genealogy figure is retained separately.')
