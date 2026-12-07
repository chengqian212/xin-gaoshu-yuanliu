# 实验2：保持初值相同，比较逐步重算与冻结起点变化率。
x0, y0 = 1.5, .5          # 百只；再试 .5, 1.5
h = .1                   # 年；再试 .05
answer = None            # 7-4-C1，填写一步后的兔子数量
if not (.01 <= h <= .2 and x0 > 0 and y0 > 0):
    raise ValueError("步长请在.01至.2年内，初值须为正。")
start = np.array([x0, y0])
check_value("7-4-C1", answer, x0+h*x0*(1-y0), (x0,y0,h))
t, z = simulate(start, T=1., h=h, method="euler")
frozen = start + t[:,None]*rhs(0, start)
fig, axs = plt.subplots(1, 2, figsize=(9,3.1), layout="constrained")
for j, ax in enumerate(axs):
    ax.plot(t, z[:,j], "o-", ms=3, label="甲：每步重算")
    ax.plot(t, frozen[:,j], "--", label="乙：冻结起点")
    ax.set(xlabel="时间（年）", ylabel=["兔子（百只）","狐狸（百只）"][j])
    ax.legend()
plt.show()
