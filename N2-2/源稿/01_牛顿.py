# E01。speed 为横向速度，取 -2 到 2；taus 为正时间增量。
speed = 2.0
taus = [0.1, 0.01, 0.001]
rows = []
for tau in taus:
    dx = speed*tau
    dy = (3+dx)**3-27
    vx, vy = dx/tau, dy/tau
    rows.append((tau, vx, vy, vy/vx if vx != 0 else '无定义'))
table(['时间增量', 'Δx/τ', 'Δy/τ', '两者之比'], rows)
