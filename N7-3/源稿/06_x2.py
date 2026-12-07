# 可改 v0=0或2 m/s；k=4或9 N/m；改完后重新预测。
v0 = 0.0
k = 4.0
answer_period = None    # 预测的周期/s，绝对误差不超过0.001 s
number("v0", v0, -2, 2); number("k", k, 1, 9)
m, x0 = 1.0, 1.0
w0 = math.sqrt(k/m); T = 2*np.pi/w0
t = np.linspace(0, 10, 1801)
fig, ax = plt.subplots()
for speed, col in [(0., ORANGE), (v0, BLUE)]:
    ax.plot(t, free_motion(t, 0, x0, speed, w0), label=f"v0={speed:g} m/s", color=col)
finish(ax)
print(f"当前 k={k:g} N/m；周期 {T:.6f} s；振幅 {math.hypot(x0,v0/w0):.6f} m。")
check_number("Q7-3a", answer_period, T, .001, (v0, k))
