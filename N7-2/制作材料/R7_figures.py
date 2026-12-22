from pathlib import Path
import runpy
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyArrowPatch
import numpy as np
import sys

ROOT=Path(__file__).resolve().parent.parent
M=runpy.run_path(str(ROOT/"源稿/R7_准备.py"))
tracks=M["race_tracks"](); colors=M["COLORS"]
OUT=ROOT/"图示"; OUT.mkdir(exist_ok=True)
plt.rcParams.update({"font.size":13,"axes.spines.top":False,"axes.spines.right":False})

def new(title, n=1):
    f, axs=plt.subplots(1,n,figsize=(10,4.2),constrained_layout=True,squeeze=False)
    f.suptitle(title,fontsize=18,fontweight="bold")
    return f,axs[0]
def save(f,name):
    if len(sys.argv)>1 and name not in sys.argv[1:]:
        plt.close(f)
        return
    f.savefig(OUT/f"F7-2_plan_{name}.png",dpi=160,facecolor="white")
    plt.close(f)
def geom(ax, labels=False):
    for i,tr in enumerate(tracks):
        ax.plot(tr["x"],tr["h"],color=colors[i],lw=2.5,label=tr["name"] if labels else "ABC"[i])
    ax.invert_yaxis();ax.set_aspect("equal");ax.set(xlabel="水平距离/米",ylabel="下降高度/米")
    ax.legend(loc="upper right");ax.grid(alpha=.15)
def card(ax,x,y,text,w=2.1,h=.7):
    ax.add_patch(Rectangle((x,y),w,h,facecolor="#edf4f6",edgecolor="#aebfc9",lw=1.2))
    ax.text(x+w/2,y+h/2,text,ha="center",va="center",fontsize=12)
def arrow(ax,a,b,color="#527a91"):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle="-|>",mutation_scale=15,lw=1.8,color=color))

f,(ax,)=new("同一起点、同一终点、静止出发")
ax.scatter([0,np.pi/2],[0,1],s=100,c=["#298974","#d99441"])
ax.annotate("O 起点",(0,0),xytext=(.15,.08))
ax.annotate("D 终点",(np.pi/2,1),xytext=(.85,1.15))
arrow(ax,(1.9,.2),(1.9,.8));ax.text(2.02,.5,"重力向下",va="center")
ax.plot([0,np.pi/2],[0,0],"--",c="#aebfc9")
ax.set(xlim=(-.25,2.7),ylim=(1.5,-.25),xlabel="水平距离/米",ylabel="向下的高度/米")
ax.set_aspect("equal");save(f,"opening")

f,(ax,)=new("三条轨道：先选A、B或C，再播放")
geom(ax);save(f,"E1")

f,axs=new("路长与沿途时间要一起比较",2);geom(axs[0],True)
for i,tr in enumerate(tracks):
    ids=np.linspace(0,len(tr["time"])-1,5).astype(int);d=np.diff(tr["time"][ids]);left=0
    for j,v in enumerate(d):
        axs[1].barh(i,v,left=left,color=colors[i],alpha=.45+.15*j,edgecolor="white");left+=v
    axs[1].text(left+.01,i,f"{left:.3f}秒",va="center")
axs[1].set(yticks=range(3),yticklabels=["A","B","C"],xlabel="各段时间相加/秒",xlim=(0,1.04))
axs[1].invert_yaxis();save(f,"C1")

f,(ax,)=new("同高度：速度大小相同，方向沿各自轨道")
geom(ax)
h=.5
ax.axhline(h,ls="--",c="#aebfc9")
for x,tangent,col in [(np.pi/4,np.array([np.pi/2,1]),colors[0]),
                      (.5*(np.pi/2-1),np.array([1,1]),colors[2])]:
    v=.22*tangent/np.linalg.norm(tangent);arrow(ax,(x,h),(x+v[0],h+v[1]),col)
ax.text(.12,.44,"相同下降高度 h",fontsize=11)
ax.text(1.15,.82,"一小段路长 ds",fontsize=11);save(f,"speed")

f,axs=new("两层近似：各层路长除以速度，再相加",2)
for ax,q in zip(axs,[1,.6]):
    ax.axhspan(0,1,color="#edf4f6");ax.axhspan(-1,0,color="#dceee7")
    ax.plot([0,q,2],[1,0,-1],"-o",color="#298974")
    ax.set(xlim=(-.2,2.2),ylim=(-1.3,1.3),aspect="equal")
    ax.text(.05,.8,"上层：1米/秒");ax.text(.05,-.85,"下层：2米/秒")
    tt=np.hypot(q,1)+np.hypot(2-q,1)/2
    ax.set_title(f"过界点 x={q:g}，总时间 {tt:.3f}秒")
    ax.set_xlabel("水平位置/米")
save(f,"refraction")

f,axs=new("圆周同一点留下轨迹；倒置后成为下滑曲线",2)
q=np.linspace(0,2*np.pi,300);a=.45
axs[0].plot(a*(q-np.sin(q)),a*(1-np.cos(q)),color="#298974",lw=2)
for ang in [0,np.pi/2,np.pi]:
    center=(a*ang,a);axs[0].add_patch(Circle(center,a,fill=False,color="#aebfc9"))
    axs[0].scatter(a*(ang-np.sin(ang)),a*(1-np.cos(ang)),color="#d99441")
axs[0].set_aspect("equal");axs[0].set_title("滚动圆与固定圆周点")
tr=tracks[2];axs[1].plot(tr["x"],tr["h"],color="#298974",lw=3);axs[1].invert_yaxis()
axs[1].set_aspect("equal");axs[1].set_title("用于竞速的C轨")
save(f,"cycloid")

f,(ax,)=new("牛顿的相似作图：让旋轮线恰好经过终点")
theta=np.linspace(0,np.pi,400)
for a,col,label in [(.3,colors[1],"先画的小旋轮线"),(.5,colors[2],"整体放大5/3倍")]:
    ax.plot(a*(theta-np.sin(theta)),a*(1-np.cos(theta)),color=col,lw=2.8,label=label)
ax.plot([0,np.pi/2],[0,1],ls="--",color="#8895a0",label="连接起终点的直线")
for x,h,label,offset in [(0,0,"O：起点",(8,8)),(.3*np.pi,.6,"Q：原交点",(8,-18)),(np.pi/2,1,"D：指定终点",(8,8))]:
    ax.scatter(x,h,color="#263f52",zorder=5)
    ax.annotate(label,(x,h),xytext=offset,textcoords="offset points",fontsize=12)
ax.set(xlim=(-.1,2.05),ylim=(1.2,-.17),xlabel="水平距离/米",ylabel="下降高度/米")
ax.set_aspect("equal");ax.legend(loc="upper right",fontsize=11);ax.grid(alpha=.15)
save(f,"newton")

f,(ax,)=new("计时与选轨是两个不同任务")
ax.set(xlim=(0,10),ylim=(0,3));ax.axis("off")
card(ax,.3,1.3,"给定轨道\n算沿途总时间",3.8,1.1);card(ax,5.2,1.3,"允许轨道中\n寻找时间最小者",4.2,1.1)
arrow(ax,(4.2,1.85),(5.1,1.85))
ax.text(5.2,.7,"理想条件：均匀重力、静止出发、无阻力",fontsize=12)
ax.text(.3,.3,"三轨计算可比较候选；一般最速结论需要另外的论证。",fontsize=12)
save(f,"condition")

f,axs=new("同样的初始速度差，比较不同阻力下的减半时间",2)
for ax,k in zip(axs,[1,2]):
    ax.set(xlim=(0,5),ylim=(0,4));ax.axis("off")
    ax.text(2.5,3.6,f"阻力系数 k={k} 每秒",ha="center",fontsize=14)
    card(ax,.6,2.25,"第一次初速度0",3.8,.55)
    card(ax,.6,1.45,"第二次初速度20",3.8,.55)
    ax.text(2.5,1.05,"初始速度差：20米/秒",ha="center",fontsize=12)
    ax.text(2.5,.45,"速度差缩到10米/秒，需要多久？",ha="center",fontsize=12)
save(f,"E2")

f,(ax,)=new("常数变易：用u(t)调整原来的齐次解")
ax.set(xlim=(0,10),ylim=(0,3));ax.axis("off")
items=[(r"$v=Ce^{-kt}$","先解齐次方程"),(r"$v=u(t)e^{-kt}$","把C改成函数"),
       (r"$u'e^{-kt}=g$","两项相消"),(r"$u'=ge^{kt}$","只需求u")]
for j,(eq,cap) in enumerate(items):
    card(ax,.1+j*2.5,1,eq,2.2,.85);ax.text(1.2+j*2.5,.65,cap,ha="center",fontsize=11)
    if j<3:arrow(ax,(2.35+j*2.5,1.43),(2.58+j*2.5,1.43))
save(f,"linear_method")

t=np.linspace(0,8,401)
f,axs=new("默认k=1：从两次速度到差值的减半时间",2)
for v,col in zip([0,20],[colors[0],colors[2]]):
    axs[0].plot(t,M["linear_v"](t,1,v),color=col,lw=2.5,label=f"初速度{v}")
axs[0].axhline(9.8,color="#d99441",ls="--",label="稳定速度9.8")
axs[0].set(xlabel="时间/秒",ylabel="向下速度/米每秒");axs[0].legend()
tt=np.linspace(0,3,301);half=np.log(2)
axs[1].plot(tt,20*np.exp(-tt),color=colors[2],lw=2.5,label=r"$d(t)=20e^{-t}$")
axs[1].axhline(10,color="#a7adb3",ls="--")
axs[1].axvline(half,color="#d99441",ls="--",label="减半时间约0.693秒")
axs[1].scatter([half],[10],color="#d99441")
axs[1].set(xlabel="时间/秒",ylabel="速度差/米每秒");axs[1].legend()
save(f,"drag")

f,axs=new("雅各布：从斜率规律找曲线，尝试拆成两部分",2)
ax=axs[0];x=np.linspace(.1,1.15,100);y=np.exp(x)/3
ax.plot(x,y,color=colors[2],lw=2.5)
for x0 in [.25,.65,1.02]:
    y0=np.exp(x0)/3;xx=np.array([x0-.12,x0+.12])
    ax.plot(xx,y0+y0*(xx-x0),color=colors[1],lw=2)
ax.set(xlim=(0,1.3),ylim=(0,1.2),xlabel="x",ylabel="y",xticks=[],yticks=[])
ax.set_title("已知斜率怎样变 → 寻找整条曲线",fontsize=12)
ax.text(.03,.08,"示意曲线，非原刊图",transform=ax.transAxes,fontsize=10,color="#64717b")
ax=axs[1];ax.set(xlim=(0,5),ylim=(0,3));ax.axis("off")
card(ax,.1,2.1,r"$y=pq$：把未知函数拆成乘积",4.7,.55)
card(ax,.1,1.22,"先选一部分：解对应齐次方程",4.7,.55)
card(ax,.1,.34,"再求另一部分：补上外加项",4.7,.55)
arrow(ax,(2.45,2.06),(2.45,1.83));arrow(ax,(2.45,1.18),(2.45,.95))
save(f,"history_b")

f,(ax,)=new("倒数换元：平方项约掉，得到线性方程")
ax.set(xlim=(0,10),ylim=(0,3));ax.axis("off")
for j,(eq,cap) in enumerate([(r"$v'+bv=-cv^2$","原式"),(r"$w=\frac{1}{v}$","v>0时取倒数"),
                            (r"$w'=-\frac{v'}{v^2}$","求导并代入"),(r"$w'-bw=c$","复用线性方法")]):
    card(ax,.1+j*2.5,1,eq,2.2,.9);ax.text(1.2+j*2.5,.6,cap,ha="center",fontsize=11)
    if j<3:arrow(ax,(2.35+j*2.5,1.45),(2.58+j*2.5,1.45))
save(f,"bernoulli_method")

f,axs=new("同初速度、同一次阻力，只改变平方项",2)
for ax,c in zip(axs,[0,.25]):
    ax.set(xlim=(0,5),ylim=(0,3));ax.axis("off");ax.plot([0,5],[.6,.6],c="#aebfc9")
    ax.add_patch(Rectangle((2,.65),.9,.6,color="#dceee7"))
    arrow(ax,(2,1),(.6,1));arrow(ax,(2.9,1),(4.1,1),"#298974")
    ax.text(.4,2.3,f"初速度4米/秒；b=1；c={c:g}",fontsize=12)
    ax.text(.45,1.55,"向后阻力",fontsize=12);ax.text(3,1.55,"向前速度",fontsize=12)
save(f,"C2")

f,axs=new("平方阻力使本例减速更强，前1秒路程更短",2)
t=np.linspace(0,5,300)
for c,col in zip([0,.25],[colors[0],colors[2]]):
    axs[0].plot(t,M["glide_v"](t,c),color=col,label=f"c={c:g}")
axs[0].set(xlabel="时间/秒",ylabel="速度/米每秒");axs[0].legend()
ss=[M["glide_s"](1,c) for c in [0,.25]]
axs[1].barh(["c=0","c=0.25"],ss,color=[colors[0],colors[2]])
for j,v in enumerate(ss):axs[1].text(v+.03,j,f"{v:.3f}",va="center")
axs[1].set(xlabel="前1秒路程/米",xlim=(0,3.1));save(f,"quadratic_result")

f,(ax,)=new("问题 → 尝试 → 文献 → 现代形式")
ax.set(xlim=(0,10),ylim=(0,3));ax.axis("off")
nodes=[("1696 征解\n同端点最快轨道",.1),("水平分层\n逐段比较时间",2.6),
       ("1697 Curvatura radii…\n牛顿等人的解答",5.1),("给定规律算运动\n整条轨迹的选择",7.6)]
for text,x in nodes:card(ax,x,1.4,text,2.25,.85)
for x in [2.4,4.9,7.4]:arrow(ax,(x,1.82),(x+.16,1.82))
ax.text(.3,.65,"1695 雅各布方程 → 换元转成线性：另一条方法线",fontsize=12)
ax.text(.3,.15,"原文与目录链接见正文图下；箭头表示教学问题的联系。",fontsize=11)
save(f,"genealogy")

f,(ax,)=new("经过航门：同时安排路线与沿途速度")
ax.set(xlim=(0,10),ylim=(0,4));ax.axis("off")
x=np.linspace(.5,9.5,200);y=2+.65*np.sin((x-.5)/9*np.pi*2)
ax.plot(x,y,color="#298974",lw=3)
for xx in [3,6.6]:
    yy=np.interp(xx,x,y);ax.plot([xx,xx],[yy-.9,yy+.9],color="#d99441",lw=4)
    ax.text(xx,.25,"航门",ha="center")
ax.scatter([.5],[2],s=130,color="#527a91",marker="X")
ax.text(.6,3.3,"推力有限，转向也需要时间",fontsize=14)
save(f,"P1")

f,axs=new("非零速度的瞬间折转与平滑转向",2)
axs[0].plot([0,2,2],[0,0,2],color="#527a91",lw=3);axs[0].scatter([2],[0],color="#d99441",s=75)
q=np.linspace(0,np.pi/2,80);axs[1].plot(1+np.sin(q),1-np.cos(q),color="#298974",lw=3)
axs[1].plot([0,1],[0,0],color="#298974",lw=3);axs[1].plot([2,2],[1,2],color="#298974",lw=3)
for ax,title in zip(axs,["A：到拐角速度非零，立即转向","B：留出平滑转弯"]):
    ax.set(aspect="equal",xlim=(-.3,2.6),ylim=(-.3,2.5),title=title);ax.axis("off")
save(f,"P1a")

f,axs=new("只放宽航门：原来可行的路线是否仍能通过",2)
for ax,width in zip(axs,[.5,1.1]):
    x=np.linspace(0,4,120);y=.1*np.sin(x)
    ax.plot(x,y,color="#527a91",lw=3,label="同一条旧路线")
    ax.plot([2,2],[-width,width],color="#d99441",lw=5)
    ax.set(xlim=(0,4),ylim=(-1.4,1.4),title="窄门" if width==.5 else "只把门放宽")
    ax.legend(loc="lower left");ax.axis("off")
save(f,"P1b")

print("生成PNG："+("、".join(sys.argv[1:]) if len(sys.argv)>1 else "全部19张"))
