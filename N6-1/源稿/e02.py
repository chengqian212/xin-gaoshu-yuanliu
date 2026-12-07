a = 1.0  # 米，正数
theta_stop = 2*np.pi  # 弧度，可改为np.pi
positive(a, 'a')
if not isinstance(theta_stop, Real) or not np.isfinite(theta_stop) or not 0 <= theta_stop <= 2*np.pi:
    raise ValueError('theta_stop 请填0至2π。')
t = np.linspace(0, theta_stop, 1001)
x, y = cycloid(t, a)
point_length = np.hypot(np.diff(x), np.diff(y)).sum()
table(['对象', '累计路程/米'], [('轮心', a*theta_stop), ('白点短弦和', point_length)])
fig, ax = plt.subplots()
ax.plot(x, y, label='白点轨迹')
ax.plot([0, a*theta_stop], [a, a], '--', label='轮心轨迹')
angle = np.linspace(0, 2*np.pi, 200)
ax.plot(a*theta_stop+a*np.cos(angle), a+a*np.sin(angle), color='gray', alpha=.6)
ax.plot([a*theta_stop, x[-1]], [a, y[-1]], color='#d27836', marker='o', label='半径CP')
ax.axhline(0, color='gray', lw=.7)
ax.set(xlabel='x / 米', ylabel='y / 米', aspect='equal')
ax.legend(); plt.tight_layout(); plt.show()
