xs = [0, 1, 2]  # 可改为 [-1, 1, 3]
rows = [(x, sorted({x, 1}), len({x, 1})) for x in xs]
table(['x', '全部 y', '不同输出数'], rows)
fig, ax = plt.subplots(figsize=(7, 3))
xx = np.linspace(min(xs)-0.5, max(xs)+0.5, 200)
ax.plot(xx, xx, label='y=x'); ax.axhline(1, color='orange', label='y=1')
for x in xs:
    ax.axvline(x, color='gray', lw=0.7, ls=':')
    ax.scatter([x]*len({x, 1}), sorted({x, 1}), color='crimson', zorder=3)
ax.set(xlabel='输入 x', ylabel='允许的输出 y'); ax.legend(); plt.show()
