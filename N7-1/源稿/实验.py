# %% setup
import math
import numbers
import numpy as np
import matplotlib.pyplot as plt
from IPython.display import display, Markdown

plt.rcParams.update({"font.sans-serif": ["Microsoft YaHei", "DejaVu Sans"],
                     "axes.unicode_minus": False, "figure.figsize": (9, 3.5),
                     "axes.grid": True, "grid.alpha": 0.2})
checks = {}


def show_table(rows, columns):
    def fmt(v):
        return f"{v:.10f}" if isinstance(v, (float, np.floating)) else str(v)
    lines = ["|" + "|".join(columns) + "|", "|" + "|".join(["---"] * len(columns)) + "|"]
    lines += ["|" + "|".join(map(fmt, row)) + "|" for row in rows]
    display(Markdown("\n".join(lines)))


def height(a, x):
    # 与a*(cosh(x/a)-1)相等，浅垂时避免相近数相减。
    return 2 * a * np.sinh(np.asarray(x) / (2 * a)) ** 2


def numeric_check(pid, parameters, answer, expected, atol):
    if answer is None:
        state = "未作答"
    elif isinstance(answer, (bool, np.bool_)) or not isinstance(answer, numbers.Real):
        state = "输入无效：请输入有限实数"
    elif not math.isfinite(float(answer)):
        state = "输入无效：请输入有限实数"
    elif abs(float(answer) - expected) <= atol:
        state = "数据通过"
    else:
        state = "需要再核对"
    checks[pid] = {"parameters": tuple(parameters), "state": state}
    print(pid, state)


def solve_chain(d, total_length):
    """解sinh(z)/z=L/(2d)，z=d/a；有限输入范围内用二分法。"""
    if not (math.isfinite(d) and 0.5 <= d <= 2 and math.isfinite(total_length)):
        raise ValueError("半跨需为0.5至2米，链长需为有限数。")
    if total_length < 2 * d:
        return {"state": "链长不足", "a": None}
    if total_length == 2 * d:
        return {"state": "拉直极限：没有有限拉力的下垂解", "a": None}
    if total_length > 4 * d:
        raise ValueError("本实验的下垂链长限制为直线距离的2倍以内。")
    target = total_length / (2 * d)
    lo, hi = 0.0, 4.0  # sinh(4)/4 > 2，覆盖本实验允许的目标比值。
    for _ in range(70):
        mid = (lo + hi) / 2
        ratio = math.sinh(mid) / mid if mid else 1.0
        if ratio < target:
            lo = mid
        else:
            hi = mid
    a = d / ((lo + hi) / 2)
    return {"state": "正常悬挂", "a": a, "length_check": 2 * a * math.sinh(d / a)}


def polygon_shapes(n):
    """同一对端点下的等长12节折线，以及每节再分成两段的表示。"""
    if n not in (12, 24):
        raise ValueError("N只取12或24。")
    total, count = 2.4, 12
    ell = total / count
    dx = 2.0 / count
    dy = math.sqrt(ell ** 2 - dx ** 2)
    signs_a = [-1] * 6 + [1] * 6
    signs_b = [-1, 1] * 6
    shapes = {}
    for name, signs in [("A", signs_a), ("B", signs_b)]:
        vertices = [np.array([-1.0, 0.0])]
        for sign in signs:
            start = vertices[-1].copy()
            delta = np.array([dx, sign * dy])
            for j in range(1, n // count + 1):
                vertices.append(start + delta * j / (n // count))
        shapes[name] = np.array(vertices)
    shapes["C"] = shapes["A"].copy()
    shapes["C"][:, 1] *= 1.2
    return shapes


def polygon_metrics(vertices, n, w=1.0):
    lengths = np.linalg.norm(np.diff(vertices, axis=0), axis=1)
    centers_y = (vertices[1:, 1] + vertices[:-1, 1]) / 2
    end_error = max(np.linalg.norm(vertices[0] - [-1, 0]), np.linalg.norm(vertices[-1] - [1, 0]))
    valid = bool(end_error <= 1e-10 and np.max(np.abs(lengths - 2.4 / n)) <= 1e-10)
    return lengths.sum(), end_error, np.max(np.abs(lengths - 2.4 / n)), float(np.sum(w * lengths * centers_y)), valid

# %% exp02
# 只改这三项：a02和r02的单位为米，answer_gap的单位也为米。
a02, r02 = 1.0, 1.0
answer_gap = None
if not (0.25 <= a02 <= 2 and 0.1 <= r02 <= 1 and r02 / a02 <= 1.5):
    raise ValueError("请取0.25<=a02<=2、0.1<=r02<=1，并保持r02/a02<=1.5。")

rows = []
for radius in (r02, r02 / 2, r02 / 4):
    gap = float(height(a02, radius) - radius ** 2 / (2 * a02))
    rows.append([radius, gap])
show_table([[radius, float(height(a02, radius)), radius**2/(2*a02), gap]
            for radius, gap in rows],
           ["半范围 r（米）", "右端悬链线高度（米）", "右端抛物线高度（米）", "最大高度差（米）"])
xx = np.linspace(-r02, r02, 501)
fig, axes = plt.subplots(1, 2, figsize=(10, 3.6))
axes[0].plot(xx, height(a02, xx), label="悬链线")
axes[0].plot(xx, xx ** 2 / (2 * a02), "--", label="抛物线")
axes[0].set(xlabel="x / m", ylabel="y / m")
axes[0].legend()
axes[1].plot(xx, height(a02, xx) - xx ** 2 / (2 * a02))
axes[1].set(xlabel="x / m", ylabel="高度差 / m")
plt.tight_layout()
plt.show()
numeric_check("7-1-C1", (a02, r02), answer_gap, rows[0][1], atol=1e-8)

# %% exp04
# a04单位为米；先取1，再改成2。
a04 = 1.0
if a04 not in (1, 2):
    raise ValueError("本次比较a04只取1或2米。")
rows = []
for x in (0.0, 0.5, 1.0):
    slope_c = math.sinh(x / a04)
    left_c = math.cosh(x / a04) / a04
    right_c = math.sqrt(1 + slope_c ** 2) / a04
    left_q = 1 / a04
    right_q = math.sqrt(1 + (x / a04) ** 2) / a04
    rows += [["悬链线", x, left_c, right_c, left_c - right_c],
             ["抛物线", x, left_q, right_q, left_q - right_q]]
show_table(rows, ["曲线", "位置 x（米）", "斜率变化率", "受力关系给出的值", "左边减右边"])

# %% exp07
# d是半跨(m)，w是每米重量(N/m)，L_values是要比较的总链长(m)。
d, w = 1.0, 1.0
L_values = [2.1, 2.4, 3.0]
if not (0.5 <= d <= 2 and 0.5 <= w <= 5):
    raise ValueError("半跨d取0.5至2米，每米重量w取0.5至5牛每米。")
rows = []
fig, ax = plt.subplots()
xx = np.linspace(-d, d, 301)
for total_length in L_values:
    result = solve_chain(d, total_length)
    if result["a"] is None:
        rows.append([total_length, result["state"], "—", "—", "—", "—"])
        continue
    aa = result["a"]
    yy = height(aa, xx) - height(aa, d)
    rows.append([total_length, result["state"], aa, float(height(aa, d)), aa * w,
                 result["length_check"] - total_length])
    ax.plot(xx, yy, label=f"L={total_length:g} m")
show_table(rows, ["链长 / m", "结论", "a / m", "下垂量 / m", "水平拉力 / N", "算回链长与给定值之差（米）"])
ax.scatter([-d, d], [0, 0], color="black")
if ax.lines:
    ax.legend()
ax.set(xlabel="x / m", ylabel="y / m")
plt.tight_layout()
plt.show()
# 固定当前半跨，比较长为直线距离1.2倍的链；只改变每米重量。
fixed = solve_chain(d, 2.4 * d)
aa = fixed["a"]
show_table([[2.4 * d, w, aa, float(height(aa, d)), aa * w],
            [2.4 * d, 2 * w, aa, float(height(aa, d)), 2 * aa * w]],
           ["固定链长 / m", "每米重量（牛每米）", "a / m", "下垂量 / m", "水平拉力 / N"])

# %% exp09
# x09与C09为无量纲数；答案是当前x09处的斜率。
x09, C09 = math.e, 0.0
answer_slope = None
if not (0.5 <= x09 <= 4 and -2 <= C09 <= 2):
    raise ValueError("请保持0.5<=x09<=4，-2<=C09<=2。")
rows = []
for position in (0.5, 1.0, x09, 4.0):
    u = math.log(position) + C09
    right = 1 + u
    correct = u + 1
    incomplete = 1.0
    rows.append([position, right, correct, correct - right, incomplete, incomplete - right])
show_table(rows, ["位置", "原方程要求的斜率", "完整求导得到的斜率", "完整求导与原方程之差", "漏掉第一项时的斜率", "漏项结果与原方程之差"])
numeric_check("7-1-C3", (x09, C09), answer_slope, math.log(x09) + C09 + 1, atol=1e-5)

# %% completion
current_parameters = {
    "7-1-C1": (a02, r02) if "a02" in globals() and "r02" in globals() else None,
    "7-1-C3": (x09, C09) if "x09" in globals() and "C09" in globals() else None,
}
rows = []
for task in ("7-1-C1", "7-1-C3"):
    result = checks.get(task)
    if result is None:
        state = "尚未运行"
    elif result["parameters"] != current_parameters[task]:
        state = "参数已改变，请重新运行对应实验"
    else:
        state = result["state"]
    rows.append([task, state])
show_table(rows, ["填写记录", "当前状态"])
print("汇总只覆盖两项数据核对；理由与前沿探索请按折叠说明自查。")

# %% p5_experiment
# N只取12或24；24是把给出的同一12节形状每节再分为两段。
N = 12
shapes = polygon_shapes(N)
fig, axes = plt.subplots(1, 3, figsize=(11, 3), sharex=True, sharey=True)
rows = []
for ax, (name, vertices) in zip(axes, shapes.items()):
    ax.plot(vertices[:, 0], vertices[:, 1], "o-", markersize=3)
    ax.set(title=f"形状{name}", xlabel="x / m", ylabel="y / m", ylim=(-0.9, 0.1))
    total, end_error, segment_error, energy, valid = polygon_metrics(vertices, N)
    rows.append([name, total, end_error, segment_error, "符合" if valid else "不符合", energy])
plt.tight_layout()
plt.show()
show_table(rows, ["形状", "总长 / m", "端点误差 / m", "最大链节长度误差 / m", "是否同一根链", "势能 / J"])
print("先按长度条件选出可比较的形状，再解释能量高低；C不满足同长条件。")
