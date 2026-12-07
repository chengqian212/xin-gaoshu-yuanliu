r, d = .3, .8                 # 中间点C=(rX,d)，d以m计
X, H, g = math.pi/2, 1., 9.8
points, lengths, times = broken_path(r, d, X, H, g)
straight_length = math.hypot(X, H)
straight_time = math.sqrt(2*(X*X+H*H)/(g*H))
table([dict(轨道='直线',路长_m=straight_length,用时_s=straight_time),
       dict(轨道='折线',路长_m=lengths.sum(),用时_s=times.sum())])
table([dict(路段='AC',路长_m=lengths[0],用时_s=times[0]),
       dict(路段='CB',路长_m=lengths[1],用时_s=times[1])])
fig, ax = plt.subplots()
ax.plot([0, X], [0, H], label='直线', color=BLUE)
ax.plot(points[:, 0], points[:, 1], 'o-', label='折线', color=ORANGE)
ax.invert_yaxis()
ax.set(xlabel='x / m', ylabel='向下深度 y / m')
ax.legend()
plt.show()
