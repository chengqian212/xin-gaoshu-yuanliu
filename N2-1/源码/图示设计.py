"""绘制本单元PNG解释图，不生成Notebook正文。"""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle
OUT=Path(__file__).resolve().parents[1]/'图示'
OUT.mkdir(exist_ok=True)
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei','SimHei','DejaVu Sans'],'axes.unicode_minus':False,'font.size':12})
B='#2166a5';O='#c57527';G='#667788'
def save(fig,name):
    fig.tight_layout();fig.savefig(OUT/name,dpi=150,bbox_inches='tight',facecolor='white');plt.close(fig)
def plane(ax,x='x',y='y'):
    ax.set(xlabel=x,ylabel=y);ax.grid(alpha=.15);ax.spines[['top','right']].set_visible(False)

fig,ax=plt.subplots(figsize=(8,3.2))
ax.scatter([1],[2],s=70,c=B,zorder=3);ax.axvline(1,color=G,ls='--',alpha=.6)
ax.annotate('照片给出 (1, 2)',(1,2),xytext=(1.04,2.55),arrowprops={'arrowstyle':'->','color':G})
ax.text(.86,1.6,'较早时刻\n位置未知',ha='center',color=G);ax.text(1.14,1.6,'较晚时刻\n位置未知',ha='center',color=G)
ax.set(xlim=(.78,1.25),ylim=(1.2,3),xticks=[.9,1,1.1],title='确定一个位置，还缺少什么？')
plane(ax,'t / s','s / m');save(fig,'F01.png')

fig,ax=plt.subplots(figsize=(8,3.4));t=np.linspace(1.4,2.65,300)
ax.plot(t,t*t,c=B);ax.scatter([2,2.5],[4,6.25],c=[B,O],zorder=3);ax.plot([2,2.5,2.5],[4,4,6.25],ls='--',c=G)
ax.text(1.87,4.18,'P(2,4)');ax.text(2.2,6.4,'Q(2+h, s(2+h))');ax.text(2.23,3.67,'h');ax.text(2.53,5.05,'Δs')
ax.set(title='位移与时间宽度一起缩小，比值会怎样？');plane(ax,'t / s','s / m');save(fig,'F02.png')

fig,axes=plt.subplots(1,2,figsize=(10,3.5));ax=axes[0];x=np.linspace(1.55,2.45,300)
h=.3
ax.plot(x,x*x,c=B,label='曲线 y=x²');ax.plot(x,4+(4+h)*(x-2),c=O,label='割线 PQ')
ax.scatter([2,2+h],[4,(2+h)**2],c=['black',O],zorder=3)
ax.annotate('P',(2,4),xytext=(1.88,4.18));ax.annotate('Q',(2+h,(2+h)**2),xytext=(2.31,5.1))
ax.set(title='两点靠近，割线方向会怎样？');plane(ax);ax.legend(fontsize=9)
ax=axes[1];ax.add_patch(Rectangle((0,0),3,5,facecolor='#e9f1f9',edgecolor=B,lw=2))
ax.annotate('',xy=(3,-.45),xytext=(0,-.45),arrowprops={'arrowstyle':'<->','color':G});ax.text(1.5,-1.05,'x',ha='center');ax.text(3.18,2.5,'L−x',rotation=90,va='center')
ax.text(1.5,2.5,'A=x(L−x)',ha='center');ax.text(1.5,5.45,'分点移动e，两条边同时改变',ha='center',fontsize=10)
ax.set(xlim=(-.6,4),ylim=(-1.3,6),title='费马的邻近面积比较');ax.set_aspect('equal');ax.axis('off');save(fig,'F03.png')

fig,axes=plt.subplots(1,2,figsize=(10,3.3));x=np.linspace(-2.2,2.2,300);axes[0].plot(x,x*x,c=B)
for x0 in [-1,0,1,2]:
    axes[0].scatter([x0],[x0*x0],c=O,s=28);axes[0].annotate(f'x0={x0}',(x0,x0*x0),xytext=(5,7),textcoords='offset points',fontsize=9)
plane(axes[0]);axes[0].set_title('一次固定一个研究点');axes[1].axis('off')
for i,x0 in enumerate([-1,0,1,2]):
    yy=.85-i*.23;axes[1].text(.05,yy,f'x0 = {x0}',transform=axes[1].transAxes)
    axes[1].annotate('',xy=(.62,yy+.02),xytext=(.34,yy+.02),xycoords='axes fraction',arrowprops={'arrowstyle':'->','color':B});axes[1].text(.68,yy,'斜率值？',transform=axes[1].transAxes)
axes[1].set_title('逐点记录，能否得到一条新函数？');save(fig,'F04.png')

fig,axes=plt.subplots(1,2,figsize=(10,3.3));x=np.linspace(-.4,.4,1001)
for ax,ys,title in zip(axes,[abs(x),np.cbrt(x)],['f(x)=|x|','g(x)=立方根(x)']):
    ax.plot(x,ys,c=B);ax.scatter([0],[0],c='black');ax.axhline(0,c=G,lw=.7);ax.axvline(0,c=G,lw=.7)
    ax.text(.03,.9,'从两侧靠近原点',transform=ax.transAxes,fontsize=10,color=G);ax.set(title=title);plane(ax)
save(fig,'F05.png')

fig,ax=plt.subplots(figsize=(8,3.3));xl=np.linspace(-.6,0,150);xr=np.linspace(0,.6,150)
ax.plot(xl,np.zeros_like(xl),c=O,label='左支 mx+n（待选择）');ax.plot(xr,xr*xr+2*xr+1,c=B,label='给定右支 ax²+bx+c')
ax.scatter([0],[0],facecolors='white',edgecolors=O,s=70,zorder=3);ax.scatter([0],[1],c=B,s=60,zorder=3)
ax.annotate('零点取右侧值c',(0,1),xytext=(-.53,1.6),arrowprops={'arrowstyle':'->','color':G});plane(ax)
ax.set_title('先看高度，再检查两侧方向');ax.legend(fontsize=9);save(fig,'F06.png')

fig,ax=plt.subplots(figsize=(8,3.2))
ax.scatter([1],[2],c=B,s=70,zorder=3)
ax.axvline(1,c=G,ls='--',alpha=.5)
ax.annotate('两个物体的位置都是2米\n此时速度都是0',(1,2),xytext=(1.035,2.5),arrowprops={'arrowstyle':'->','color':G},fontsize=11)
ax.text(.88,1.55,'较早的位置？',ha='center',color=G);ax.text(1.14,1.55,'较晚的位置？',ha='center',color=G)
ax.set(xlim=(.77,1.28),ylim=(1.2,3),xticks=[.9,1,1.1],title='这一刻的位置与速度，能确定附近的运动吗？')
plane(ax,'t / s','s / m');save(fig,'F07.png')

fig,ax=plt.subplots(figsize=(10,2.9));ax.axis('off')
for text,x in [('s(t0+h)\n接近 s(t0)',.13),('减去 s(t0)\n留下小差值',.43),('除以h\n得到速度估计',.77)]:
    ax.text(x,.54,text,ha='center',va='center',transform=ax.transAxes,bbox={'boxstyle':'round,pad=.65','facecolor':'#e9f1f9','edgecolor':B})
for x1,x2 in [(.25,.31),(.55,.64)]:ax.annotate('',xy=(x2,.54),xytext=(x1,.54),xycoords='axes fraction',arrowprops={'arrowstyle':'->','color':G})
ax.text(.45,.07,'只保留有限位数字时，哪些运算会影响结果？',ha='center',transform=ax.transAxes);save(fig,'P01.png')

fig,ax=plt.subplots(figsize=(8,3.3));t=np.linspace(1.9,2.3,250)
ax.plot(t,t*t,c=B,alpha=.65,label='理想位置规律');ax.errorbar([2,2.2],[4,4.84],yerr=[.11,.11],fmt='o',c=O,capsize=8,label='带误差的读数范围')
ax.annotate('',xy=(2.2,3.78),xytext=(2,3.78),arrowprops={'arrowstyle':'<->','color':G});ax.text(2.1,3.63,'间隔 h',ha='center');ax.text(1.92,5.13,'每次读数允许 ±ε',fontsize=11)
plane(ax,'t / s','s / m');ax.set(ylim=(3.5,5.4),title='间隔缩小时，位置误差未必跟着缩小');ax.legend(loc='upper right',fontsize=9);save(fig,'P02.png')

fig,ax=plt.subplots(figsize=(8,3.3));x=np.linspace(-.5,.5,1001);ax.plot(x,abs(x),'--',c=G,label='|x|')
for d in [.1,.01]:ax.plot(x,np.sqrt(x*x+d*d),label=f'δ={d}')
plane(ax);ax.set_title('高度越来越接近，零点附近的斜率会怎样？');ax.legend(fontsize=10);save(fig,'P03.png')

fig,ax=plt.subplots(figsize=(11,2.8));ax.axis('off')
for i,text in enumerate(['运动问题\n照片与测量','1638《两门新科学》\n距离平方律','17世纪费马准等\n2013年方法研究[3]','现代定义\n差商的有限极限']):
    x=.12+i*.25;ax.text(x,.55,text,ha='center',va='center',transform=ax.transAxes,fontsize=11,bbox={'boxstyle':'round,pad=.7','facecolor':'#e9f1f9','edgecolor':B})
    if i<3:ax.annotate('',xy=(x+.16,.55),xytext=(x+.09,.55),xycoords='axes fraction',arrowprops={'arrowstyle':'->','color':G})
ax.text(.5,.05,'问题 → 尝试 → 关键文献与方法 → 现代形式',ha='center',transform=ax.transAxes,fontsize=11);save(fig,'F2-1谱系.png')
print('7张正文图、3张前沿图、1张谱系图已生成。')
