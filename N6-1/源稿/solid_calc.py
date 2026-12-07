a = 1.0  # 米，可改为2
N = 16  # 可改为128
positive(a, 'a'); count(N)
solid_rows = []
for n in [N, 2*N, 4*N]:
    t = np.linspace(0, 2*np.pi, n+1)
    x, y = cycloid(t, a)
    _, ym = cycloid((t[:-1]+t[1:])/2, a)
    dx = np.diff(x)
    chord = np.hypot(dx, np.diff(y))
    volume = np.sum(np.pi*ym**2*dx)
    surface = np.sum(np.pi*(y[:-1]+y[1:])*chord)
    wrong_surface = np.sum(np.pi*(y[:-1]+y[1:])*dx)
    solid_rows.append((n, volume, surface, wrong_surface))
table(['段数', '圆盘体积和/立方米', '圆台侧面和/平方米', '误用水平宽度/平方米'], solid_rows)
fig, ax = plt.subplots()
ax.plot([r[0] for r in solid_rows], [r[1]/(5*np.pi**2*a**3) for r in solid_rows], 'o-', label='体积和 / 精确体积')
ax.plot([r[0] for r in solid_rows], [r[2]/(64*np.pi*a*a/3) for r in solid_rows], 's-', label='侧面和 / 精确表面积')
ax.plot([r[0] for r in solid_rows], [r[3]/(64*np.pi*a*a/3) for r in solid_rows], '^--', label='错误宽度结果 / 精确表面积')
ax.axhline(1, color='gray', lw=1)
ax.set(xlabel='分段数', ylabel='与各自精确值的比值'); ax.legend()
plt.tight_layout(); plt.show()
