from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Wedge, FancyBboxPatch

root=Path(__file__).resolve().parent.parent
out=root/'图示';out.mkdir(exist_ok=True)
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei'],'axes.unicode_minus':False,'font.size':11})
fig,ax=plt.subplots(figsize=(11,6.2));ax.set(xlim=(0,11),ylim=(0,6.2));ax.axis('off')
boxes=[(.3,4.1,3.1,1.5,'复利增长\n伯努利 1683\n二项式展开，控制在 2 与 3 之间'),
       (.3,1.8,3.1,1.5,'弧、弦与切线的最终比\n牛顿 1687\n《自然哲学的数学原理》引理 VII'),
       (4.1,4.1,3.1,1.5,'指数与自然底数\n欧拉 1748\n《无穷分析引论》卷 1 第 7 章'),
       (4.1,1.8,3.1,1.5,'单位圆面积比较\n现代教学重述\ncos x < sin x / x < 1'),
       (8,3,2.7,1.6,'现代极限与可靠计算\n存在性、定义域、误差界\n浮点计算另查舍入')]
for bx,by,bw,bh,label in boxes:
    ax.add_patch(FancyBboxPatch((bx,by),bw,bh,boxstyle='round,pad=0.06',facecolor='#eff5fb',edgecolor='#2d597e'))
    ax.text(bx+bw/2,by+bh/2,label,ha='center',va='center',linespacing=1.7,fontsize=11)
for p,q in [((3.48,4.85),(4.03,4.85)),((3.48,2.55),(4.03,2.55)),((7.28,4.85),(7.96,4.0)),((7.28,2.55),(7.96,3.5))]:
    ax.annotate('',xy=q,xytext=p,arrowprops={'arrowstyle':'->','color':'#355d80','lw':1.8})
ax.text(5.5,6,'问题与方法谱系',ha='center',fontsize=18)
ax.text(.3,.9,'原文入口',fontsize=11)
links=[('伯努利历史定位','https://mathshistory.st-andrews.ac.uk/HistTopics/e/'),
       ('欧拉原著英译','https://faculty.washington.edu/etou/eulersoc/documents/Euler-Introductio_Ch7.pdf'),
       ('牛顿原著英译','https://www.maths.tcd.ie/pub/HistMath/People/Newton/Principia/Bk1Sect1/PrBk1St1.pdf')]
for j,(label,url) in enumerate(links):
    ax.text(.3,.62-j*.19,label+'  '+url,fontsize=7.2)
fig.savefig(out/'方法谱系.png',dpi=200,bbox_inches='tight',facecolor='white');plt.close(fig)
print('Genealogy PNG created')
