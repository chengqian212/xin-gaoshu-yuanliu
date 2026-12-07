eps = 0.0  # 可改为0.5、1
a, g = 1., 9.81
if not isinstance(eps, Real) or not np.isfinite(eps) or not 0 <= eps <= 1:
    raise ValueError('eps 请填0至1。')
amplitudes_s = np.array([.2, .5, 1., 2.])*a
alpha = (np.arange(2000)+.5)*np.pi/4000
perturbed_time = np.array([2*np.sqrt(a/g)*np.sum(1/np.sqrt(1+eps*s0*s0/(16*a*a)*(1+np.sin(alpha)**2)))*np.pi/4000 for s0 in amplitudes_s])
baseline, _ = descent_times(a, g, [.2])
table(['释放弧长/米', '下降时间/秒', '与未扰动时间之比'],
      zip(amplitudes_s, perturbed_time, perturbed_time/baseline[0]))
fig, axes = plt.subplots(1, 2, figsize=(10, 3.5))
ss = np.linspace(0, 2*a, 300)
axes[0].plot(ss, ss**2/(8*a), label='二次高度')
axes[0].plot(ss, ss**2/(8*a)+eps*ss**4/(128*a**3), '--', label='加入四次项')
axes[0].set(xlabel='s / 米', ylabel='高度 / 米'); axes[0].legend()
axes[1].plot(amplitudes_s/a, perturbed_time/baseline[0], 'o-')
axes[1].set(xlabel='释放弧长 / a', ylabel='与未扰动时间之比')
plt.tight_layout(); plt.show()
