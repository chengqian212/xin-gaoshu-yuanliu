# 可改omega=1.5、2、2.01 rad/s，比较两种候选形状的残差。
omega = 2.0
guess_shape = None      # A余弦候选，Bt乘正弦候选，C两者都不恒满足
number("omega", omega, 1, 3)
tau = sp.symbols("t", real=True)
om = sp.Rational(str(omega))
candidate_a = sp.cos(om*tau)
candidate_b = tau*sp.sin(2*tau)/4
rows = []
tt = np.linspace(0, 6, 501)
fig, ax = plt.subplots()
for name, xp, col in [("余弦试解", candidate_a, BLUE), ("t乘正弦试解", candidate_b, ORANGE)]:
    residual = sp.diff(xp, tau, 2)+4*xp-sp.cos(om*tau)
    residual = sp.simplify(sp.expand_trig(residual))
    values = np.broadcast_to(sp.lambdify(tau, residual, "numpy")(tt), tt.shape)
    ax.plot(tt, values, color=col, label=name)
    rows.append([name, str(residual), f"{np.max(np.abs(values)):.6f}"])
finish(ax, ylabel="方程残差 / (m/s²)")
table(["候选", "解析残差", "图中最大绝对值"], rows)
print("本实验中的余弦系数固定为1，用来暴露形状相撞；异频时可另求合适的系数。")
check_choice("7-3-C1", guess_shape, "B" if om == 2 else "C", (omega,))
