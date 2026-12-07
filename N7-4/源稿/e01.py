# 实验1：只改狐狸数量，比较同一兔量的增长与损失。
x0 = 1.5
fox_counts = [.5, 1.5]       # 百只；再试 [.8, 1.2]
if x0 <= 0 or np.any(np.asarray(fox_counts) <= 0):
    raise ValueError("请输入正数量。")
rows = [[y, x0, x0*y, -y, x0*y] for y in fox_counts]
fig, axs = plt.subplots(1, 2, figsize=(9, 3.2), layout="constrained")
pos = np.arange(len(fox_counts))
for ax, gains, losses, title in [
    (axs[0], [x0]*len(pos), x0*np.array(fox_counts), "兔子"),
    (axs[1], x0*np.array(fox_counts), np.array(fox_counts), "狐狸")]:
    ax.bar(pos-.16, gains, .32, label="增长", color=BLUE)
    ax.bar(pos+.16, losses, .32, label="损失", color=ORANGE)
    ax.set(xticks=pos, xticklabels=[f"狐狸{y:g}百只" for y in fox_counts],
           ylabel="变化量（百只/年）", title=title)
    ax.legend()
plt.show()
display(table([[y, *rhs(0, (x0, y))] for y in fox_counts],
              columns=["狐狸数量", "兔子净变化率", "狐狸净变化率"]))
