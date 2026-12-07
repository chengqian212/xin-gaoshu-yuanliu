x = 1.0
scale = 1.0
assert 0.5 <= x <= 1.5 and scale in (0.5, 1.0)
hs = scale*np.array([-0.2, -0.05, -0.01, 0.01, 0.05, 0.2])
quotients = x*x + x*hs + hs*hs/3  # 由三次式展开，避免两个接近的数相减
table(["h", "平均高度=割线斜率", "与 x² 的差"],
      [[f"{h:.4f}", f"{q:.8f}", f"{q-x*x:+.8f}"] for h, q in zip(hs, quotients)])
h = float(hs[-1])
xx = np.linspace(0, 2, 400)
fig, axes = plt.subplots(1, 2, figsize=(9, 3.2))
axes[0].plot(xx, xx**2); axes[0].fill_between(xx, 0, xx**2, where=(xx>=x)&(xx<=x+h), color="orange", alpha=.5)
axes[0].set(title="窄条", xlabel="t", ylabel="f(t)")
axes[1].plot(xx, xx**3/3)
axes[1].plot([x, x+h], [x**3/3, (x+h)**3/3], "o-", color="orange", label="割线")
axes[1].set(title="面积曲线", xlabel="x", ylabel="A(x)")
axes[1].legend(); fig.tight_layout(); plt.show()
