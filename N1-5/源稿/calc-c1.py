eps_C1 = "3/10"  # 改为 "1/10"
answer_C1 = None  # 填正有理数字符串
table(['候选 δ', '2δ+δ²'], [(str(d), str(2*d+d*d)) for d in [Fraction(1,20), Fraction(1,10), Fraction(1,5)]])
result_C1 = grade_delta(eps_C1, answer_C1)
save_check('1-5-C1', (eps_C1, answer_C1), result_C1)
fig, ax = plt.subplots(figsize=(7, 3))
for d in [Fraction(1,20), Fraction(1,10), Fraction(1,5)]:
    h_grid = np.linspace(-float(d), float(d), 202)[1:-1]
    errors = abs(2*h_grid+h_grid*h_grid)
    ax.plot(h_grid, errors, label=f'δ={d}，采样最大值 {max(errors):.3f}')
ax.axhline(float(Fraction(eps_C1)), color='C3', ls='--', label='允许误差 ε')
ax.set(xlabel='输入增量 h', ylabel='输出误差', title='采样曲线与精确上界对照')
ax.legend(fontsize=9); plt.tight_layout(); plt.show()
