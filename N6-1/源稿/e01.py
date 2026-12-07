delta = 0.05  # 克，可改为0.005
if not isinstance(delta, Real) or not np.isfinite(delta) or not 0 < delta < 10:
    raise ValueError('delta 请填0至10之间的克数，不含端点。')
circle_mass, arch_mass = 10., 30.03
ratio_low = (arch_mass-delta)/(circle_mass+delta)
ratio_high = (arch_mass+delta)/(circle_mass-delta)
table(['误差上限/克', '面积比下端', '面积比上端', '是否容许3'],
      [(delta, ratio_low, ratio_high, ratio_low <= 3 <= ratio_high)])
fig, ax = plt.subplots(figsize=(8, 2.4))
ax.plot([ratio_low, ratio_high], [0, 0], 'o-', lw=5, label='读数允许的区间')
ax.axvline(3, color='#d27836', ls='--', label='比值3')
ax.set(xlabel='旋轮线区域面积 / 圆面积', yticks=[])
ax.legend(); plt.tight_layout(); plt.show()
