h = 0.1  # 改为 0.01；保持 0<h<0.4，使平方函数的采样留在 [1,2]
assert 0 < h < 0.4
root = math.sqrt(2)  # 浮点近似；精确零点由正文代数核实
table(['偏移 t', '平方函数输入 √2+t（约值）', 'x²-2', '阶跃输入 t', 's(t)'],
      [(t, root+t, (root+t)**2-2, t, -1 if t < 0 else 1)
       for t in [-h, 0, h]])
fig, axes = plt.subplots(1, 2, figsize=(9, 3))
x = np.linspace(1, 2, 301)
axes[0].plot(x, x*x-2); axes[0].set_title('x²−2 在 [1,2]')
axes[1].plot([-1, 0], [-1, -1]); axes[1].plot([0, 1], [1, 1])
axes[1].scatter([0], [-1], facecolors='white', edgecolors='C0', zorder=5)
axes[1].scatter([0], [1], c='C0', zorder=5); axes[1].set_title('阶跃函数在 [−1,1]')
for ax in axes:
    ax.axhline(0, color='gray', lw=.7); ax.grid(alpha=.2); ax.set_xlabel('x')
plt.tight_layout(); plt.show()
