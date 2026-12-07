eps = 0.001
budget = 8
answer_round = None
integer(budget, 1, 20)
if isinstance(eps, bool) or not isinstance(eps, Real) or not math.isfinite(eps) or not 1e-10 <= eps <= .5:
    raise ValueError('eps 请填写1e-10到0.5之间的实数。')
table(['轮数', '已填面积', '剩余上界', '是否严格达标'],
      [(k,4/3*(1-4.0**(-k)),2*4.0**(-k),Fraction(2,4**k)<Fraction(str(eps))) for k in range(1,budget+1)])
checks['5-1-C1'] = check_round(answer_round, eps, budget)
print(checks['5-1-C1'])
