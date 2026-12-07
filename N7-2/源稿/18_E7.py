b_values = [.5, 1.]
observation_time, fraction, g = 3., .95, 9.8
answer = None
if min(b_values) <= 0 or observation_time <= 0 or not 0 < fraction < 1:
    raise ValueError('b、观察时刻须为正，比例须在0与1之间。')
rows = []
t = np.linspace(0, 8, 301)
fig, axes = plt.subplots(1, 2, figsize=(9, 3.3))
for b in b_values:
    terminal = g/b
    v = fall_speed(t, b, g)
    rows.append(dict(b_s_inv=b,自身极限_m_s=terminal,
                     观察时刻速度_m_s=float(fall_speed(observation_time,b,g)),
                     达到所选比例时间_s=-math.log1p(-fraction)/b))
    axes[0].plot(t, v, label=f'b={b:g}')
    axes[1].plot(t, v/terminal, label=f'b={b:g}')
axes[0].set(xlabel='t / s', ylabel='实际速度 / (m/s)')
axes[1].set(xlabel='t / s', ylabel='速度 / 自身极限')
axes[1].axhline(fraction, color='gray', ls='--')
for ax in axes:
    ax.legend()
table(rows)
plt.show()
grade('7-2-C3', answer, (tuple(b_values),observation_time,fraction,g), 'both')
