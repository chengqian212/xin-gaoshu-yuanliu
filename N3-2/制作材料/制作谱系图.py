from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

root=Path(__file__).resolve().parents[1]
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei','SimHei','DejaVu Sans'],'axes.unicode_minus':False})
fig,ax=plt.subplots(figsize=(11,3.8),dpi=180)
fig.patch.set_facecolor('#f5f7fa'); ax.set_facecolor('#f5f7fa')
ax.set(xlim=(-0.06,11.06),ylim=(-0.12,3.5));ax.axis('off')
boxes=[(0.1,1.6,'问题与尝试','1693 年通信中的根式挑战\n分子、分母同时归零\n不同次根式，直接约分困难'),
       (5.9,1.6,'关键文献','1694 年约定与通信\n1696 年《无穷小分析》§163\n比较分子、分母的微分'),
       (5.9,0.1,'现代形式','本节采用的右侧 0/0 版本\n整个去心邻域可导，g′≠0\n导数商极限传给原商'),
       (0.1,0.1,'证明中的关系','同一个内部点 ξ\nf(x)/g(x) = f′(ξ)/g′(ξ)\na < ξ < x，把区间缩小')]
for x,y,title,body in boxes:
    ax.add_patch(FancyBboxPatch((x,y),5,1.24,boxstyle='round,pad=0.12',facecolor='white',edgecolor='#bac7d4'))
    ax.text(x+0.15,y+0.99,title,fontsize=13,fontweight='bold',color='#16435c',va='top')
    ax.text(x+0.15,y+0.66,body,fontsize=10.5,va='top',linespacing=1.5,color='#263746')
for a,b in [((5.25,2.25),(5.7,2.25)),((8.4,1.52),(8.4,1.42)),((5.7,.72),(5.25,.72))]:
    ax.annotate('',xy=b,xytext=a,arrowprops={'arrowstyle':'->','color':'#227c8e','lw':2})
ax.text(0.1,3.22,'根式挑战怎样成为一条有条件的法则',fontsize=16,color='#16435c',weight='bold')
fig.subplots_adjust(left=.02,right=.99,top=.99,bottom=.04)
fig.savefig(root/'图示/F3-2_谱系.png',bbox_inches='tight')
plt.close(fig)
