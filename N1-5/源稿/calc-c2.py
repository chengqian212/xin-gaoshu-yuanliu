b_C2 = 2  # 改为 -3；有限实常数
answer_C2 = None  # 填你的 a
result_C2 = grade_splice(b_C2, answer_C2)
save_check('1-5-C2', (b_C2, answer_C2), result_C2)
if result_C2['state'] not in ('unanswered', 'invalid'):
    table(['h', '左支 exp(-h)', '右支 a+b*h'],
          [(h, math.exp(-h), float(answer_C2)+b_C2*h) for h in [0.1,0.01,0.001]])
    xl = np.linspace(-0.5, -0.001, 150)
    xr = np.linspace(0, 0.5, 150)
    fig, ax = plt.subplots(figsize=(7, 3))
    ax.plot(xl, np.exp(xl), label='左支 exp(x)')
    ax.plot(xr, float(answer_C2)+b_C2*xr, label='右支 a+bx')
    ax.scatter([0], [1], facecolors='white', edgecolors='royalblue', zorder=3)
    ax.scatter([0], [float(answer_C2)], color='crimson', zorder=4)
    ax.set(xlabel='x', ylabel='输出'); ax.legend(); plt.show()
