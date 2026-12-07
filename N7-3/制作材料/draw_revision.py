from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
P=Path(__file__).resolve().parents[1]
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei'],'axes.unicode_minus':False,'font.size':13})
def scene(ax,cx,label,velocity=None):
    ax.set(xlim=(0,5),ylim=(0,2.5));ax.axis('off')
    ax.plot([.3,.3],[.7,1.9],color='#607987',lw=3)
    z=np.linspace(.3,cx-.3,160)
    ax.plot(z,1.4+.12*np.sin(np.linspace(0,12*np.pi,len(z))),color='#186a8d',lw=2)
    ax.add_patch(Rectangle((cx-.3,1.1),.6,.6,fc='#186a8d'))
    ax.axvline(2.7,ymin=.2,ymax=.85,color='#888',ls='--')
    ax.text(2.7,.3,'平衡位置 x=0',ha='center');ax.text(cx,2.1,label,ha='center')
    if velocity:
        ax.annotate('',xy=(cx+1,.75),xytext=(cx,.75),arrowprops={'arrowstyle':'->','color':'#ba5b2d','lw':2})
        ax.text(cx+.5,.92,velocity,ha='center',color='#ba5b2d')
fig,axs=plt.subplots(1,2,figsize=(10,2.8),constrained_layout=True)
scene(axs[0],3.7,'从右侧静止释放')
scene(axs[1],2.7,'从中心出发','v0=2 m/s')
fig.suptitle('相同受力规律，还需要说明出发状态')
fig.savefig(P/'图示/R1_位置与速度.png',dpi=150,facecolor='white');plt.close(fig)
fig,axs=plt.subplots(1,2,figsize=(10,2.8),constrained_layout=True)
scene(axs[0],3.7,'刚放手，v=0')
scene(axs[1],2.7,'第一次到中心，F=0')
axs[1].text(4.15,.65,'此刻速度\n如何判断？',ha='center',color='#ba5b2d')
fig.suptitle('恢复力为0，能否直接推出速度为0')
fig.savefig(P/'图示/R1_经过中心.png',dpi=150,facecolor='white');plt.close(fig)
fig,axs=plt.subplots(1,2,figsize=(10,3.1),constrained_layout=True,sharey=True)
for ax,interval in zip(axs,[(0,4),(20,24)]):
    t=np.linspace(*interval,801)
    steady=1.25*np.sin(2*t)
    full=steady-2.5/np.sqrt(3.96)*np.exp(-.2*t)*np.sin(np.sqrt(3.96)*t)
    ax.plot(t,full,color='#186a8d',label='零初值完整运动')
    ax.plot(t,steady,color='#ba5b2d',ls='--',label='只保留稳态项')
    ax.set(xlabel='时间 t / s',ylabel='位移 x / m');ax.grid(alpha=.2);ax.legend(fontsize=10)
    ax.set_title('刚启动' if interval[0]==0 else '等待之后')
fig.suptitle('m=1 kg，k=4 N/m，β=0.2 /s，Ω=2 rad/s，力幅1 N',fontsize=12)
fig.savefig(P/'图示/R5_暂态与稳态.png',dpi=150,facecolor='white');plt.close(fig)
