from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Rectangle
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei'],'axes.unicode_minus':False,'font.size':12})
root=Path(__file__).resolve().parents[1]
def new(size=(8,2.7)):
    return plt.subplots(figsize=size,layout='constrained')
def save(fig,name):
    fig.savefig(root/'图示'/name,dpi=160);plt.close(fig)
fig,axes=plt.subplots(1,2,figsize=(8,3),layout='constrained')
for ax,h in zip(axes,[.6,1.2]):
    d=1;r=np.sqrt(.25-h*h/16)
    ax.plot([0,2*r,2*r,0,0],[0,0,h,h,0],lw=2,color='#287d8a')
    ax.plot([0,2*r],[h/2,0],color='#a35a32',lw=2.5)
    ax.plot([0,2*r],[h/2,h/2],'--',color='gray')
    ax.text(r,h/2+.08,'直径 2r',ha='center');ax.text(2*r+.04,h/4,'h/2')
    ax.set_title(f'同样的d=1 m；h={h} m')
    ax.set(xlim=(-.2,1.4),ylim=(-.15,1.4));ax.set_aspect('equal');ax.axis('off')
save(fig,'F3-4-1.png')
fig,ax=new();xs=np.linspace(0,1,7);ys=.5*xs*(1-xs*xs)
ax.scatter(xs,ys,s=50,color='#287d8a');ax.set(xlabel='已经测量的位置',ylabel='容量记录',ylim=(-.015,.25))
for x in xs:ax.axvline(x,color='gray',alpha=.14)
ax.annotate('两次记录之间，曲线怎样走？',xy=(.58,.19),xytext=(.2,.23),arrowprops={'arrowstyle':'->'})
save(fig,'F3-4-2.png')
fig,axes=plt.subplots(1,2,figsize=(8,2.8),layout='constrained')
for ax,change in zip(axes,[False,True]):
    width,height=(4.5,1.2) if change else (4.2,1.5)
    ax.add_patch(Rectangle((0,0),width,height,fill=False,lw=2,color='#287d8a'))
    ax.text(width/2,-.25,'A + E' if change else 'A',ha='center');ax.text(width+.2,height/2,'B − A − E' if change else 'B − A',rotation=90,va='center')
    ax.set(xlim=(-.2,5.3),ylim=(-.6,2.1));ax.set_aspect('equal');ax.axis('off');ax.set_title('挪动后的两边' if change else '原来的两边')
save(fig,'F3-4-3.png')
fig,ax=new();ax.axhline(0,color='#a35a32',lw=2,xmin=.32,xmax=.68);ax.scatter([0],[0],color='#287d8a',s=70)
ax.text(-.7,.25,'左侧走势？',ha='center');ax.text(.7,.25,'右侧走势？',ha='center')
ax.text(0,-.22,'目前只知道中心切线水平',ha='center');ax.set(xlim=(-1.5,1.5),ylim=(-.5,.7));ax.axis('off')
save(fig,'F3-4-4.png')
fig,ax=new();ax.add_patch(Rectangle((2,0),2*np.pi*.35,1.5,fill=False,lw=2,color='#287d8a'))
for y in [.35,1.25]:ax.add_patch(Circle((.7,y),.35,fill=False,lw=2,color='#287d8a'))
ax.plot([.7,1.05],[.35,.35],color='#a35a32');ax.text(.8,.43,'r');ax.text(3.1,-.3,'周长 2πr',ha='center');ax.text(4.4,.75,'高 h',va='center')
ax.text(.7,-.3,'两个底面',ha='center');ax.set(xlim=(0,5.3),ylim=(-.6,2));ax.set_aspect('equal');ax.axis('off')
save(fig,'F3-4-5.png')
fig,ax=new();ax.plot([0,2],[2,0.8],'--',color='#a35a32',lw=2);ax.scatter([0,2],[2,.8],s=55,color='#287d8a')
ax.plot([1,1],[.3,2.5],':',color='gray');ax.text(1,2.5,'中点函数值在弦的哪一侧？',ha='center')
ax.text(1,1.3,'?',fontsize=25);ax.set(xlim=(-.3,2.3),ylim=(.2,2.8));ax.set_xticks([0,1,2],['x1','中点 m','x2']);ax.set_yticks([])
save(fig,'F3-4-6.png')
fig,ax=new((8,3));x=np.linspace(-1.7,1.7,301);ax.plot(x,x*x,color='#287d8a',lw=2)
for z in [0,1.2]:
    xx=np.array([z-.35,z+.35]);ax.plot(xx,z*z+2*z*(xx-z),color='#a35a32',lw=2);ax.scatter([z],[z*z],s=45,color='#a35a32')
ax.set_aspect('equal');ax.set(xlim=(-1.8,2),ylim=(-.3,3),xlabel='横向距离',ylabel='轮廓高度');ax.set_title('同一条轮廓上的两处切线')
save(fig,'F3-4-7.png')
fig,ax=new();xs=np.linspace(0,1,6);ys=xs*(1-xs)/2;ax.scatter(xs,ys,color='#287d8a',s=45)
ax.axvspan(xs[2],xs[3],alpha=.15,color='#a35a32');ax.text(.5,.14,'未采样的一段',ha='center')
ax.set(xlim=(-.03,1.03),ylim=(-.01,.16),xlabel='查询位置',ylabel='函数值记录')
save(fig,'F3-4-P1.png')
fig,ax=new();ax.errorbar([1,1.2],[2,2.05],yerr=.09,fmt='o',capsize=8,color='#287d8a',lw=2)
ax.annotate('每次测量有误差',xy=(1.2,2.13),xytext=(.97,2.24),arrowprops={'arrowstyle':'->'})
ax.set(xlim=(.85,1.35),ylim=(1.8,2.3));ax.set_xticks([1,1.2],['A','A + E']);ax.set_ylabel('测得面积');ax.set_title('两次测量的差，再除以很小的E')
save(fig,'F3-4-P2.png')
fig,ax=new();ax.axhline(0,color='gray');ax.axvline(0,color='gray');ax.scatter([0],[0],s=55,color='#287d8a')
for dx,dy,label in [(1,0,'沿u方向比较'),(0,1,'沿v方向比较')]:
    ax.annotate('',xy=(dx,dy),xytext=(0,0),arrowprops={'arrowstyle':'->','lw':2,'color':'#a35a32'});ax.text(dx+.05,dy+.1,label)
ax.set(xlim=(-1.2,2.3),ylim=(-.5,1.6));ax.set_aspect('equal');ax.axis('off');ax.set_title('中心点不变，分别沿两个方向观察')
save(fig,'F3-4-P3.png')
fig,ax=new((9,3));ax.axis('off')
texts=['量杆怎样对应容量\n开普勒 1615\n《酒桶新立体几何》',
       '相邻方案怎样比较\n费马原文，1891年文集收录\n《求最大与最小的方法》',
       '怎样确认最好并读懂曲线\n现代导数与条件判别\n增减、极值、弯曲与曲率']
for i,s in enumerate(texts):
    ax.text(.15+i*.34,.55,s,transform=ax.transAxes,ha='center',va='center',bbox={'boxstyle':'round,pad=.6','facecolor':'#eef5f7','edgecolor':'#287d8a'})
for x in [.30,.64]:ax.annotate('',xy=(x+.05,.55),xytext=(x,.55),xycoords='axes fraction',arrowprops={'arrowstyle':'->','color':'#a35a32'})
ax.text(.5,.03,'教学联系示意；原始文献链接见文末',ha='center',transform=ax.transAxes)
save(fig,'F3-4-genealogy.png')
