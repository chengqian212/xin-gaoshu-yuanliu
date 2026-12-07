x0 = 1.5  # 右端点，无量纲；0.2—2，默认1.5
assert 0.2 <= x0 <= 2
rows = []
for n in [4, 16, 64]:
    width = x0 / n
    left = sum((k * width)**2 * width for k in range(n))
    right = sum((k * width)**2 * width for k in range(1, n + 1))
    rows.append([n, f"{left:.8f}", f"{right:.8f}"])
table(["段数", "左端点矩形和", "右端点矩形和"], rows)
print(f"右端高度 f(x0)={x0*x0:.8f}；待比较的面积数值 x0³/3={x0**3/3:.8f}")
