a, n = 0.0, 3
answer_c3 = None
valid(a, -1, 1, 'a'); valid(n, 1, 7, 'n', integer=True)
cs = coefficients(a, n)
table(['k', '中心处的 k 阶导数', '除以 k! 后的系数'],
      [(k, cs[k]*math.factorial(k), cs[k]) for k in range(n+1)])
xs = np.linspace(-1.5, 1.5, 401)
plt.figure(figsize=(8, 3)); plt.plot(xs, np.sin(xs), label='sin x')
plt.plot(xs, np.polynomial.polynomial.polyval(xs-a, cs), label=f'T{n}，中心 {a:g}')
plt.scatter([a], [math.sin(a)], color='red'); plt.xlabel('x / 弧度'); plt.legend(); plt.show()
check('3-3-C1', answer_c3, -1/6)
