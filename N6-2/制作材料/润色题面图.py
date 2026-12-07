from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

root=Path(__file__).resolve().parents[1]
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei','DejaVu Sans'],'axes.unicode_minus':False})
fig,ax=plt.subplots(figsize=(8,3.7),layout='constrained')
ax.set(xlim=(-.4,4.6),ylim=(-2.6,.7));ax.set_aspect('equal');ax.axis('off')
ax.plot([-.2,3.4],[0,0],color='#2b6b9b',lw=2)
ax.add_patch(Rectangle((.2,-2),1.6,2,fill=False,edgecolor='#2b6b9b',lw=2))
ax.annotate('',xy=(2.2,-2),xytext=(2.2,0),arrowprops={'arrowstyle':'<->','color':'#2b6b9b'})
ax.text(2.35,-1.1,'H',fontsize=15)
ax.text(.85,-2.3,'宽 b',fontsize=14)
ax.text(2.6,.15,'水面',fontsize=14,color='#2b6b9b')
ax.text(2.8,-1.15,'矩形闸门\n怎样分成窄条？',fontsize=14)
ax.set_title('先看闸门的尺寸，再决定切法',loc='left',fontsize=16)
fig.savefig(root/'图示/E6-2_闸门情境.png',dpi=120,facecolor='#fbfaf6')
plt.close(fig)
