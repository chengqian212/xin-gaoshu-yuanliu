"""绘制三张前沿卡的六幅探索解释图，不生成教材正文。"""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parents[1] / '图示'
plt.rcParams.update({'font.sans-serif': ['Microsoft YaHei', 'SimHei', 'DejaVu Sans'],
                     'axes.unicode_minus': False, 'font.size': 12})
B, O, G = '#2166a5', '#c57527', '#667788'

def save(fig, name):
    fig.tight_layout()
    fig.savefig(OUT / name, dpi=150, bbox_inches='tight', facecolor='white')
    plt.close(fig)

def box(ax, x, y, text, color=B):
    ax.text(x, y, text, ha='center', va='center', transform=ax.transAxes,
            bbox={'boxstyle': 'round,pad=.65', 'facecolor': '#edf3f9', 'edgecolor': color})

def arrow(ax, x1, y1, x2, y2, color=G):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1), xycoords='axes fraction',
                arrowprops={'arrowstyle': '->', 'color': color, 'lw': 1.5})

fig, ax = plt.subplots(figsize=(9, 3.1))
ax.axis('off')
ax.set_title('固定 t0=2，比较两条计算路径')
box(ax, .12, .52, '同一非零 h')
box(ax, .51, .77, '先算 (2+h)² 与 2²\n相减后再除以 h')
box(ax, .51, .25, '先在纸上化简\n再计算 4+h')
box(ax, .88, .52, '结果会一直\n接近吗？', O)
arrow(ax, .23, .55, .32, .75)
arrow(ax, .23, .49, .32, .27)
arrow(ax, .69, .75, .79, .56)
arrow(ax, .69, .27, .79, .48)
save(fig, 'P01a.png')

fig, ax = plt.subplots(figsize=(9, 3.1))
ax.axis('off')
ax.set_title('只改变 h 的存储精度，仍计算同一个差商')
for y, label in [(.74, 'float64\n保存更多有效数字'), (.25, 'float32\n保存更少有效数字')]:
    box(ax, .16, y, '同一组 h')
    box(ax, .51, y, label)
    box(ax, .86, y, '在哪个 h\n差商变成0？', O)
    arrow(ax, .26, y, .36, y)
    arrow(ax, .66, y, .76, y)
save(fig, 'P01b.png')

fig, ax = plt.subplots(figsize=(7.8, 3.6))
eps = .001
ax.errorbar([0, 1], [0, 0], yerr=eps, fmt='none', capsize=18, lw=3, color=B)
ax.axhline(0, color=G, lw=1)
ax.scatter([0, 1], [0, 0], color=B)
ax.text(.5, .00115, '每次误差都在区间内，方向可相反', ha='center')
ax.set(xticks=[0, 1], xticklabels=['第1次读数', '第2次读数'],
       xlim=(-.45, 1.45), ylim=(-.0015, .0015),
       yticks=[-eps, 0, eps], yticklabels=['−ε', '0', '+ε'],
       ylabel='读数误差 / m', title='两次读数各有范围，相减以后怎样保证？')
ax.spines[['top', 'right']].set_visible(False)
ax.grid(axis='y', alpha=.15)
save(fig, 'P02a.png')

fig, ax = plt.subplots(figsize=(9, 3.1))
ax.axis('off')
ax.set_title('保持 h 与 ε 不变，只反转两次读数的误差方向')
for y, a, b in [(.73, '第1次 −ε', '第2次 +ε'), (.25, '第1次 +ε', '第2次 −ε')]:
    box(ax, .16, y, a)
    box(ax, .49, y, b)
    box(ax, .84, y, '实际误差？\n保证范围？', O)
    arrow(ax, .26, y, .37, y)
    arrow(ax, .61, y, .72, y)
save(fig, 'P02b.png')

fig, ax = plt.subplots(figsize=(7.8, 3.6))
x = np.linspace(-.25, .25, 601)
delta, h = .1, .1
f = lambda z: np.sqrt(z*z + delta*delta)
ax.plot(x, abs(x), '--', color=G, label='折角 |x|')
ax.plot(x, f(x), color=B, label='固定 δ=0.1 的圆滑曲线')
ax.scatter([-h, 0, h], [f(-h), f(0), f(h)], color=O, zorder=3)
ax.axhline(f(0), color=G, alpha=.5, lw=1)
for q in [-h, h]:
    ax.plot([q, q], [f(0), f(q)], ':', color=O)
ax.annotate('固定原点，比较两侧增量', (0, f(0)), xytext=(-.22, .22),
            arrowprops={'arrowstyle': '->', 'color': G}, fontsize=11)
ax.set(xlabel='x', ylabel='函数值', title='曲线高度接近时，两侧差商还需怎样检查？')
ax.spines[['top', 'right']].set_visible(False)
ax.grid(alpha=.15)
ax.legend(loc='lower right', fontsize=9)
save(fig, 'P03a.png')

fig, ax = plt.subplots(figsize=(7.8, 3.5))
ax.plot([0, 1], [0, 0], color=B, lw=2, label='固定 x=0')
ax.plot([0, 1], [0, 1], color=O, lw=2, label='同时取 x=δ')
for a, b, col in [((.72, 0), (.35, 0), B), ((.72, .72), (.35, .35), O)]:
    ax.annotate('', xy=b, xytext=a, arrowprops={'arrowstyle': '->', 'color': col, 'lw': 2})
ax.scatter([0], [0], color=G, zorder=3)
ax.text(.12, .86, '两条路径都走向 (δ,x)=(0,0)\n沿途斜率能否相同？', fontsize=11)
ax.set(xlim=(-.08, 1.08), ylim=(-.13, 1.08), xlabel='圆滑尺度 δ > 0',
       ylabel='观察点 x', title='把固定点改成移动点')
ax.spines[['top', 'right']].set_visible(False)
ax.grid(alpha=.15)
ax.legend(loc='lower right', fontsize=10)
save(fig, 'P03b.png')
print('Six frontier exploration diagrams written.')
