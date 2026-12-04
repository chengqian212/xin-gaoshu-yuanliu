x, epsilon, max_terms = 0.3, 1e-6, 6
answer_m = None
valid(x, -1.2, 1.2, 'x'); valid(epsilon, 1e-12, 0.1, 'epsilon')
valid(max_terms, 1, 6, 'max_terms', integer=True)
budget = Fraction(str(epsilon))
rows = [(m, float(sin_poly(x, m)), float(bound(x, m)), bound(x, m) <= budget)
        for m in range(1, max_terms+1)]
table(['非零项数 m', '多项式数值', '可证明上界', '上界≤预算'], rows)
minimum = next((m for m in range(1, max_terms+1) if bound(x, m) <= budget), -1)
check('3-3-C2', answer_m, minimum, tolerance=0, integer=True, case=(x, epsilon, max_terms))
