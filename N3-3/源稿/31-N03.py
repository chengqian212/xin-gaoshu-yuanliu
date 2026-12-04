x = 1.0
valid(x, -2, 2, 'x')
M = math.exp(max(0, x))
table(['目标 x', '实际误差核对', '只取 M=1 的候选界', '整段 M', '合法界'],
      [(x, abs(math.expm1(x)-x), x*x/2, M, M*x*x/2)])
ts = np.linspace(min(0, x), max(0, x), 201)
plt.figure(figsize=(8, 3)); plt.plot(ts, np.exp(ts), label='二阶导数 exp(t)')
plt.axhline(1, color='gray', linestyle=':', label='中心处的值')
plt.xlabel('中心至目标的 t'); plt.legend(); plt.show()
