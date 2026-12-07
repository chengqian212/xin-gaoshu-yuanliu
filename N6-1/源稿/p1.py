beta = 0.4  # 可改为0、1
a, g = 1., 9.81
amplitudes = [0.2, 0.8, 1.5]
base_time, _ = descent_times(a, g, amplitudes)
rolling_time, _ = descent_times(a, g, amplitudes, beta=beta)
table(['释放角', '质点时间/秒', '含转动时间/秒', '时间比'],
      zip(amplitudes, base_time, rolling_time, rolling_time/base_time))
fig, ax = plt.subplots()
ax.plot(amplitudes, base_time, 'o-', label='质点')
ax.plot(amplitudes, rolling_time, 's--', label=f'β={beta:g}')
ax.set(xlabel='释放角 / 弧度', ylabel='首次下降时间 / 秒'); ax.legend()
plt.tight_layout(); plt.show()
