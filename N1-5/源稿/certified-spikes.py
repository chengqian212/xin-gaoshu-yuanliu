eps = 0.2  # 改为0.1，再试0.05；0<eps<1
target_mode = 'irrational'  # 再改为 'rational'，比较 a=1/2
epsilon_exact = Fraction(str(eps))
assert 0 < epsilon_exact < 1 and target_mode in ('irrational', 'rational')
M = math.ceil(1/epsilon_exact)
assert M <= 100, '本实验建议 ε≥0.01，以免枚举过多'
high = sorted({Fraction(p,q) for q in range(1,M+1) for p in range(1,q)})
if target_mode == 'irrational':
    denominator = 10**9
    n = math.isqrt(2*denominator**2)
    lower, upper = Fraction(n,2*denominator), Fraction(n+1,2*denominator)
    # 由正数的平方大小证明 lower < sqrt(2)/2 < upper。
    assert lower**2 < Fraction(1,2) < upper**2
else:
    lower = upper = Fraction(1,2)
distances = [lower-r if r<lower else r-upper if r>upper else Fraction(0) for r in high]
d_lower = min(distances) if distances else min(lower,1-upper)
delta_safe = min(lower, 1-upper, d_lower)/2
table(['M', '候选点数', '距离下界', '安全δ', '未列高度上界'],
      [(M,len(high),str(d_lower),str(delta_safe),str(Fraction(1,M+1)))])
print('候选点为', ', '.join(map(str,high)))
fig, ax = plt.subplots(figsize=(9,2.7))
ax.scatter([float(r) for r in high], np.zeros(len(high)), color='crimson', s=20, label='待避开的候选点')
center = float((lower+upper)/2)
ax.axvspan(float(upper-delta_safe),float(lower+delta_safe), color='mediumpurple',alpha=.3,label='有保证的共同子区间')
ax.axvline(center,color='purple',label='a的位置约值')
ax.set(xlim=(0,1),ylim=(-0.1,0.1),xlabel='x',yticks=[])
ax.legend(loc='upper left', fontsize=8); plt.show()
if delta_safe == 0:
    print('当前候选集包含目标点，本办法不能给出正δ。结合有理点的间断证明解释原因。')
