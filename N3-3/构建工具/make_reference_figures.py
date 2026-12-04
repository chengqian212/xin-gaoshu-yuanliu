"""Draw the unit's original mathematical PNG assets; no lesson text assembly."""
from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
plt.rcParams.update({'font.sans-serif': ['Microsoft YaHei'], 'axes.unicode_minus': False,
                     'font.size': 12, 'savefig.dpi': 170})

fig, ax = plt.subplots(figsize=(11, 4.5), layout='constrained')
ax.set(xlim=(0, 11), ylim=(0, 4.5)); ax.axis('off')
nodes = [
    (0.2, '怎样用四则运算开方', '1676 牛顿\n致 Oldenburg 书信\nExempl. 1', '逐项消去低阶差异'),
    (3.0, '怎样统一配系数', '1715 泰勒\nMethodus incrementorum\nProp. VII', '由中心导数确定系数'),
    (5.8, '怎样以 0 为中心展开', '1742 麦克劳林\nA Treatise of Fluxions\n原著数字本', '现代记号取 a = 0'),
    (8.6, '怎样保证能停下来', '现代余项形式\n整段导数界 M\n' + r'$|R_n|\leq M|x-a|^{n+1}/(n+1)!$', '控制误差，核对条件')]
for left, question, reference, conclusion in nodes:
    ax.text(left+1.05, 3.9, question, ha='center', va='center', fontsize=12)
    ax.text(left+1.05, 2.6, reference, ha='center', va='center', fontsize=11,
            bbox=dict(boxstyle='round,pad=0.8', facecolor='#eef4fb', edgecolor='#35669b'))
    ax.text(left+1.05, 1.1, conclusion, ha='center', fontsize=11)
for left in [2.38, 5.18, 7.98]:
    ax.annotate('', xy=(left+0.46, 2.6), xytext=(left, 2.6), arrowprops={'arrowstyle':'->', 'color':'#35669b'})
ax.text(5.5, 0.2, '文献题名、年份与链接见下方参考文献；箭头表示本节问题推进', ha='center', fontsize=11)
fig.savefig(ROOT/'图示/genealogy.png'); plt.close(fig)

fig, axes = plt.subplots(1, 3, figsize=(11, 3.3), layout='constrained')
t = np.linspace(0, 1, 401)
curves = [t**3-t**2, 3*t*t-2*t, 6*t-2]
labels = ['H(t) = t³ − t²', 'H′(t) = 3t² − 2t', 'H″(t) = 6t − 2']
roots = [[0, 1], [0, 2/3], [1/3]]
for ax, y, label, root_set in zip(axes, curves, labels, roots):
    ax.plot(t, y, label=label, color='#27689c'); ax.axhline(0, color='gray', lw=0.7)
    ax.scatter(root_set, [0]*len(root_set), color='#bd4c36', zorder=3)
    for root in root_set:
        ax.annotate(f'{root:.3g}', (root, 0), xytext=(0, 12), textcoords='offset points', ha='center')
    ax.set_xlabel('t'); ax.legend(loc='lower left', fontsize=10); ax.grid(alpha=0.2)
axes[0].set_title('两端相等，找一个内部 H′ 零点', fontsize=11)
axes[1].set_title('0 与 2/3 之间再用一次罗尔', fontsize=11)
axes[2].set_title('得到 ξ = 1/3', fontsize=11)
fig.savefig(ROOT/'图示/rolle.png'); plt.close(fig)
print('2 PNG assets generated')
