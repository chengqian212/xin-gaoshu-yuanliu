# 可改noise=0、0.002、0.01 m；固定随机种子便于重跑比较。
noise = 0.002
seed = 7
number("noise", noise, 0, .01)
if not isinstance(seed, int) or isinstance(seed, bool) or not 0 <= seed <= 999:
    raise ValueError("seed须为0至999的整数")
ttest = np.linspace(0, 6, 1201)
xtest = free_motion(ttest, .2, .7, .3)
vtest = free_velocity(ttest, .2, .7, .3)
atest = -4*xtest-.4*vtest
rows = []
fig, ax = plt.subplots()
for h, col in [(.04, BLUE), (.02, ORANGE), (.01, GREEN)]:
    t = np.arange(0, 6+h/2, h)
    xtrue = free_motion(t, .2)
    rng = np.random.default_rng(seed)
    xobs = xtrue+noise*rng.standard_normal(len(t))
    xm = xobs[1:-1]
    vm = (xobs[2:]-xobs[:-2])/(2*h)
    am = (xobs[2:]-2*xobs[1:-1]+xobs[:-2])/h**2
    p, q = np.linalg.lstsq(np.column_stack([xm,vm]), am, rcond=None)[0]
    test_rmse = np.sqrt(np.mean((p*xtest+q*vtest-atest)**2))
    rows.append([h, f"{p:.6f}", f"{q:.6f}", f"{test_rmse:.6f}"])
    ax.plot(t[1:-1], am, color=col, alpha=.65, label=f"h={h:g} s")
finish(ax, ylabel="估计加速度/(m/s²)")
table(["采样间隔/s", "拟合p /s²", "拟合q /s", "独立测试加速度RMSE/(m/s²)"], rows)

print("下面另检验候选模型遗漏三次项时的幅度依赖，使用无噪声的精确加速度。")
rows_amplitude = []
for amplitude in [.1, 1.]:
    t, x, v = rk4(lambda t,x,v: -4*x-.4*v-x**3, 6, .005, amplitude, 0.)
    acceleration = -4*x-.4*v-x**3
    p, q = np.linalg.lstsq(np.column_stack([x,v]), acceleration, rcond=None)[0]
    residual = p*x+q*v-acceleration
    rows_amplitude.append([amplitude, f"{p:.6f}", f"{q:.6f}", f"{np.sqrt(np.mean(residual**2)):.6f}"])
table(["初始幅度/m", "拟合p /s²", "拟合q /s", "训练加速度RMSE/(m/s²)"], rows_amplitude)
