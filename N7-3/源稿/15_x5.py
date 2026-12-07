# beta=0.7、1.414或1.415 /s；points=41或401，覆盖Ω=0至4 rad/s。
beta = 0.7
points = 41
guess_peak = None    # A存在正频率位移峰；B最大值在静力边界
number("beta", beta, .1, 2)
if isinstance(points, bool) or not isinstance(points, int) or not 21 <= points <= 1001:
    raise ValueError("points须为21至1001的整数")
omega = np.linspace(0, 4, points)
amplitude = response(omega, beta)
j = int(np.argmax(amplitude))
peak = np.sqrt(max(0., 4-2*beta**2))
fig, ax = plt.subplots()
ax.plot(omega, amplitude, ".-", label="网格响应", color=BLUE)
ax.axvline(2, ls="--", color=GREEN, label="无阻尼固有角频率2")
ax.axvline(peak, ls=":", color=ORANGE, label="配方给出的峰")
finish(ax, "外力角频率 Ω / (rad/s)", "稳态位移振幅 R / m")
table(["网格峰频率", "解析峰频率", "定位误差", "一个网格间距", "解析最大振幅/m"],
      [[f"{omega[j]:.6f}", f"{peak:.6f}", f"{abs(omega[j]-peak):.6f}", f"{omega[1]-omega[0]:.6f}", f"{float(response(peak,beta)):.6f}"]])
check_choice("7-3-C2", guess_peak, "A" if beta < np.sqrt(2) else "B", (beta, points))
