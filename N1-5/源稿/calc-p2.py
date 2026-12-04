w = 0.2  # 改为0.02，再试0.002；0<w≤1
assert 0 < w <= 1
grid = np.unique(np.r_[np.linspace(-1, 1, 4001), [-w, -w/2, 0, w/2, w]])
target = np.where(grid < 0, -1, 1)
ramp = np.clip(grid/w, -1, 1)
error = np.abs(ramp-target)
fig, axes = plt.subplots(1, 2, figsize=(10, 3))
axes[0].plot(grid, ramp, label='连续折线 u_w')
axes[0].plot([-1, 0], [-1, -1], color='gray', ls='--')
axes[0].plot([0, 1], [1, 1], color='gray', ls='--', label='目标阶跃')
axes[0].set(xlim=(-0.3,0.3), ylim=(-1.2,1.2), xlabel='x', ylabel='函数值')
axes[0].legend()
axes[1].plot(grid, error)
axes[1].set(xlim=(-0.3,0.3), ylim=(0,1.1), xlabel='x', ylabel='绝对误差')
plt.tight_layout(); plt.show()
table(['w', '网格最大误差', '三角面积给出的平均误差'], [(w, error.max(), w/2)])
table(['x', 'u_w(x)', '与阶跃的误差'],
      [(x, np.clip(x/w,-1,1), abs(np.clip(x/w,-1,1)-(-1 if x<0 else 1)))
       for x in [-w,-w/2,0,w/2,w]])
