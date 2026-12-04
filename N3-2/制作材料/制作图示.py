from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT=Path(__file__).resolve().parents[1]
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei','SimHei','DejaVu Sans'],
                     'axes.unicode_minus':False,'font.size':12,'axes.spines.top':False,'axes.spines.right':False})
def save(fig,name):
    fig.tight_layout(pad=1.4)
    fig.savefig(ROOT/'图示'/name,dpi=160,bbox_inches='tight',facecolor='white')
    plt.close(fig)

x=np.linspace(.94,1.06,240)
fig,ax=plt.subplots(figsize=(8,2.7))
ax.plot(x,np.sqrt(2*x-x**4)-np.cbrt(x),label='分子 f(x)')
ax.plot(x,1-x**.75,label='分母 g(x)')
ax.axhline(0,color='gray',lw=.6);ax.axvline(1,color='gray',ls=':')
ax.plot([1],[0],'o',mfc='black',mec='black')
ax.annotate('分子、分母在此取零值\n比值在此无定义',(1,0),(.955,.065),arrowprops={'arrowstyle':'->'},fontsize=11)
ax.set(xlabel='自变量 x',ylabel='分子与分母的值');ax.legend(loc='lower left')
save(fig,'F1_两个零.png')

t=np.linspace(0,.5,200);g=t*t;f=t*t+t**3
fig,axes=plt.subplots(1,2,figsize=(9,2.7))
axes[0].plot(g,f,color='#176d8d',label='参数曲线 (g(t), f(t))')
axes[0].plot([0,.25],[0,.375],ls='--',color='#b66916',label='两端点的割线')
axes[0].set(xlabel='g(t)',ylabel='f(t)');axes[0].legend(fontsize=9)
axes[1].set(xlim=(-.03,.53),ylim=(-.2,.8));axes[1].axis('off')
axes[1].plot([0,.5],[.25,.25],color='#176d8d',lw=2)
for pos,label in [(0,'0'),(.5,'x')]:
    axes[1].plot(pos,.25,'o',color='#176d8d');axes[1].text(pos,.06,label,ha='center')
axes[1].text(.25,.5,'在区间里寻找同一个 ξ',ha='center')
axes[1].text(.25,.36,'它会在中点吗？',ha='center',fontsize=11)
save(fig,'F2_寻找共同点.png')

x=np.linspace(.75,1.25,250)
fig,axes=plt.subplots(1,2,figsize=(9,2.7))
axes[0].plot(x,(x-1)**2*(x+2),label='原分子')
axes[0].plot(x,(x-1)**2*(x+1),label='原分母')
axes[0].set(xlabel='x',ylabel='函数值');axes[0].legend(fontsize=10)
axes[1].axis('off')
axes[1].text(.5,.85,'同时趋零以后',ha='center',fontsize=14)
for y,txt in [(.63,'求导前先查条件'),(.39,'求导后再查趋近形式'),(.15,'在哪一轮可以直接求极限？')]:
    axes[1].text(.5,y,txt,ha='center',bbox={'boxstyle':'round,pad=.4','fc':'#edf4f6','ec':'#b8ccd4'},fontsize=11)
save(fig,'F3_逐轮检查.png')

fig,axes=plt.subplots(1,2,figsize=(9,2.7))
x=np.linspace(0,.5,160)
axes[0].fill_between(x,-x,x,color='#dceef2')
axes[0].plot(x,x,label='上界 x');axes[0].plot(x,-x,label='下界 -x')
axes[0].set(xlabel='x > 0',ylabel='允许的函数值');axes[0].legend(fontsize=10)
axes[1].axis('off')
axes[1].text(.5,.75,'高度限制在越来越窄的带内',ha='center',fontsize=12)
axes[1].text(.5,.46,'水平走一小步，能改变多少？',ha='center',fontsize=12)
axes[1].text(.5,.17,'原比值的界能控制导数商吗？',ha='center',fontsize=12,color='#176d8d')
save(fig,'F4_夹逼与变化.png')

def boxes(name,title,items):
    fig,ax=plt.subplots(figsize=(9,2.8));ax.set(xlim=(0,10),ylim=(-.12,3.05));ax.axis('off')
    ax.text(.15,2.8,title,fontsize=15,weight='bold',color='#17495d')
    positions=[(.2,1.45),(5.2,1.45),(.2,.1),(5.2,.1)]
    for (px,py),(head,body) in zip(positions,items):
        ax.add_patch(FancyBboxPatch((px,py),4.5,1.05,boxstyle='round,pad=.13',fc='#f0f6f8',ec='#c4d5da'))
        ax.text(px+.12,py+.76,head,fontsize=12,weight='bold')
        ax.text(px+.12,py+.37,body,fontsize=11)
    save(fig,name)
fig,axes=plt.subplots(2,2,figsize=(9,4.5))
axes[0,0].bar([0,1,2],[.5,.2,.1],width=.35,label='x')
axes[0,0].bar([.4,1.4,2.4],-np.log([.5,.2,.1]),width=.35,label='|ln x|')
axes[0,0].set(xticks=[.2,1.2,2.2],xticklabels=['0.5','0.2','0.1'],xlabel='x逐渐变小',title='乘积的两个因子，谁影响更大？')
axes[0,0].legend(fontsize=9)
axes[0,1].axis('off')
axes[0,1].text(.1,.75,'$x^x$',fontsize=22)
axes[0,1].annotate('底数趋零',xy=(.14,.68),xytext=(.02,.15),arrowprops={'arrowstyle':'->'},fontsize=11)
axes[0,1].annotate('指数也趋零',xy=(.24,.78),xytext=(.48,.36),arrowprops={'arrowstyle':'->'},fontsize=11)
axes[0,1].text(.1,.95,'怎样把幂转成可以比较的量？',fontsize=12)
xx=np.linspace(1,8,100)
axes[1,0].plot(xx,xx,label='x');axes[1,0].plot(xx,np.log(xx),label='ln x')
axes[1,0].set(xlabel='x',title='两个量都增大，相对增长怎样？');axes[1,0].legend(fontsize=9)
axes[1,1].set(xlim=(2.8,3.4),ylim=(-.3,1.05));axes[1,1].axis('off')
axes[1,1].plot([2.85,3.35],[.35,.35],color='gray')
for pos,lab in [(3,'√9'),(np.sqrt(10),'√10')]:
    axes[1,1].plot(pos,.35,'o',color='#176d8d');axes[1,1].text(pos,.05,lab,ha='center',fontsize=12)
axes[1,1].annotate('',xy=(np.sqrt(10),.65),xytext=(3,.65),arrowprops={'arrowstyle':'<->'})
axes[1,1].text(3.1,.83,'两个根式的差，能否先变形？',ha='center',fontsize=12)
save(fig,'F5_整理表达式.png')

fig,ax=plt.subplots(figsize=(8,2.6));ax.axis('off')
ax.text(.03,.82,'f_c(x) = ln(1+x) + c，g(x) = x，x > 0',fontsize=14)
ax.text(.05,.51,'保留原值\nf_c(x) / g(x)',fontsize=13,va='center',bbox={'boxstyle':'round','fc':'#eaf2f5','ec':'#b7cdd6'})
ax.text(.61,.51,'比较导数\nf′_c(x) / g′(x)',fontsize=13,va='center',bbox={'boxstyle':'round','fc':'#eaf2f5','ec':'#b7cdd6'})
ax.annotate('常数 c 的信息还在吗？',xy=(.64,.32),xytext=(.09,.07),arrowprops={'arrowstyle':'->'},fontsize=12)
save(fig,'P1_端点与单调.png')
boxes('P2_两种算法.png','同一个正根式差，两条运算路径',[
    ('目标值','√(x+1) - √x，x > 0'),('直接算法','分别开方 → 相减'),
    ('共轭算法','分别开方 → 相加 → 取倒数'),('待检验的问题','实数值相等，机器结果也一样吗？')])
fig,ax=plt.subplots(figsize=(8,2.2));ax.set(xlim=(0,10),ylim=(-.6,1.8));ax.axis('off')
ax.axhspan(.12,.65,xmin=.1,xmax=.88,color='#e4f0f4')
ax.plot([1,8.8],[.4,.4],color='#176d8d',lw=2)
for pos,label in [(1,'a'),(4.3,'ξ'),(6.1,'x'),(8.8,'a + η')]:
    ax.plot(pos,.4,'o',color='#176d8d');ax.text(pos,-.03,label,ha='center',fontsize=13)
ax.text(4.8,1.25,'整个邻域的导数商误差小于 ε',ha='center',fontsize=14)
ax.text(4.8,.82,'只知道 a < ξ < x，还能传递这项保证吗？',ha='center',fontsize=12)
save(fig,'P3_受控区间.png')
