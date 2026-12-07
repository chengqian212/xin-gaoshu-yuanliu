# 比较同一初值下的三类阻尼。sample_time=0.5、4或8 s；v0=0或−6 m/s。
sample_time = 4.0
v0 = 0.0
number("sample_time", sample_time, 0, 8); number("v0", v0, -8, 2)
t = np.linspace(0, 8, 1601)
fig, ax = plt.subplots()
rows = []
for beta, color in [(.5, BLUE), (2., ORANGE), (3., GREEN)]:
    roots = np.roots([1, 2*beta, 4])
    x = free_motion(t, beta, 1., v0)
    ax.plot(t, x, label=f"β={beta:g} /s", color=color)
    rows.append([beta, "，".join(f"{r:.4g}" for r in roots), f"{float(free_motion(sample_time,beta,1.,v0)):.7f}"])
ax.axvline(sample_time, c="gray", ls="--", label=f"比较时刻 {sample_time:g} s")
finish(ax)
table(["β /s", "两特征根 /s", "指定时刻位移/m"], rows)
print("比较离中心的远近，请看位移绝对值；整个返回过程不能只由某一个时刻决定。")
