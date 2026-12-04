from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root=Path(__file__).resolve().parent.parent
out=root/'图示';out.mkdir(exist_ok=True)
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei','DejaVu Sans'],'axes.unicode_minus':False,'font.size':12})
def fol(t):return 3*t/(1+t**3),3*t*t/(1+t**3)
def axes(ax):
    ax.axhline(0,color='#9aa7af',lw=.8);ax.axvline(0,color='#9aa7af',lw=.8)
    ax.set(xlabel='x',ylabel='y');ax.grid(alpha=.15)
    ax.set_aspect('equal',adjustable='box')
def save(fig,name):
    fig.tight_layout();fig.savefig(out/name,dpi=170,bbox_inches='tight');plt.close(fig)
def leaf(ax):
    ph=np.linspace(0,np.pi/2,500);c=np.cos(ph);s=np.sin(ph);d=c**3+s**3
    ax.plot(3*c*c*s/d,3*c*s*s/d,color='#177e88',lw=2)

fig,ax=plt.subplots(figsize=(6,3));leaf(ax);ax.axvline(1,color='#bd6420',ls='--')
ax.text(1.8,1.0,'同一个横坐标\n可能遇到哪些点？',fontsize=11);axes(ax);ax.set(xlim=(-.1,3.15));save(fig,'F0_叶形线.png')
fig,ax=plt.subplots(figsize=(6.5,3));y=np.linspace(-1.2,1.4,300);ax.plot(y*y,y,label='抛物线 y²=x')
b=1.1;R=np.sqrt((1-b)**2+1);ph=np.linspace(0,2*np.pi,300);ax.plot(b+R*np.cos(ph),R*np.sin(ph),label='通过 P 的候选圆')
ax.plot([b,1],[0,1],'--',color='#bd6420');ax.scatter([b,1],[0,1],color='#183447')
ax.annotate('P=(1,1)',(1,1),xytext=(2.45,1.15),arrowprops={'arrowstyle':'->'});ax.annotate('B=(b,0)',(b,0),xytext=(2.35,-.55),arrowprops={'arrowstyle':'->'})
ax.text(-.05,1.48,'y²=x',fontsize=11);ax.text(2.3,.5,'通过 P 的候选圆',fontsize=11)
axes(ax);ax.set(xlim=(-.3,4),ylim=(-1.3,1.7));save(fig,'F1_圆法.png')
fig,axs=plt.subplots(1,2,figsize=(8,2.9));ax=axs[0];th=np.linspace(0,2*np.pi,500);ax.plot(np.cos(th),np.sin(th),color='#177e88')
x=.6;y=.8;xx=.75;yy=np.sqrt(1-xx*xx)
ax.scatter([x,xx],[y,yy]);axes(ax);ax.set_title('先选定上半圆')
ax=axs[1];z=np.linspace(.45,.86,200);ax.plot(z,np.sqrt(1-z*z),color='#177e88')
ax.plot([x,xx],[y,yy],color='#bd6420',lw=2);ax.plot([x,xx,xx],[y,y,yy],'--',color='#8797a5')
ax.scatter([x,xx],[y,yy]);ax.annotate('(x,y)',(x,y),xytext=(.44,.91),arrowprops={'arrowstyle':'->'},fontsize=10)
ax.annotate('(x+h,y+k)',(xx,yy),xytext=(.65,.51),arrowprops={'arrowstyle':'->'},fontsize=10)
ax.text(.66,.82,'h');ax.text(.77,.73,'k');ax.set(xlim=(.43,.9),ylim=(.48,.96),xlabel='x',ylabel='y',title='放大两点之间的增量');ax.set_aspect('equal')
save(fig,'F2_局部分支.png')
fig,ax=plt.subplots(figsize=(6,3));leaf(ax);t=.5;x,y=fol(t);ax.plot([0,x],[0,y],'--',color='#bd6420')
ax.scatter([x],[y]);ax.annotate('P=(x,y)',(x,y),xytext=(1.5,.4),arrowprops={'arrowstyle':'->'});ax.text(.25,.38,'射线 y=tx')
ax.text(1.75,1.25,'在 P 附近\n怎样比较变化？',fontsize=11);axes(ax);ax.set(xlim=(-.1,2.85),ylim=(-.1,1.7));save(fig,'F3_射线参数.png')
fig,axs=plt.subplots(1,2,figsize=(8,3));tv=2**(-1/3);t=np.linspace(tv-.12,tv+.12,200);x,y=fol(t)
axs[0].plot(x,y,color='#177e88');axs[0].scatter([2**(2/3)],[2**(1/3)]);axs[0].set(title='叶片最右点附近',xlim=(1.25,1.9),ylim=(1,1.65))
t=np.linspace(0,.1,200);x,y=fol(t);axs[1].plot(x,y,color='#177e88');axs[1].plot(y,x,color='#bd6420');axs[1].set_title('同一原点的两条分支')
for ax in axs:axes(ax)
save(fig,'F4_特殊点.png')
fig,ax=plt.subplots(figsize=(6,3));t=np.linspace(.3,1.6,300);ax.plot(t*t,t**3,color='#177e88')
for tt in [.7,1.3]:
    x,y=tt**2,tt**3;m=1.5*tt;w=np.array([x-.18,x+.18]);ax.plot(w,y+m*(w-x),color='#bd6420');ax.scatter([x],[y])
ax.text(.1,3.2,'横坐标改变时\n比较两处的斜率');ax.set(xlabel='x=t²',ylabel='y=t³');ax.grid(alpha=.2);save(fig,'F5_二阶变化.png')
fig,ax=plt.subplots(figsize=(6,3));ax.plot([0,3],[4,0],color='#177e88',lw=3);ax.plot([0,0,5],[5,0,0],color='#8797a5')
ax.annotate('',(3.7,0),(3,0),arrowprops={'arrowstyle':'->','color':'#bd6420'})
ax.annotate('',(0,3.4),(0,4),arrowprops={'arrowstyle':'->','color':'#183447'})
ax.text(1.1,2.4,'L=5 米');ax.text(1.3,-.48,'x(t)');ax.text(-.65,1.7,'y(t)')
ax.set(xlim=(-1,5.5),ylim=(-.7,5.5),xlabel='水平位置（米）',ylabel='高度（米）');ax.set_aspect('equal');save(fig,'F6_梯子.png')
fig,ax=plt.subplots(figsize=(6,3));z=np.linspace(0,2,200);ax.plot(z,z,label='输出不再改变')
ax.plot(z,.2*z+.3,label='更新 qz+x');ax.set(xlabel='当前 z',ylabel='更新后的 z');ax.legend(fontsize=10);ax.grid(alpha=.2);save(fig,'P1_固定点.png')
fig,ax=plt.subplots(figsize=(6,3));x=np.linspace(-1,1,500);ax.axhline(0,color='#8797a5',label='横轴')
ax.plot(x,.01*np.sin(12*x),color='#177e88',label='小幅起伏的曲线')
ax.set(xlabel='x',ylabel='y',ylim=(-.045,.045));ax.text(-.9,.028,'位置接近，方向也接近吗？');ax.legend(fontsize=10,loc='lower right');save(fig,'P2_曲线方向.png')
fig,ax=plt.subplots(figsize=(6,3));t=np.linspace(-.8,.8,300);ax.plot(1-t*t,t,color='#177e88',label='待追踪的解曲线')
t0=-.25;p=np.array([1-t0*t0,t0]);v=np.array([-2*t0,1]);v=v/np.linalg.norm(v);pred=p+.3*v;n=np.array([-v[1],v[0]])
ax.plot([p[0],pred[0]],[p[1],pred[1]],color='#bd6420',lw=2);ax.plot([pred[0]-.25*n[0],pred[0]+.25*n[0]],[pred[1]-.25*n[1],pred[1]+.25*n[1]],'--',color='#8797a5')
ax.scatter([p[0],pred[0]],[p[1],pred[1]]);ax.annotate('预测点',pred,xytext=(1.25,-.25),arrowprops={'arrowstyle':'->'});axes(ax);ax.set(xlim=(.3,2.1),ylim=(-.9,.9));ax.legend(fontsize=10,loc='upper right');save(fig,'P3_延拓.png')
fig,ax=plt.subplots(figsize=(10,2.4));ax.axis('off')
labels=['切线问题\n坐标关系','1637《几何学》\n相切圆与重根','现代形式\n隐式与参数求导','条件与应用\n分支、二阶、测速']
for i,text in enumerate(labels):
    x=.12+i*.25;ax.text(x,.65,text,ha='center',va='center',bbox={'boxstyle':'round,pad=.5','fc':'#edf3f8','ec':'#46728a'})
    if i<3:ax.annotate('',xy=(x+.17,.65),xytext=(x+.10,.65),arrowprops={'arrowstyle':'->'})
ax.text(.5,.13,'教学连接，非直接传承关系；原典题名、年份及链接见参考文献。',ha='center')
save(fig,'F_谱系.png')
print('11 explanatory PNG figures created')
