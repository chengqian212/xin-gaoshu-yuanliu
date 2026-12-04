"""给两道交互预测题绘制条件图，不显示预测答案。"""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parents[1] / '图示'
plt.rcParams.update({'font.sans-serif': ['Microsoft YaHei', 'SimHei', 'DejaVu Sans'],
                     'axes.unicode_minus': False, 'font.size': 12})
B, O, G = '#2166a5', '#c57527', '#667788'

def finish(fig, name):
    fig.tight_layout()
    fig.savefig(OUT / name, dpi=150, bbox_inches='tight', facecolor='white')
    plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 3.5))
x = np.linspace(1.2, 2.8, 400)
ax.plot(x, x*x, color=B, label='平方曲线')
for h, color in [(-.5, G), (.5, O)]:
    qx, qy = 2+h, (2+h)**2
    ax.plot([2, qx], [4, qy], color=color, lw=2)
    ax.scatter([qx], [qy], color=color, zorder=3)
    ax.annotate('Q，h='+str(h), (qx, qy), xytext=(6, 10), textcoords='offset points', fontsize=10)
ax.scatter([2], [4], color='black', zorder=4)
ax.annotate('P=(2,4)', (2, 4), xytext=(8, -24), textcoords='offset points', fontsize=10)
ax.set(xlabel='x', ylabel='y', title='固定P，把Q分别放在左右两侧')
ax.spines[['top', 'right']].set_visible(False)
ax.grid(alpha=.15)
ax.legend(loc='upper left')
finish(fig, 'Y01.png')

fig, axes = plt.subplots(1, 2, figsize=(10, 3.4), sharex=True, sharey=True)
xl, xr = np.linspace(-.55, 0, 180), np.linspace(0, .55, 180)
for ax, left, title in zip(axes, [xl+1, 2*xl], ['候选左支 y=x+1', '候选左支 y=2x']):
    ax.plot(xl, left, color=O, label='候选左支')
    ax.plot(xr, xr*xr+2*xr+1, color=B, label='给定右支')
    ax.scatter([0], [left[-1]], facecolors='white', edgecolors=O, s=75, zorder=3)
    ax.scatter([0], [1], color=B, s=40, zorder=4)
    ax.set(xlabel='x', title=title)
    ax.spines[['top', 'right']].set_visible(False)
    ax.grid(alpha=.15)
axes[0].set_ylabel('y')
axes[1].legend(loc='upper left', fontsize=9)
fig.suptitle('右支均为 y=x²+2x+1，零点函数值均为1', fontsize=13)
finish(fig, 'Y02.png')
