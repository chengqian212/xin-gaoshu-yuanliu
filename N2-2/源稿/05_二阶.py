# E12。比较同一y在不同自变量下的二阶变化率。
m, t0 = 2, 1.0
answer = None
assert isinstance(m, int) and 1 <= m <= 4 and .5 <= t0 <= 2
x = t0**m
xp = m*t0**(m-1)
xpp = 0.0 if m == 1 else m*(m-1)*t0**(m-2)
first, second = 2*xp*xp, 2*x*xpp
direct = 2*m*(2*m-1)*t0**(2*m-2)
table(['只保留第一项', '第二项', '两项之和', '直接求导'],
      [(first, second, first+second, direct)])
ts = np.linspace(.5, 2, 100)
plt.plot(ts, 2*m*m*ts**(2*m-2), '--', label='只保留第一项')
plt.plot(ts, 2*m*(2*m-1)*ts**(2*m-2), label='完整二阶导数')
plt.xlabel('t'); plt.ylabel('二阶变化率'); plt.legend(); plt.show()
check('2-2-C3', answer, direct, (m, t0))
