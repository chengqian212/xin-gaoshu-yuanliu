N = 16  # 只取8、16、32
width = 0.0001  # 半宽，可改为0.02
if N not in (8, 16, 32) or isinstance(N, bool):
    raise ValueError('N 请取8、16、32。')
if not isinstance(width, Real) or not np.isfinite(width) or not .00001 <= width <= .02:
    raise ValueError('width 请填0.00001至0.02。')
center = .42
def hidden_peak(z):
    return 1+np.maximum(1-np.abs(z-center)/width, 0)/width
peak_rows = []
for n in [N, 2*N]:
    nodes = (np.arange(n)+.5)/n
    approx = hidden_peak(nodes).sum()/n
    peak_rows.append((n, approx, abs(approx-2)))
table(['中点数', '中点和', '距精确积分2的误差'], peak_rows)
fig, axes = plt.subplots(1, 2, figsize=(10, 3.5))
for ax, n in zip(axes, [N, 2*N]):
    nodes = (np.arange(n)+.5)/n
    z = np.sort(np.r_[np.linspace(.35, .48, 1000), center-width, center, center+width])
    ax.plot(z, hidden_peak(z), label='带窄峰函数')
    ax.scatter(nodes, hidden_peak(nodes), color='#d27836', s=12, label='采样点')
    ax.set(xlim=(.35, .48), xlabel='参数', ylabel='函数值', title=f'{n}个中点')
axes[0].legend(); plt.tight_layout(); plt.show()
table(['弧长分段数', '下界/米', '上界/米', '区间宽/米'],
      [(n, *length_enclosure(1., n), length_enclosure(1., n)[1]-length_enclosure(1., n)[0])
       for n in [16, 64]])
