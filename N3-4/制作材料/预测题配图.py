from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

plt.rcParams.update({'font.sans-serif':['Microsoft YaHei'],'axes.unicode_minus':False})
root=Path(__file__).resolve().parents[1]
fig,ax=plt.subplots(figsize=(7,2.3),layout='constrained')
ax.axhline(0,color='#a25b35',ls='--',lw=1.5)
x=np.linspace(-.7,.7,150)
ax.plot(x,x/(1+x*x),color='#247c8c',lw=2.5)
ax.scatter([0],[0],s=35,color='#247c8c',zorder=3)
ax.text(-2.8,.23,'远处走势？',ha='center',fontsize=13)
ax.text(2.8,-.3,'远处走势？',ha='center',fontsize=13)
ax.text(3.2,.06,'y = 0',fontsize=12,color='#a25b35')
ax.annotate('已知这里穿过水平线',xy=(0,0),xytext=(.8,.4),arrowprops={'arrowstyle':'->','color':'#56666c'},fontsize=12)
ax.set(xlim=(-4,4),ylim=(-.6,.6))
ax.set_xticks([]);ax.set_yticks([])
for spine in ax.spines.values():spine.set_visible(False)
fig.savefig(root/'图示/F3-4-Y3.png',dpi=160)
plt.close(fig)
