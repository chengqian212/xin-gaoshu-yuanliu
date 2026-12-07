a, g, theta_B = .5, 9.8, math.pi
answer = None
if a <= 0 or g <= 0 or not 0 < theta_B <= math.pi:
    raise ValueError('a、g为正，且0<theta_B≤π。')
X, H = (float(z) for z in cycloid(theta_B, a))
T_c = theta_B*math.sqrt(a/g)
T_s = math.sqrt(2*(X*X+H*H)/(g*H))
L_c, L_s = 4*a*(1-math.cos(theta_B/2)), math.hypot(X, H)
table([dict(轨道='直线',路长_m=L_s,到达时间_s=T_s),
       dict(轨道='旋轮线',路长_m=L_c,到达时间_s=T_c)])
t = np.linspace(0, max(T_c, T_s), 301)
q = np.minimum(t/math.sqrt(a/g), theta_B)
x_c, _ = cycloid(q, a)
x_s = X*np.minimum((t/T_s)**2, 1)
fig, ax = plt.subplots()
ax.plot(t, x_s/X, label='直线', color=BLUE)
ax.plot(t, x_c/X, label='旋轮线', color=ORANGE)
ax.set(xlabel='共同物理时间 t / s', ylabel='已完成水平距离 / X')
ax.legend()
plt.show()
grade('7-2-C1', answer, (a, g, theta_B), 'sqrt2')
