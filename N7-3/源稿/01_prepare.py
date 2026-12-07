# 先运行本格，再按阅读顺序运行实验。公共导入只集中在这里。
import math
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import sympy as sp
from IPython.display import display, Markdown, Video

plt.rcParams.update({"font.sans-serif": ["Microsoft YaHei", "DejaVu Sans"],
                     "axes.unicode_minus": False, "font.size": 11,
                     "figure.figsize": (10, 3.4), "figure.dpi": 110})
BLUE, ORANGE, GREEN = "#186a8d", "#ba5b2d", "#527447"
RESULTS = {}

def number(name, value, low, high):
    if isinstance(value, (bool, str)) or not np.isscalar(value) or not np.isrealobj(value):
        raise ValueError(f"{name} 请填一个有限数值")
    if not np.isfinite(value) or not low <= value <= high:
        raise ValueError(f"{name} 须在 {low} 到 {high} 之间")
    return float(value)

def table(headers, rows):
    lines = [" | ".join(map(str, headers)), " | ".join(["---"] * len(headers))]
    lines += [" | ".join(map(str, row)) for row in rows]
    display(Markdown("\n".join(lines)))

def check_choice(pid, answer, expected, fingerprint):
    """当前参数重跑时替换旧状态；空白、非法、错误分别记录。"""
    if answer is None or (isinstance(answer, str) and answer == ""):
        state = "未作答"
    elif not isinstance(answer, str) or answer.upper() not in ("A", "B", "C"):
        state = "输入无效"
    else:
        state = "已通过" if answer.upper() == expected else "待修正"
    RESULTS[pid] = {"state": state, "parameters": tuple(fingerprint), "answer": answer}
    print(f"{pid}　{state}。数值/选项核对不替代解释自查。")
    return state

def check_number(pid, answer, expected, tolerance, fingerprint):
    if answer is None or (isinstance(answer, str) and answer == ""):
        state = "未作答"
    elif isinstance(answer, (bool, str)) or not np.isscalar(answer) or not np.isrealobj(answer) or not np.isfinite(answer):
        state = "输入无效"
    else:
        state = "已通过" if abs(float(answer) - expected) <= tolerance else "待修正"
    RESULTS[pid] = {"state": state, "parameters": tuple(fingerprint), "answer": answer}
    print(f"{pid}　{state}；绝对容差 {tolerance:g}。解释请对照折叠提示。")
    return state

def free_motion(t, beta, x0=1., v0=0., omega0=2.):
    """解析自由解，支持正、零、负有效阻尼；近重根用连续的实函数表达。"""
    t = np.asarray(t, dtype=float)
    delta = (beta - omega0) * (beta + omega0)
    if delta == 0:
        return np.exp(-beta*t) * (x0 + (v0 + beta*x0)*t)
    if delta < 0:
        w = math.sqrt(-delta)
        return np.exp(-beta*t) * (x0*np.cos(w*t) + (v0+beta*x0)*t*np.sinc(w*t/np.pi))
    w = math.sqrt(delta)
    # sinh(w*t)/w 在 w→0 时趋于 t，避免两个巨大系数相减。
    z = w*t
    ratio = np.where(np.abs(z) < 1e-5, 1+z*z/6+z**4/120,
                     np.sinh(z)/np.where(z == 0, 1, z))
    return np.exp(-beta*t) * (x0*np.cosh(z) + (v0+beta*x0)*t*ratio)

def free_velocity(t, beta, x0=1., v0=0., omega0=2.):
    # 速度本身也满足同一齐次方程，初始加速度由受力决定。
    return free_motion(t, beta, v0, -2*beta*v0-omega0**2*x0, omega0)

def rk4(acceleration, end, dt, x0, v0):
    """四次斜率加权的数值步进；dt 是最大步长，输出的实际步长可能略小。"""
    n = int(np.ceil(end/dt))
    t = np.linspace(0., end, n+1)
    h = t[1]-t[0]
    y = np.empty((n+1, 2)); y[0] = [x0, v0]
    def rhs(time, state):
        x, v = state
        return np.array([v, acceleration(time, x, v)])
    for j in range(n):
        a = rhs(t[j], y[j])
        b = rhs(t[j]+h/2, y[j]+h*a/2)
        c = rhs(t[j]+h/2, y[j]+h*b/2)
        d = rhs(t[j]+h, y[j]+h*c)
        y[j+1] = y[j] + h*(a+2*b+2*c+d)/6
    return t, y[:, 0], y[:, 1]


def response(omega, beta, omega0=2., force_per_mass=1.):
    return force_per_mass/np.hypot(omega0**2-np.asarray(omega)**2, 2*beta*np.asarray(omega))


def finish(ax, xlabel="时间 t / s", ylabel="位移 x / m"):
    ax.set(xlabel=xlabel, ylabel=ylabel)
    ax.grid(alpha=.25)
    ax.legend(fontsize=10)
    plt.tight_layout()
    plt.show()

print("准备好了。下面的实验可直接运行，需改的量写在每格顶部。")
