"""Reproducible PNG teaching diagrams for N1-4; no notebook code is executed."""
from pathlib import Path
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Wedge, FancyBboxPatch, Rectangle, Arc

root=Path(__file__).resolve().parent.parent
out=root/'图示';out.mkdir(exist_ok=True)
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei','SimHei','DejaVu Sans'],
                     'axes.unicode_minus':False,'font.size':12})
blue='#246786';teal='#25857d';orange='#cc7e2c';purple='#8a65a5';gray='#596b75'

def save(fig,name):
    fig.savefig(out/(name+'.png'),dpi=180,bbox_inches='tight',facecolor='white')
    plt.close(fig)

def clean(ax):
    ax.spines[['top','right']].set_visible(False)
    ax.grid(alpha=.18)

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

# The four paths share the same year and amount scales.
fig,ax=plt.subplots(figsize=(10,3.7),layout='constrained')
for n,color,style,label_y in [(1,blue,'-',1.98),(2,teal,'--',2.23),(4,purple,'-.',2.46),(8,orange,':',2.71)]:
    t=np.arange(n+1)/n;y=(1+1/n)**np.arange(n+1)
    ax.step(t,y,where='post',marker='o',ms=3.5,lw=1.8,linestyle=style,color=color,label=f'{n} 次，每段利率 1/{n}')
    ax.annotate(f'{n} 次：{y[-1]:.4f}',xy=(1,y[-1]),xytext=(1.035,label_y),fontsize=10.5,
                color=color,va='center',arrowprops={'arrowstyle':'-','color':color})
ax.set(xlim=(-.025,1.23),ylim=(.94,2.87),xlabel='时间 / 年',ylabel='金额 / 初始本金',
       title='本金、名义年利率与期限相同，改变结息次数')
ax.set_xticks([0,.25,.5,.75,1]);ax.legend(loc='upper left',fontsize=10.5);clean(ax)
save(fig,'S1_结息过程')

# Only n=4 is shown here; changes to n are deliberately left to the experiment.
parts=np.array([1.,1.,6/16,4/64,1/256]);edges=np.r_[0,parts.cumsum()]
assert np.isclose(parts.sum(),(1+1/4)**4)
fig,axes=plt.subplots(1,2,figsize=(10,3.0),gridspec_kw={'width_ratios':[2,1]},layout='constrained')
colors=[blue,teal,orange,purple,'#b65a4b']
for ax,(lo,hi,title) in zip(axes,[(0,2.65,'完整展开'),(2,2.46,'放大尾部，横坐标仍为部分和')]):
    for k,(v,c) in enumerate(zip(parts,colors)):
        ax.barh(.5,v,left=edges[k],height=.33,color=c,edgecolor='white')
    ax.set(xlim=(lo,hi),ylim=(0,1.15),yticks=[],xlabel='部分和',title=title)
    ax.spines[['top','right','left']].set_visible(False);ax.grid(axis='x',alpha=.15)
axes[0].text(.5,.5,'项 0\n1',ha='center',va='center',color='white')
axes[0].text(1.5,.5,'项 1\n1',ha='center',va='center',color='white')
for k,label,xtext,ytext in [(2,'项 2\n6/16',2.12,.94),(3,'项 3\n4/64',2.35,.94),(4,'项 4\n1/256',2.43,.10)]:
    axes[1].annotate(label,xy=((edges[k]+edges[k+1])/2,.5),xytext=(xtext,ytext),ha='center',fontsize=10,
                     arrowprops={'arrowstyle':'-','color':colors[k]},color=colors[k])
fig.suptitle('n = 4：一个乘积拆成 5 个正项',fontsize=15)
save(fig,'S2_展开与上界')

# Exact Euclidean construction: all three panels use the same scale.
x=.7;O=np.array([0.,0.]);A=np.array([1.,0.]);B=np.array([np.cos(x),np.sin(x)])
C=np.array([np.cos(x),0.]);D=np.array([1.,np.tan(x)])
assert np.isclose(np.linalg.norm(B-A),2*np.sin(x/2))
assert np.sin(x)/2<x/2<np.tan(x)/2
fig,axes=plt.subplots(1,3,figsize=(11,4.0),layout='constrained')
for ax,kind in zip(axes,['内三角形 OAB','扇形 OAB','外三角形 OAD']):
    ax.plot([0,1,1,0],[0,0,D[1],0],color=purple,lw=1.4)
    ax.add_patch(Wedge(O,1,0,np.degrees(x),fill=False,edgecolor=orange,lw=2.5))
    ax.plot([0,B[0]],[0,B[1]],color=gray,lw=1.2)
    ax.plot([A[0],B[0]],[A[1],B[1]],color=blue,lw=2.1)
    ax.plot([C[0],B[0]],[C[1],B[1]],'--',color=teal,lw=2)
    if kind.startswith('内'):ax.add_patch(Polygon([O,A,B],color=blue,alpha=.19))
    elif kind.startswith('扇'):ax.add_patch(Wedge(O,1,0,np.degrees(x),color=orange,alpha=.19))
    else:ax.add_patch(Polygon([O,A,D],color=purple,alpha=.19))
    ax.add_patch(Arc(O,.34,.34,theta1=0,theta2=np.degrees(x),color=gray))
    ax.text(.2,.055,'x',fontsize=12)
    ax.plot([C[0],C[0]+.035,C[0]+.035],[.035,.035,0],color=teal,lw=1)
    for name,p,dx,dy in [('O',O,-.065,-.07),('A',A,.018,-.07),('B',B,-.055,.025),('C',C,-.045,-.07),('D',D,.018,.012)]:
        ax.text(p[0]+dx,p[1]+dy,name,fontsize=11)
    ax.set(aspect='equal',xlim=(-.10,1.13),ylim=(-.15,1.02),title=kind);ax.axis('off')
fig.suptitle('同一单位圆与同一个角 x = 0.7 弧度；三幅图等比例',fontsize=15)
fig.supxlabel('橙色是弧；蓝色是整弦 AB；绿色虚线是 BC；紫色竖线是切线段 AD',fontsize=11)
save(fig,'S3_弧弦与面积')

fig,axes=plt.subplots(1,2,figsize=(10,3.8),layout='constrained')
for side in [np.linspace(-.6,-.001,400),np.linspace(.001,.6,400)]:
    axes[0].plot(side,np.sinc(side/np.pi),color=blue,lw=2)
    axes[0].fill_between(side,np.cos(side),1,color=teal,alpha=.12)
xx=np.linspace(-.6,.6,601)
axes[0].plot(xx,np.cos(xx),'--',color=teal,label=r'$\cos x$')
axes[0].axhline(1,color=orange,label='上边界 1')
axes[0].plot([],[],color=blue,label=r'$\sin x/x$')
axes[0].plot(0,1,'o',mfc='white',mec=blue,ms=7,zorder=5)
axes[0].annotate('原式在 0 处无定义',xy=(0,1),xytext=(-.52,.93),fontsize=10.5,
                 arrowprops={'arrowstyle':'->','color':blue},color=blue)
axes[0].set(xlabel='x / 弧度',ylabel='比值',title='两道边界之间的比值',ylim=(.81,1.025))
axes[0].legend(loc='lower center',fontsize=10);clean(axes[0])
delta=.25;eps=.04;tt=np.r_[np.linspace(-.5,-.001,400),np.linspace(.001,.5,400)]
axes[1].axvspan(-delta,delta,color=blue,alpha=.08)
axes[1].plot(tt,tt**2/2,'--',color=orange,label=r'二次上界 $x^2/2$')
axes[1].plot(tt,1-np.sinc(tt/np.pi),color=blue,label='实际误差（曲线示意）')
axes[1].axhline(eps,color=purple,lw=1.5,label=r'容许误差 $\varepsilon$')
for q,l in [(-delta,r'$-\delta$'),(delta,r'$\delta$')]:
    axes[1].axvline(q,color=gray,lw=1,ls=':');axes[1].plot(q,0,'o',mfc='white',mec=blue,zorder=5)
    axes[1].text(q,-.008,l,ha='center',fontsize=12)
axes[1].plot(0,0,'o',mfc='white',mec=blue,zorder=5)
axes[1].text(0,.113,'要控制整个去心邻域',ha='center',fontsize=11,color=blue)
axes[1].set(xlabel='x / 弧度',ylabel='绝对误差',title=r'选定范围 $\delta=0.25,\ \varepsilon=0.04$',ylim=(-.014,.132),xlim=(-.51,.51))
axes[1].legend(loc='upper center',bbox_to_anchor=(.5,.83),fontsize=9.2);clean(axes[1])
save(fig,'S4_夹逼与邻域')

fig,axes=plt.subplots(1,2,figsize=(10,2.9),layout='constrained')
axes[0].plot([1,2,3,4],[0,0,0,0],'o',color=blue,ms=7)
for q in [1.5,2.5,3.5]:axes[0].text(q,.34,'?',ha='center',fontsize=23,color=orange)
axes[0].set(xlim=(.7,4.3),ylim=(-.2,.9),xticks=[1,2,3,4],yticks=[0],xlabel='记录时刻',ylabel='读数',title='整数时刻的记录（仅画前 4 次）')
axes[0].spines[['top','right']].set_visible(False);axes[0].grid(alpha=.15)
ax=axes[1];ax.set(xlim=(-.12,1.12),ylim=(0,1.25));ax.axis('off')
ax.plot([0,1],[.55,.55],color=blue,lw=3)
for q,l,closed in [(0,'n',True),(.45,'y',True),(1,'n+1',False)]:
    ax.plot(q,.55,'o',ms=8,mfc=orange if q==.45 else blue if closed else 'white',mec=blue,zorder=3)
    ax.text(q,.25,l,ha='center',fontsize=15)
ax.text(.5,1.1,r'$n\leq y<n+1$',ha='center',fontsize=17)
ax.text(.5,.83,'实数变量还要覆盖整个区间',ha='center',fontsize=11)
save(fig,'S5_整数之间')

fig,ax=plt.subplots(figsize=(10,3.15));ax.set(xlim=(0,10),ylim=(0,3));ax.axis('off')
ax.text(5,2.8,'把内部量配成一致，改写前后仍须相等',ha='center',fontsize=15,color=blue)
ax.text(.3,2.05,r'$\frac{\sin(3x)}{x}$',fontsize=25,color=blue)
ax.annotate('',xy=(3.1,2.05),xytext=(2.6,2.05),arrowprops={'arrowstyle':'->','color':gray,'lw':1.8})
ax.text(3.4,2.05,r'$c\,\frac{\sin u}{u},\quad u=3x$',fontsize=23)
ax.text(8.0,2.05,'c 应是多少？',fontsize=12,ha='center',color=orange)
ax.text(.3,.90,r'$(1+2x)^{1/x}$',fontsize=20,color=blue)
ax.annotate('',xy=(3.1,.90),xytext=(2.6,.90),arrowprops={'arrowstyle':'->','color':gray,'lw':1.8})
ax.text(3.4,.90,r'$[(1+u)^{1/u}]^p,\quad u=2x$',fontsize=21)
ax.text(8.7,.90,'p 应是多少？',fontsize=12,ha='center',color=orange)
ax.text(5,.15,'x 趋于 0 且不等于 0；三角函数用弧度；实数幂要求 1+2x > 0',ha='center',fontsize=10.5,color=gray)
save(fig,'S6_内部变量')

fig,axes=plt.subplots(2,1,figsize=(10,3.3),layout='constrained')
for ax,name,color,rate in [(axes[0],'A：固定名义年利率 10%',blue,'每段 2.5%'),(axes[1],'B：固定每段利率 10%',orange,'每段 10%')]:
    ax.set(xlim=(-.12,1.20),ylim=(-.45,.6));ax.axis('off')
    ax.text(-.1,.42,name,fontsize=13,color=color)
    ax.plot([0,1],[0,0],color=color,lw=2)
    for t in [0,.25,.5,.75,1]:
        ax.plot([t,t],[-.04,.04],color=color)
        ax.text(t,-.23,f'{t:g}',ha='center',fontsize=10)
    for t in [.125,.375,.625,.875]:ax.text(t,.11,rate,ha='center',fontsize=11)
    ax.text(1.10,0,'年末金额？',ha='center',va='center',fontsize=11,color=color)
fig.suptitle('本金与 1 年期限相同，示例都分成 4 段',fontsize=15)
save(fig,'S7_两种结息规则')

# Floating-point spacing is computed, and the plotted increment is explicitly in gap units.
h=np.spacing(np.float64(1));q=1e-17/h
assert h==2.0**-52 and 0<q<.5 and np.float64(1)+np.float64(1e-17)==1
fig,ax=plt.subplots(figsize=(9,2.65));ax.set(xlim=(-.15,1.15),ylim=(0,1.6));ax.axis('off')
ax.plot([0,1],[.8,.8],color=gray);ax.axvspan(-.12,.5,color=blue,alpha=.06)
for t,label in [(0,'1'),(1,'1+h')]:
    ax.plot(t,.8,'o',color=blue,ms=8);ax.text(t,.55,label,ha='center',fontsize=16)
ax.plot(q,.8,'o',color=orange,ms=6,zorder=4)
ax.annotate(r'真实数 $1+10^{-17}$',xy=(q,.8),xytext=(.28,1.24),ha='center',fontsize=13,color=orange,
            arrowprops={'arrowstyle':'->','color':orange})
ax.plot([.5,.5],[.7,1.05],':',color=gray);ax.text(.5,.55,'中点',ha='center',fontsize=11,color=gray)
ax.text(.5,1.52,'本卡的 float64 在 1 附近只能表示离散的数',ha='center',fontsize=15,color=blue)
ax.text(.5,.15,r'间隔 $h=2^{-52}$；横向位置以 h 为单位，图中增量尚未舍入',ha='center',fontsize=11)
save(fig,'P1_微小增量')

fig,ax=plt.subplots(figsize=(9,2.65));ax.set(xlim=(0,1),ylim=(0,1.6));ax.axis('off')
ax.plot([.2,.8],[.82,.82],lw=8,color=blue,alpha=.22)
ax.plot([.1,.9],[.82,.82],lw=1,color=gray)
for t,l in [(.2,'下端点 L'),(.8,'上端点 R')]:
    ax.plot(t,.82,'o',color=blue,ms=7);ax.text(t,.56,l,ha='center',fontsize=12)
ax.plot(.53,.82,'o',color=orange,ms=8);ax.text(.53,1.04,'真实值',ha='center',fontsize=12,color=orange)
ax.annotate('',xy=(.1,.35),xytext=(.2,.35),arrowprops={'arrowstyle':'->','color':teal,'lw':2})
ax.text(.15,.15,'向下舍入',ha='center',fontsize=11,color=teal)
ax.annotate('',xy=(.9,.35),xytext=(.8,.35),arrowprops={'arrowstyle':'->','color':teal,'lw':2})
ax.text(.85,.15,'向上舍入',ha='center',fontsize=11,color=teal)
ax.text(.5,1.48,'端点向外舍入，保留包含真实值的范围',ha='center',fontsize=15,color=blue)
save(fig,'P2_包含范围')

fig,ax=plt.subplots(figsize=(9,3.1));ax.set(xlim=(0,9),ylim=(0,3));ax.axis('off')
for xx,yy,label in [(1,2.15,r'$v_1$'),(1,.7,r'$v_2$'),(7.8,2.15,r'$v_1^{\mathrm{new}}$'),(7.8,.7,r'$v_2^{\mathrm{new}}$')]:
    ax.text(xx,yy,label,ha='center',va='center',fontsize=20,bbox={'boxstyle':'round,pad=.35','fc':'#eef5f8','ec':blue})
for a,b,label,pos,color in [((1.55,2.15),(7.0,2.15),r'$1+1/n$',(4.3,2.35),blue),
                           ((1.55,.7),(7.0,.7),r'$1-1/n$',(4.3,.36),blue),
                           ((1.55,.85),(7.0,2.0),r'$b/n$',(4.4,1.5),orange)]:
    ax.annotate('',xy=b,xytext=a,arrowprops={'arrowstyle':'->','color':color,'lw':2})
    ax.text(*pos,label,ha='center',fontsize=16,color=color)
ax.text(4.5,2.85,'一步更新中的两条保留路径与一条联动路径',ha='center',fontsize=15,color=blue)
ax.text(4.5,.02,'步长为 1/n；橙色箭头表示第二个量对第一个量的影响',ha='center',fontsize=11)
save(fig,'P3_联动更新')

# These six procedural diagrams remain paired with the existing short frontier tasks.
boxes('P1_计算路径','同一个表达式，两种计算路径',
      ['直接计算\n先算 1+1/n，再取 n 次幂','稳定改写\n先算 n·log1p(1/n)，再 exp'],
      '比较相同输入，不把更稳定自动理解为绝对精确')
boxes('P1_相减与改写','接近的数相减，误差会怎样显现？',
      ['原式\n1 − cos x','同一个真实数\n2 sin²(x/2)'],
      '两种公式数学上相等，机器执行的运算不同')
boxes('P2_有限项与尾项','有限项与余下部分分别控制',
      ['固定 m\n先加到 1/m!','余下正项\n从 1/(m+1)! 开始','找统一上界\n再让 n 增大'],
      '每项趋近与整个和的趋近之间，需要余项估计')
boxes('P2_变量关联','重复的 x 能否当作两个独立输入？',
      ['同一个输入 x\nx 属于 [1,2]','表达式 x−x\n两次取值应相同','分成两个子区间\n[1,1.5] 与 [1.5,2]'])
boxes('P3_步数与比较','小步更新与一个独立对照',
      ['重复 n 次\n(I+A/n)^n v','相同初始向量\n比较最终两个输出','对照矩阵\ne^A v'],
      '绝对误差与相对误差分别观察')
boxes('P3_算法区别','两种算法，要用各自的误差分析',
      ['本卡\n分成许多小步直接乘积','论文算法\n缩放后用分式，再反复平方'],
      '课堂的直接乘积与论文算法不同，误差度量也需分别核对')

fig,ax=plt.subplots(figsize=(10,5.3));ax.set(xlim=(0,10),ylim=(0,5.5));ax.axis('off')
def node(x,y,w,h,label,color=blue):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.09',fc='#f2f6f9',ec=color,lw=1.5))
    ax.text(x+w/2,y+h/2,label,ha='center',va='center',fontsize=11,linespacing=1.65)
node(.2,3.05,2.25,1.5,'固定年利率\n增加结息次数\n金额会无界吗？')
node(3.0,3.05,3.7,1.5,'伯努利 1683　复利展开 [史1]\n欧拉 1748　指数与对数展开 [史2]\n《无穷分析引论》第 7 章')
node(7.3,3.05,2.35,1.5,'递增 + 有上界\n单调有界准则\n得到极限 e')
node(.2,.9,2.25,1.5,'弧与弦一同缩小\n长度之差趋于 0\n比值又怎样？',teal)
node(3.0,.9,3.7,1.5,'牛顿 1687　最终比 [史3]\n《自然哲学的数学原理》引理 VII\n本节用单位圆面积重述',teal)
node(7.3,.9,2.35,1.5,'两端同趋于 1\n夹逼准则\nsin x / x → 1',teal)
for yy in [3.8,1.65]:
    for a,b in [(2.5,2.85),(6.8,7.15)]:ax.annotate('',xy=(b,yy),xytext=(a,yy),arrowprops={'arrowstyle':'->','lw':1.7,'color':gray})
ax.text(5,5.12,'两条问题线索，怎样接到现代极限？',ha='center',fontsize=17,color=blue)
ax.text(5,.32,'箭头表示本节的讲解联系；[史1]至[史3] 的原文入口见图下参考文献',ha='center',fontsize=10.5,color=gray)
save(fig,'方法谱系')
print('Created 17 PNGs; geometry, positive-term sums and float64 spacing checked during generation.')
