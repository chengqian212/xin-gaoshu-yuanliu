parts_b = 1.0
answer_c3 = None
assert .5 <= parts_b <= 2
rows = []
exact = (parts_b-1)*math.exp(parts_b)+1
for n in [4, 16, 64]:
    direct = midpoint(lambda t: t*np.exp(t), 0, parts_b, n)
    reduced = parts_b*math.exp(parts_b)-midpoint(np.exp, 0, parts_b, n)
    rows.append([n, f"{direct:.8f}", f"{reduced:.8f}", f"{abs(direct-exact):.3e}", f"{abs(reduced-exact):.3e}"])
table(["段数", "直接求和", "边界项减余项", "直接误差", "拆分后误差"], rows)
check("5-2-C3", answer_c3, exact, (parts_b,))
