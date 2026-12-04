d, u_max = -0.125, 0.1
valid(d, -1, 1, 'd'); valid(u_max, 0.01, 0.4, 'u_max')
rows = []
for u in [u_max, u_max/2, u_max/4]:
    q = 1+u/2+d*u*u
    residual = (0.25+2*d)*u*u+d*u**3+d*d*u**4
    rows.append((u, q, residual, residual/u**2))
table(['u', '近似 Q', 'Q²−(1+u)', '平方残差 / u²'], rows)
