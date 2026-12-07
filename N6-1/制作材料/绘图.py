"""可再生数学图；图片中的关系均从正文参数方程计算。"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'图示'
plt.rcParams.update({'font.sans-serif': ['Microsoft YaHei'], 'axes.unicode_minus': False,
                     'font.size': 13, 'axes.spines.top': False, 'axes.spines.right': False})
blue, orange, pale = '#24677b', '#c87534', '#c7e4e8'
t = np.linspace(0, 2*np.pi, 1000)
x, y = t-np.sin(t), 1-np.cos(t)

def start(title, wide=False):
    fig, ax = plt.subplots(figsize=(10, 3.8) if wide else (8, 3.2))
    ax.set_title(title, loc='left', pad=14)
    return fig, ax

def save(fig, name):
    fig.tight_layout(pad=1.2)
    fig.savefig(OUT/f'{name}.png', dpi=170, facecolor='white')
    plt.close(fig)

def arch(ax):
    ax.plot(x, y, color=blue, lw=2.5)
    ax.axhline(0, color='gray', lw=.8)
    ax.set(xlabel='x / a', ylabel='y / a', aspect='equal')

fig, ax = start('称量时，面积比怎样变成质量比？')
arch(ax); ax.fill_between(x, y, alpha=.35, color=blue)
ax.add_patch(Circle((8, 1), 1, color=orange, alpha=.4))
ax.text(2, .7, '旋轮线薄片'); ax.text(7.2, 1, '圆薄片')
ax.set_xlim(-.2, 9.3); ax.set_ylim(-.4, 2.6)
ax.text(.1, 2.25, '同材质、同厚度  →  比质量'); save(fig, 'F01')

fig, ax = start('轮心向右走，白点同时绕轮心转')
arch(ax); q=2.1; px, py=q-np.sin(q), 1-np.cos(q)
ax.add_patch(Circle((q, 1), 1, fill=False, ec=orange, lw=2))
ax.plot([q, px], [1, py], 'o-', color=orange)
ax.text(q+.1, 1, 'C'); ax.text(px-.35, py+.15, 'P')
ax.plot([0, 2*np.pi], [1, 1], '--', color='gray', alpha=.6)
ax.text(3.5, 1.15, '轮心高度 a'); save(fig, 'F02')

fig, ax = start('只改轮心平移，转动仍保持不变')
for k in [.7, 1., 1.3]:
    ax.plot(k*t-np.sin(t), y, label=f'k={k:g}')
ax.set(xlabel='x / a', ylabel='y / a', aspect='equal'); ax.legend(ncol=3)
save(fig, 'F03')

for name, title in [('F04', '等转角分点，竖条有不同的水平宽度'), ('F05', '角度间隔与水平宽度属于不同的量')]:
    fig, ax = start(title); arch(ax)
    te=np.linspace(0, 2*np.pi, 13); xe=te-np.sin(te); ye=1-np.cos(te)
    ax.bar(xe[:-1], ye[:-1], width=np.diff(xe), align='edge', color=pale, ec='white')
    for i in [1, 5]:
        ax.annotate('', (xe[i], -.18), (xe[i+1], -.18), arrowprops={'arrowstyle':'<->', 'color':orange})
    ax.set_ylim(-.5, 2.5)
    ax.text(.1, 2.2, '先找高度，再找实际宽度'); save(fig, name)

fig, ax=start('弦与弧比较，分点必须在同一条曲线上'); arch(ax)
te=np.linspace(0, 2*np.pi, 9)
ax.plot(te-np.sin(te), 1-np.cos(te), 'o-', color=orange, label='8条短弦')
ax.legend(); save(fig, 'F06')

fig, ax=start('整段上的速率范围，可以给出上下矩形')
speed=2*np.sin(t/2); ax.plot(t, speed, color=blue, lw=2.5)
te=np.linspace(0, 2*np.pi, 9); vl=2*np.sin(te[:-1]/2); vr=2*np.sin(te[1:]/2)
ax.bar(te[:-1], np.maximum(vl, vr), width=np.diff(te), align='edge', color=pale, ec='white')
ax.step(te, np.r_[np.minimum(vl,vr), 0], where='post', color=orange, lw=2)
ax.set(xlabel='θ / 弧度', ylabel='速率 / a'); save(fig, 'F07')

fig=plt.figure(figsize=(9, 3.8)); ax=fig.add_subplot(projection='3d')
tt=np.linspace(0, 2*np.pi, 70); ph=np.linspace(0, 2*np.pi, 40)
xx=tt-np.sin(tt); yy=1-np.cos(tt)
ax.plot_surface(np.broadcast_to(xx[:,None], (len(tt),len(ph))), yy[:,None]*np.cos(ph), yy[:,None]*np.sin(ph), color=pale, alpha=.5)
i=22
ax.plot(np.full_like(ph,xx[i]), yy[i]*np.cos(ph),yy[i]*np.sin(ph),color=orange,lw=3)
ax.set(xlabel='x / a', ylabel='横向 / a', zlabel='竖直 / a', box_aspect=(2,1,1))
ax.set_title('橙色圆周界定一个截面，内部填满才是圆盘', pad=12)
save(fig,'F08')

fig, ax=start('同一段曲线，水平宽度与斜长要分清')
arch(ax); q1,q2=.6,1.4; p1=np.array([q1-np.sin(q1),1-np.cos(q1)]); p2=np.array([q2-np.sin(q2),1-np.cos(q2)])
ax.plot([p1[0],p2[0]], [p1[1],p2[1]], color=orange, lw=4)
ax.plot([p1[0],p2[0]], [p1[1],p1[1]], '--', color=blue,lw=2)
ax.text(p2[0]+.1,p2[1], '斜长 Δℓ'); ax.text(p1[0]-.05,p1[1]-.25,'水平宽度 Δx')
ax.text(3.4,2.05,'区域旋转 → 实心薄片\n边界旋转 → 曲面窄带',fontsize=11)
ax.set_ylim(-.5,2.6); save(fig,'F09')

fig,ax=start('倒置后，以谷底为原点量高度和路程')
u=np.linspace(-np.pi,np.pi,600); X=u+np.sin(u); h=1-np.cos(u)
ax.plot(X,h,color=blue,lw=2.5); q=1.6; px=q+np.sin(q); py=1-np.cos(q)
ax.plot([px,px],[0,py],'--',color=orange)
ax.text(px+.08,py/2,'h'); ax.text(.7,.3,'沿曲线量 s')
ax.plot([0,px],[0,0],color='gray'); ax.text(1,-.25,'水平距离 X')
ax.scatter([0,px],[0,py],color=orange)
ax.set(xlabel='X / a', ylabel='h / a', aspect='equal', ylim=(-.5,2.5)); save(fig,'F10')

fig,ax=start('比较两条轨道，各自从多个位置静止释放')
u=np.linspace(-np.pi,np.pi,600)
ax.plot(u+np.sin(u),1-np.cos(u),label='旋轮线',color=blue)
p=np.linspace(-1.5,1.5,600); ax.plot(4*np.sin(p),4*(1-np.cos(p)),label='半径4a的圆弧',color=orange)
q=np.array([.5,1.,1.5]); ax.scatter(q+np.sin(q),1-np.cos(q),color=blue)
ax.scatter(4*np.sin(q),4*(1-np.cos(q)),color=orange)
ax.set(xlabel='X / a',ylabel='h / a',aspect='equal'); ax.legend(); save(fig,'F11')

fig,ax=start('问题、尝试、文献与现代形式',wide=True)
ax.axis('off')
labels=[('面积能称出来吗？','伽利略称量\n罗伯瓦尔 1634'),('弯路怎样量？','雷恩弧长 1658\n帕斯卡《旋轮线史》1658'),('不同高度同时到？','惠更斯《摆钟论》1673\n高度与弧长平方'),('结果怎样有保证？','Johansson 数值积分 2018\n范围包围与舍入控制')]
for j,(question,detail) in enumerate(labels):
    left=j*.255
    ax.add_patch(Rectangle((left,.25),.22,.55,transform=ax.transAxes,facecolor=pale,edgecolor=blue))
    ax.text(left+.11,.67,question,ha='center',va='center',transform=ax.transAxes,fontsize=12)
    ax.text(left+.11,.43,detail,ha='center',va='center',transform=ax.transAxes,fontsize=10)
    if j<3: ax.annotate('', xy=(left+.25,.52),xytext=(left+.22,.52),xycoords='axes fraction',arrowprops={'arrowstyle':'->','color':orange})
save(fig,'F12')

fig,ax=start('球会平移，也会自转；球心路径还可能偏移')
u=np.linspace(-2.5,2.5,400); X=u+np.sin(u); h=1-np.cos(u)
ax.plot(X,h,color=blue,label='给定轨道')
radius=.25
ax.plot(X-radius*np.sin(u/2),h+radius*np.cos(u/2),'--',color=orange,lw=1.2)
contact=np.array([1+np.sin(1),1-np.cos(1)])
center=contact+radius*np.array([-np.sin(.5),np.cos(.5)])
ax.add_patch(Circle(center,radius,fill=False,ec=orange,lw=2))
ax.plot([contact[0],center[0]],[contact[1],center[1]],':',color='gray')
ax.annotate('球心偏移曲线',xy=center,xytext=(1.9,1.7),arrowprops={'arrowstyle':'->'})
ax.text(-2.7,1.4,'平动能量 + 转动能量'); ax.text(-2.7,1.05,'纯滚动需检验 v = rω')
ax.set(xlabel='水平位置 / a',ylabel='高度 / a',aspect='equal'); save(fig,'FP1')

fig,ax=start('点与点之间，有没有被漏掉的结构？')
nodes=(np.arange(16)+.5)/16; center=.42; w=.003
zz=np.sort(np.r_[np.linspace(.3,.52,1000),center-w,center,center+w])
ax.plot(zz,np.maximum(1-np.abs(zz-center)/w,0),color=blue)
ax.scatter(nodes,np.zeros_like(nodes),color=orange,label='采样点')
ax.set(xlim=(.3,.52),xlabel='参数',ylabel='窄峰的归一化高度'); ax.legend(); save(fig,'FP2')

fig,ax=start('谷底附近接近的高度律，远处还会一样吗？')
ss=np.linspace(0,2,400)
ax.plot(ss,ss**2/8,label='二次高度',color=blue)
ax.plot(ss,ss**2/8+ss**4/128,'--',label='加入四次项',color=orange)
ax.set(xlabel='弧长 s / a',ylabel='高度 h / a'); ax.legend(); save(fig,'FP3')
print('已绘制15张PNG')
