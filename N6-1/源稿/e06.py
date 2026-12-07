a = 1.0
N = 8
answer_length = None  # 填入当前半径下一拱的精确弧长，单位米
positive(a, 'a'); count(N)
length_rows = []
previous = None
for n in [N, 2*N, 4*N]:
    ts = np.linspace(0, 2*np.pi, n+1)
    xs, ys = cycloid(ts, a)
    length = np.hypot(np.diff(xs), np.diff(ys)).sum()
    length_rows.append((n, length, '首行' if previous is None else length-previous))
    previous = length
table(['弦数', '折线长/米', '比上一行增加/米'], length_rows)
fig, ax = plt.subplots()
tt = np.linspace(0, 2*np.pi, 1000); xx, yy = cycloid(tt, a)
ax.plot(xx, yy, color='gray', lw=3, alpha=.4, label='曲线')
xx, yy = cycloid(np.linspace(0, 2*np.pi, N+1), a)
ax.plot(xx, yy, 'o-', color='#286b80', markersize=3, label=f'{N}条弦')
ax.set(xlabel='x / 米', ylabel='y / 米', aspect='equal'); ax.legend()
plt.tight_layout(); plt.show()
numeric_check('6-1-C2', answer_length, 8*a, ('a', float(a)))
