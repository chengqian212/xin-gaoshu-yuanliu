from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

unit=Path(__file__).resolve().parent.parent
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei','SimHei','DejaVu Sans'],'axes.unicode_minus':False})
fig,ax=plt.subplots(figsize=(12,5.2),dpi=180)
ax.set(xlim=(0,12),ylim=(0,5.2));ax.axis('off')
ax.text(.3,4.85,'同一个“连续”问题，判断的对象逐渐明确',fontsize=18,weight='bold',color='#173b61')
cards=[(.3,2.5,'1748  欧拉','《无穷分析引论》卷二\n第三章 §61至62','问题  方程里有几条曲线\n尝试  分解因式'),
       (3.3,2.5,'1817  波尔查诺','《纯分析证明》','问题  异号为什么有根\n尝试  排除中途跳跃'),
       (6.3,2.5,'1821  柯西','《分析教程》第二章 §2','问题  输入小变后怎样比较\n尝试  函数值增量趋零'),
       (9.3,2.5,'1875  托梅','《定积分理论导论》','问题  稠密尖刺怎样控制\n尝试  有限高点与无限低点')]
for x,y,title,book,body in cards:
    ax.add_patch(FancyBboxPatch((x,y),2.4,1.8,boxstyle='round,pad=.12',facecolor='#edf4fa',edgecolor='#4b7095'))
    ax.text(x+.08,y+1.5,title,fontsize=13,weight='bold')
    ax.text(x+.08,y+1.06,book,fontsize=10,va='center')
    ax.text(x+.08,y+.35,body,fontsize=10,va='center',linespacing=1.8)
for x in [2.8,5.8,8.8]:
    ax.annotate('',xy=(x+.35,3.4),xytext=(x-.1,3.4),arrowprops={'arrowstyle':'->','color':'#4b7095','lw':1.6})
ax.add_patch(FancyBboxPatch((1.5,.55),9,1.05,boxstyle='round,pad=.15',facecolor='#f8f4e8',edgecolor='#b49a55'))
ax.text(6,1.18,'现代形式     对每个 ε>0，选 δ>0，控制范围内全部允许输入',ha='center',fontsize=13)
ax.text(6,.78,'附近值与点值一致；始终核对定义域。图中的箭头表示教学问题推进。',ha='center',fontsize=11)
fig.savefig(unit/'图示/F1-5j.png',bbox_inches='tight',facecolor='white')
plt.close(fig)
