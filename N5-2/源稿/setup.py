import math
from numbers import Real
import numpy as np
import matplotlib.pyplot as plt
from IPython.display import display, Markdown

plt.rcParams.update({"font.sans-serif": ["Microsoft YaHei", "SimHei", "DejaVu Sans"],
                     "axes.unicode_minus": False, "figure.dpi": 110})
answers = {}

def table(headers, rows):
    display(Markdown("| " + " | ".join(headers) + " |\n|" + "---|"*len(headers)
                     + "\n" + "\n".join("| " + " | ".join(map(str, r)) + " |" for r in rows)))

def midpoint(f, a, b, n):
    n = int(n)
    points = a + (np.arange(n) + 0.5)*(b-a)/n
    return float(np.sum(f(points))*(b-a)/n)

def check(pid, value, expected, params, tol=1e-6):
    if value is None:
        status = "未作答"
    elif isinstance(value, bool) or not isinstance(value, Real) or not math.isfinite(float(value)):
        status = "请填有限实数"
    else:
        status = "数据通过" if abs(float(value)-expected) <= tol else "请再核对"
    answers[pid] = (status, params)
    print(pid, status, "（绝对容差", tol, "）")

def finish():
    for pid, params in [("5-2-C1", (core_a, core_b)), ("5-2-C2", (sub_a, sub_b)),
                        ("5-2-C3", (parts_b,))]:
        old = answers.get(pid)
        print(pid, "未作答" if old is None else
              (old[0] if old[1] == params else "参数已改变，请重跑本题并重新核对答案"))
    print("数据检查只覆盖 C1、C2、C3。其余预测、解释和前沿探索请用折叠说明自查。")
