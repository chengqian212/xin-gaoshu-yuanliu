a = 1.0  # 米
g = 9.81  # 米每二次方秒，可改为1.62
amplitudes = [0.2, 0.8, 1.5]  # 从谷底量起的角度，均在0至π之间
time_cycloid, time_circle = descent_times(a, g, amplitudes)
table(['释放角/弧度', '旋轮线时间/秒', '圆弧时间/秒'], zip(amplitudes, time_cycloid, time_circle))
fig, ax = plt.subplots()
grid_amp = np.linspace(.05, 2.9, 80)
tc, tr = descent_times(a, g, grid_amp)
ax.plot(grid_amp, tc, label='旋轮线')
ax.plot(grid_amp, tr, label='半径4a的圆弧')
ax.scatter(amplitudes, time_cycloid, color='#19465a'); ax.scatter(amplitudes, time_circle, color='#d27836')
ax.set(xlabel='释放角 / 弧度', ylabel='首次下降时间 / 秒'); ax.legend()
plt.tight_layout(); plt.show()
