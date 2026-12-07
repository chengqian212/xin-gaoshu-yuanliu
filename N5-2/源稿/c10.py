sub_a, sub_b = 1.0, 2.0
answer_c2 = None
assert 0 <= sub_a < sub_b <= 2
rows = []
for n in [8, 32, 128]:
    original = midpoint(lambda t: 2*t*np.cos(t*t), sub_a, sub_b, n)
    changed = midpoint(np.cos, sub_a**2, sub_b**2, n)
    wrong = midpoint(np.cos, sub_a, sub_b, n)
    rows.append([n, f"{original:.8f}", f"{changed:.8f}", f"{wrong:.8f}"])
table(["段数", "原变量", "新变量与新端点", "遗漏端点转换"], rows)
check("5-2-C2", answer_c2, math.sin(sub_b**2)-math.sin(sub_a**2), (sub_a, sub_b))
