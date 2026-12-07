a = 1.0  # 米，可改为2
N = 8  # 可改为64、128
answer_area = None  # 填入你算得的当前a下面积，单位平方米
positive(a, 'a'); count(N)
area_rows = []
for n in [N, 2*N, 4*N]:
    ts = np.linspace(0, 2*np.pi, n+1)
    xs, ys = cycloid(ts, a)
    widths = np.diff(xs)
    left_sum = np.sum(ys[:-1]*widths)
    right_sum = np.sum(ys[1:]*widths)
    area_rows.append((n, left_sum, right_sum, abs(left_sum-3*np.pi*a*a)))
table(['条数', '左端和/平方米', '右端和/平方米', '左端和绝对误差'], area_rows)
ts = np.linspace(0, 2*np.pi, N+1)
xs, ys = cycloid(ts, a)
fig, ax = plt.subplots()
ax.bar(xs[:-1], ys[:-1], width=np.diff(xs), align='edge', color='#8cc7ce', edgecolor='white', alpha=.8)
tt = np.linspace(0, 2*np.pi, 1000); xx, yy = cycloid(tt, a)
ax.plot(xx, yy, color='#19465a')
ax.set(xlabel='x / 米', ylabel='y / 米', aspect='equal')
plt.tight_layout(); plt.show()
numeric_check('6-1-C1', answer_area, 3*np.pi*a*a, ('a', float(a)))
