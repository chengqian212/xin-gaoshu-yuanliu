fixed_x, n = 0.5, 4
valid(fixed_x, 0.03, 0.8, 'fixed_x'); valid(n, 1, 12, 'n', integer=True)
xs = np.geomspace(0.03, 0.8, 301)
fig, axes = plt.subplots(1, 2, figsize=(9, 3), layout='constrained')
orders = np.arange(1, 13)
axes[0].plot(orders, np.zeros(12), label='各阶 T 的值')
axes[0].axhline(math.exp(-1/fixed_x**2), color='red', label='固定点 F(x)')
axes[0].set_xlabel('阶数'); axes[0].set_ylabel('函数值'); axes[0].legend()
axes[1].plot(xs, -1/(xs**2*np.log(10))-n*np.log10(xs))
axes[1].set_xlabel('|x|'); axes[1].set_ylabel(r'$\log_{10}(F(x)/|x|^n)$'); plt.show()
table(['固定 x', '直接浮点 F(x)', 'log10 F(x)'],
      [(fixed_x, math.exp(-1/fixed_x**2), -1/(fixed_x**2*math.log(10)))])
