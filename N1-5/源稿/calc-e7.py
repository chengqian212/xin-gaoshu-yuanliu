n0 = 1  # 改为 100；正整数
rows = []
for n in range(n0, n0+4):
    aa = 1/(math.pi/2+2*n*math.pi)
    bb = 1/(3*math.pi/2+2*n*math.pi)
    rows.append((n, aa, bb, math.sin(1/aa), math.sin(1/bb), 1/aa))
table(['n', 'a_n', 'b_n', 'sin(1/a_n)', 'sin(1/b_n)', '1/a_n'], rows)
table(['n', '特殊采样 x=1/(nπ)', 'sin(1/x)约值'],
      [(n, 1/(n*math.pi), math.sin(n*math.pi)) for n in range(n0,n0+4)])
