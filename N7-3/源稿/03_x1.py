# k=4或9 N/m；比较两种出发状态。质量固定1 kg。
k = 4.0
number("k", k, 1, 9)
m = 1.0
fig, axes = plt.subplots(1, 2, figsize=(10, 3.2))
rows = []
for x0, v0, label, color in [(1., 0., "右侧静止释放", BLUE), (0., 2., "中心向右推出", ORANGE)]:
    t, x, v = rk4(lambda t,x,v: -k*x/m, 2, .005, x0, v0)
    axes[0].plot(t, x, label=label, color=color)
    axes[1].plot(t, v, label=label, color=color)
    if x0 == 1:
        j = int(np.flatnonzero(x <= 0)[0])
        rows.append([f"{t[j]:.6f}", f"{x[j]:.6f}", f"{v[j]:.6f}", f"{-k*x[j]/m:.6f}"])
for ax, ylabel in zip(axes, ["位移 x / m", "速度 v / (m/s)"]):
    ax.set(xlabel="时间 t / s", ylabel=ylabel); ax.axhline(0, color="gray", lw=.6); ax.grid(alpha=.25); ax.legend()
plt.tight_layout(); plt.show()
table(["首次过中心后的采样时刻/s", "数值位置/m", "数值速度/(m/s)", "数值加速度/(m/s²)"], rows)
print("表中是首次到达中心左侧的采样点，位置和加速度还不恰为0；速度仍明显不为0。")
