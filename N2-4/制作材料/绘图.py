"""Draw original mathematical PNG illustrations without numerical answer labels."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle,Circle

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'图示';OUT.mkdir(exist_ok=True)
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei','SimHei','DejaVu Sans'],
                     'axes.unicode_minus':False,'font.size':11})
TEAL='#168b88';GOLD='#bf7927';INK='#29485c';PURPLE='#805aa2'
def save(fig,name):
    fig.tight_layout();fig.savefig(OUT/name,dpi=150,bbox_inches='tight');plt.close(fig)
def box(ax,xy,text,width=.23,height=.30):
    x,y=xy
    ax.add_patch(Rectangle((x-width/2,y-height/2),width,height,facecolor='#eef4f7',edgecolor=INK,lw=1.5))
    ax.text(x,y,text,ha='center',va='center',fontsize=13)
def arrow(ax,start,end):ax.annotate('',xy=end,xytext=start,arrowprops={'arrowstyle':'->','color':INK,'lw':1.6})

fig,axes=plt.subplots(1,2,figsize=(9,3.3))
ax=axes[0]
for xy,w,h,col in [((0,0),1,1,'#e5ecf2'),((1,0),.2,1,TEAL),((0,1),1,.2,TEAL),((1,1),.2,.2,GOLD)]:
    ax.add_patch(Rectangle(xy,w,h,facecolor=col,edgecolor='white'))
ax.text(.5,.5,'原薄片',ha='center');ax.text(.5,1.1,'边条',ha='center',va='center');ax.text(1.28,1.1,'角块？',va='center')
ax.set(xlim=(-.05,1.65),ylim=(-.05,1.3),aspect='equal',title='增量分成哪几块');ax.axis('off')
ax=axes[1];xs=np.linspace(.5,1.5,201)
ax.plot(xs,xs**2,color=TEAL,label='曲线');ax.plot(xs,1+2*(xs-1),color=GOLD,label='切线')
ax.scatter([1,1.3,1.3],[1,1.69,1.6],color=INK)
for label,x,y,offset in [('P',1,1,(-15,-17)),('Q',1.3,1.69,(8,7)),('T',1.3,1.6,(8,-14))]:ax.annotate(label,(x,y),xytext=offset,textcoords='offset points')
ax.annotate('',xy=(1.3,.8),xytext=(1,.8),arrowprops={'arrowstyle':'<->','color':INK});ax.text(1.15,.71,'同一步长h',ha='center')
ax.set(xlabel='x',ylabel='y',title='同一横坐标的两个落点',xticks=[],yticks=[]);ax.legend();save(fig,'F2-4_切线.png')

fig,ax=plt.subplots(figsize=(8,2.8));ax.set(xlim=(0,1),ylim=(0,1));ax.axis('off')
box(ax,(.15,.58),'三次幂\n真实增量',.25,.38);box(ax,(.5,.73),'与h成正比\n的部分',.25,.28);box(ax,(.5,.30),'剩下的部分\nρ(h)',.25,.28)
arrow(ax,(.28,.62),(.36,.73));arrow(ax,(.28,.50),(.36,.3))
ax.text(.73,.73,'要保留哪些项？',color=INK);ax.text(.73,.30,'比较ρ还是ρ/h？',color=INK)
save(fig,'F2-4_余项.png')

fig,axes=plt.subplots(1,2,figsize=(8,3.1));xx=np.linspace(-.65,.65,201)
for ax,yy,title in [(axes[0],xx**2,'抛物线的平坦处'),(axes[1],abs(xx),'绝对值曲线的尖角')]:
    ax.plot(xx,yy,color=TEAL,lw=2);ax.axhline(0,color='#aebcc7');ax.axvline(0,color='#aebcc7');ax.scatter([0],[0],color=INK)
    ax.set(title=title,xlabel='x',ylabel='y',xticks=[0],yticks=[0]);ax.annotate('从两侧靠近',(0,.02),xytext=(.08,.26),arrowprops={'arrowstyle':'->','color':INK})
save(fig,'F2-4_条件.png')

fig,ax=plt.subplots(figsize=(9,2.6));ax.set(xlim=(0,1),ylim=(0,1));ax.axis('off')
for xy,text in [((.15,.6),'输入 x\n步长 dx'),((.5,.6),'u=x²\ndu 或 Δu？'),((.85,.6),'y=u³\ndy 或 Δy？')]:box(ax,xy,text,.25,.50)
arrow(ax,(.28,.6),(.36,.6));arrow(ax,(.63,.6),(.71,.6));ax.text(.5,.12,'每一层都要区分线性变化与完整变化',ha='center',color=INK)
save(fig,'F2-4_传递.png')

fig,axes=plt.subplots(1,2,figsize=(9,3.2));ax=axes[0];xx=np.linspace(.65,1.4,201)
ax.plot(xx,np.sqrt(xx),color=TEAL,label='平方根曲线');ax.plot(xx,1+(xx-1)/2,color=GOLD,label='基点切线')
ax.scatter([1],[1],color=INK);ax.set(title='切线估计偏向哪一边',xticks=[1],yticks=[1],xlabel='x',ylabel='y');ax.legend()
ax=axes[1]
for r,col,ls in [(.75,'#b8c8d4','--'),(.9,TEAL,'-'),(1.05,'#b8c8d4','--')]:ax.add_patch(Circle((0,0),r,fill=False,edgecolor=col,linestyle=ls,lw=2))
arrow(ax,(0,0),(.9,0));ax.text(.45,.07,'名义半径r',ha='center')
ax.annotate('允许的半径区间',(.68,.68),xytext=(-1.1,1.2),arrowprops={'arrowstyle':'->','color':INK})
ax.set(xlim=(-1.3,1.3),ylim=(-1.2,1.5),aspect='equal',title='半径有误差，面积怎样保证');ax.axis('off')
save(fig,'F2-4_近似.png')

fig,ax=plt.subplots(figsize=(8,2.5));ax.set(xlim=(0,1),ylim=(0,1));ax.axis('off')
for x,label in [(.14,'x\n数值｜变化'),(.5,'u=x²\n数值｜变化'),(.86,'y=u³\n数值｜变化')]:box(ax,(x,.55),label,.25,.50)
arrow(ax,(.27,.55),(.36,.55));arrow(ax,(.63,.55),(.72,.55));save(fig,'F2-4_前沿1.png')

fig,ax=plt.subplots(figsize=(8,2.4));ax.set(xlim=(0,1),ylim=(0,1));ax.axis('off')
ax.plot([.08,.36],[.6,.6],color=TEAL,lw=8);ax.text(.22,.82,'允许输入区间',ha='center');ax.text(.08,.4,'下端',ha='center');ax.text(.36,.4,'上端',ha='center')
arrow(ax,(.40,.6),(.59,.6));ax.text(.50,.8,'运算',ha='center')
ax.plot([.65,.93],[.6,.6],color=GOLD,lw=8);ax.text(.79,.82,'输出包围区间？',ha='center');ax.text(.79,.25,'端点舍入后仍要包含真值',ha='center')
save(fig,'F2-4_前沿2.png')

fig,axes=plt.subplots(1,2,figsize=(8.5,2.8));ax=axes[0];xx=np.linspace(-1,1,201)
ax.plot(xx,np.maximum(0,xx),color=TEAL,lw=2);ax.axhline(0,color='#afbfcb');ax.axvline(0,color='#afbfcb');ax.set(title='R(x)=max(0,x)',xticks=[0],yticks=[0],xlabel='x',ylabel='R(x)')
ax=axes[1];ax.set(xlim=(0,1),ylim=(0,1));ax.axis('off')
box(ax,(.32,.76),'R(x)',.35,.25);box(ax,(.32,.28),'R(−x)',.35,.25);arrow(ax,(.52,.76),(.78,.55));arrow(ax,(.52,.28),(.78,.47));ax.text(.80,.50,'相减\nF(x)？',va='center')
save(fig,'F2-4_前沿3.png')
