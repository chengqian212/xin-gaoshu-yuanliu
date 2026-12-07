core_a, core_b = 0.0, float(np.pi)
answer_c1 = None  # 填预测的积分值，改端点后重新填写
assert 0 <= core_a < core_b <= 2*np.pi
exact = math.cos(core_a)-math.cos(core_b)
rows = []
for n in [4, 8, 16, 32]:
    q = midpoint(np.sin, core_a, core_b, n)
    rows.append([n, f"{q:.9f}", f"{abs(q-exact):.3e}"])
table(["矩形段数", "中点和", "与端点差的偏差"], rows)
check("5-2-C1", answer_c1, exact, (core_a, core_b))
