b, v0, g, T = .5, 0., 9.8, 4.
offsets, n = [0., 5.], 80
if b <= 0 or T <= 0 or not isinstance(n,int) or n < 2:
    raise ValueError('b、T须为正，n为至少2的整数。')
t = np.linspace(0, T, n+1)
v = fall_speed(t, b, g, v0)
displacement = cumulative_trapezoid(v, t, initial=0)
fig, axes = plt.subplots(1, 2, figsize=(9, 3.3))
axes[0].plot(t, v, color=BLUE)
axes[0].set(xlabel='t / s', ylabel='共同的速度 / (m/s)')
for s0 in offsets:
    axes[1].plot(t, s0+displacement, label=f'初位置{s0:g} m')
axes[1].set(xlabel='t / s', ylabel='向下位置 s / m')
axes[1].legend()
table([dict(初位置_m=s0,梯形累计末位置_m=s0+displacement[-1],
            解析末位置_m=float(fall_position(T,b,g,v0,s0))) for s0 in offsets])
plt.show()
