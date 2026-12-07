"""R2 figures that support the six-part original argument."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/'图示'
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei','SimHei','DejaVu Sans'],
                     'axes.unicode_minus':False,'font.size':12})
B,O='#167d9a','#c56837'
def save(fig,name):
    fig.savefig(OUT/(name+'.png'),dpi=180,bbox_inches='tight');plt.close(fig)

fig,ax=plt.subplots(figsize=(9,2.5),layout='constrained');ax.axis('off')
for xx,text in [(0.15,'战时捕鱼减少'),(.5,'丹科纳比较\n渔获组成'),(.85,'沃尔泰拉研究\n两类生物相互作用')]:
    ax.text(xx,.6,text,ha='center',va='center',fontsize=14,bbox={'boxstyle':'round,pad=.9','fc':'#eef6f5','ec':B})
for a,b in [(.29,.37),(.63,.71)]:ax.annotate('',xy=(b,.6),xytext=(a,.6),arrowprops={'arrowstyle':'->','color':O,'lw':2})
ax.text(.5,.12,'从渔获记录提出问题，再用模型研究；记录中的比例还受观察方式影响',ha='center',fontsize=12)
ax.set(xlim=(0,1),ylim=(0,1));save(fig,'F00')

fig,ax=plt.subplots(figsize=(9,2.4),layout='constrained');ax.axis('off')
ax.text(.05,.65,'眼前数量\n兔子150只，狐狸50只',ha='left',va='center',fontsize=16)
ax.annotate('',xy=(.7,.65),xytext=(.43,.65),arrowprops={'arrowstyle':'->','lw':2,'color':O})
ax.text(.73,.65,'过一小段时间\n各自增加还是减少？',va='center',fontsize=15)
ax.text(.5,.12,'现有数量与数量的变化，需要分别记录',ha='center',fontsize=13)
save(fig,'F01_context')

fig,ax=plt.subplots(figsize=(9,2.5),layout='constrained');ax.axis('off')
for i in range(5): ax.plot(.08+i*.055,.65,'o',color=B,ms=10)
for i in range(3): ax.plot(.13+i*.08,.35,'s',color=O,ms=10)
ax.text(.05,.93,'同一片固定区域，动物均匀混合',fontsize=14)
ax.text(.40,.65,'兔子数量 x',fontsize=13);ax.text(.40,.35,'狐狸数量 y',fontsize=13)
ax.text(.72,.5,'各翻倍后\n相遇机会变几倍？',ha='center',va='center',fontsize=15)
ax.set(xlim=(0,1),ylim=(0,1));save(fig,'F01_pair')

fig,axs=plt.subplots(1,2,figsize=(10,3.3),layout='constrained')
theta=np.linspace(0,4*np.pi,700)
for ax,r,title in [(axs[0],np.ones_like(theta)*.5,'曲线A'),(axs[1],.5+.03*theta,'曲线B')]:
    ax.plot(1.3+r*np.cos(theta),1.3+r*np.sin(theta),color=B)
    ax.plot(1.3,1.3,'k.');ax.plot(1.8,1.3,'o',color=O,ms=5)
    ax.set(xlim=(.3,2.3),ylim=(.3,2.3),xlabel='兔量（示意）',ylabel='狐量（示意）',title=title,aspect='equal')
fig.suptitle('相同模型、相同初值，两份计算图为什么不同？（问题示意）')
save(fig,'F05_conflict')

fig,ax=plt.subplots(figsize=(7,4.1),layout='constrained')
v=np.linspace(.25,2.25,8);x,y=np.meshgrid(v,v)
dx=x*(1-y);dy=y*(x-1);norm=np.hypot(dx,dy)
ax.quiver(x,y,dx/np.maximum(norm,1e-12),dy/np.maximum(norm,1e-12),color='#9aabae',scale=22)
ax.axvline(1,color='gray',ls='--');ax.axhline(1,color='gray',ls=':')
s=solve_ivp(lambda t,z:[z[0]*(1-z[1]),z[1]*(z[0]-1)],(0,8),(1.5,.5),rtol=1e-10,atol=1e-12,dense_output=True)
z=s.sol(np.linspace(0,8,500));ax.plot(*z,color=B,lw=2)
for xx,yy,label in [(1.75,.3,'兔增 狐增'),(1.75,2.1,'兔减 狐增'),(.47,2.1,'兔减 狐减'),(.47,.3,'兔增 狐减')]:
    ax.text(xx,yy,label,ha='center',fontsize=11,bbox={'fc':'white','ec':'none','alpha':.85})
ax.plot(1,1,'ko');ax.set(xlim=(.1,2.5),ylim=(.1,2.5),xlabel='兔子 x（百只）',ylabel='狐狸 y（百只）',title='a=b=c=d=1；箭头只表示方向')
save(fig,'F03_regions')

fig,axs=plt.subplots(1,2,figsize=(10,3.5),layout='constrained')
u=np.linspace(.04,4,400);axs[0].plot(u,u-np.log(u),color=B)
axs[0].plot(1,1,'ko');axs[0].set(xlabel='正数 u',ylabel='g(u)=u−ln u',title='最小值与两端增大')
grid=np.linspace(.08,3.4,300);X,Y=np.meshgrid(grid,grid)
H=X-np.log(X)+Y-np.log(Y)
cs=axs[1].contour(X,Y,H,levels=[2.08,2.3,2.6,3.],colors=[B,B,O,O]);axs[1].clabel(cs,fmt='H=%.2f',fontsize=9)
axs[1].plot(1,1,'ko');axs[1].plot([1,2.7],[1,2.2],'k--',lw=1)
axs[1].set(xlabel='X=x/x*',ylabel='Y=y/y*',title='a=c=1；沿中心射线向外检查H')
save(fig,'F04_levels')
