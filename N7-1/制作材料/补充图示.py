from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parents[1]
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei','DejaVu Sans'],'axes.unicode_minus':False,'font.size':12})
x=np.linspace(-2,2,401);a=2
fig,axs=plt.subplots(1,2,figsize=(10,3.7),layout='constrained')
axs[0].plot(x,np.sinh(x/a),color='#146b82');axs[0].set(title='各处斜率已知',xlabel='x / m',ylabel='斜率 p')
y=2*a*np.sinh(x/(2*a))**2
axs[1].plot(x,y,label='经过 (0,0)',color='#146b82');axs[1].plot(x,y+1,label='经过 (0,1)',color='#bd6b24')
axs[1].set(title='同一组斜率可对应不同高度',xlabel='x / m',ylabel='y / m');axs[1].legend()
for ax in axs:ax.grid(alpha=.2)
fig.savefig(R/'图示/F7-1-integrate.png',dpi=170);plt.close(fig)
def param(L):
    lo,hi=0,4
    for _ in range(60):
        t=(lo+hi)/2
        if np.sinh(t)/t<L/4:lo=t
        else:hi=t
    return 2/((lo+hi)/2)
fig,ax=plt.subplots(figsize=(8,3.8),layout='constrained')
for L,color in [(4.7,'#146b82'),(4.9,'#bd6b24')]:
    a=param(L);f=2*a*np.sinh(1/a)**2
    ax.plot(x,2*a*np.sinh(x/(2*a))**2-f,color=color,label=f'L={L:g} m，垂度={f:.3f} m')
ax.scatter([-2,2],[0,0],color='#203b48',zorder=4);ax.axhline(0,color='gray',lw=.8)
ax.set(xlabel='x / m',ylabel='相对支点高度 / m',title='支点不动，多放出的长度怎样分配');ax.legend();ax.grid(alpha=.2)
fig.savefig(R/'图示/F7-1-release.png',dpi=170);plt.close(fig)
