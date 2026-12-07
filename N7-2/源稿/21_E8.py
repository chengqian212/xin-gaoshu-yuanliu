b, c, v0, T = .4, .15, 8., 4.
answer = None
if b <= 0 or c < 0 or v0 < 0 or T <= 0:
    raise ValueError('b、T为正，c、v0非负。')
t = np.linspace(0, T, 301)
linear = coast_speed(t, b, 0., v0)
mixed = coast_speed(t, b, c, v0)
table([dict(模型='仅线性阻力',末速度_m_s=linear[-1]),
       dict(模型='线性加平方阻力',末速度_m_s=mixed[-1])])
fig, ax = plt.subplots()
ax.plot(t, linear, label='c=0', color=BLUE)
ax.plot(t, mixed, label=f'c={c:g}', color=ORANGE)
ax.set(xlabel='t / s', ylabel='滑行速度 / (m/s)')
ax.legend()
plt.show()
expected = 'separate' if v0 == 0 else 'reciprocal'
grade('7-2-C4', answer, (b,c,v0,T), expected)
