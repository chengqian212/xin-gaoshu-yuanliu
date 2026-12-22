import math
import numbers
import numpy as np
import matplotlib.pyplot as plt
from IPython.display import display, Markdown

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
COLORS = ["#527a91", "#d99441", "#298974"]
progress = {}

def require_choice(value, choices, name):
    if isinstance(value, bool) or not isinstance(value, numbers.Real) or value not in choices:
        raise ValueError(f"{name}请使用题面列出的数值：{choices}")

def check_answer(qid, answer, target, signature, tolerance, unit):
    previous = progress.get(qid, {})
    if previous.get("signature") != signature and previous.get("state") in ("passed", "stale") and answer is not None:
        state = "stale"
        message = "参数已改变：先将答案清回None并运行，再按新数据作答。"
    elif answer is None:
        state, message = "unanswered", "未作答：先用显示的数据计算，再填答案。"
    elif isinstance(answer, bool) or not isinstance(answer, numbers.Real) or not math.isfinite(float(answer)):
        state, message = "invalid", "答案请填有限的数字；不要填文字、布尔值或无穷大。"
    elif abs(float(answer)-target) <= tolerance + 1e-12:
        state, message = "passed", f"数值核对通过（允许误差{tolerance:g}{unit}）。"
    else:
        state, message = "rejected", "尚未通过：检查每段相除、求和或减法的顺序。"
    progress[qid] = dict(state=state, signature=signature)
    print(qid + "：" + message)
    return state

_nodes, _weights = np.polynomial.legendre.leggauss(96)
def gauss(func, lo, hi):
    z = (hi-lo)*0.5*_nodes + (hi+lo)*0.5
    return float((hi-lo)*0.5*np.dot(_weights, func(z)))

def cycloid_fit(L, H):
    lo, hi = 1e-5, 2*np.pi-1e-5
    for _ in range(90):
        theta = (lo+hi)/2
        ratio = (theta-np.sin(theta))/(2*np.sin(theta/2)**2)
        if ratio < L/H:
            lo = theta
        else:
            hi = theta
    theta = (lo+hi)/2
    return H/(2*np.sin(theta/2)**2), theta

def race_tracks(H=1.0, L=np.pi/2, g=9.8, samples=241):
    u = np.linspace(0, 1, samples)
    length = math.hypot(L, H)
    A = dict(name="A 直线", x=L*u, h=H*u,
             time=length*np.sqrt(2*u/(g*H)), length=length)
    R = (L*L+H*H)/(2*L)
    end = 2*np.arctan(L/H)
    phi = end*u
    # φ=z² removes the integrable zero-speed endpoint.
    scale = np.sqrt(R/(2*g))
    tb = np.array([0.0 if p == 0 else scale*gauss(
        lambda z: 2*z/np.sqrt(np.sin(z*z)), 0, np.sqrt(p)) for p in phi])
    B = dict(name="B 圆弧", x=R*(1-np.cos(phi)), h=R*np.sin(phi),
             time=tb, length=R*end)
    a, te = cycloid_fit(L, H)
    theta = te*u
    C = dict(name="C 旋轮线", x=a*(theta-np.sin(theta)), h=a*(1-np.cos(theta)),
             time=np.sqrt(a/g)*theta, length=4*a*(1-np.cos(te/2)))
    return [A, B, C]

def coarse_A(H, n=3, rounded=False):
    L = np.pi/2
    length = math.hypot(L, H)
    mid = (np.arange(n)+0.5)/n
    lengths = np.full(n, length/n)
    speeds = np.sqrt(2*9.8*H*mid)
    if rounded:
        lengths, speeds = np.round(lengths, 6), np.round(speeds, 6)
    return lengths, speeds

def linear_v(t, k, v0, g=9.8):
    t = np.asarray(t)
    return v0 + g*t if k == 0 else g/k + (v0-g/k)*np.exp(-k*t)

def glide_v(t, c, b=1.0, v0=4.0):
    t = np.asarray(t)
    decay = np.exp(-b*t)
    return v0*decay/(1+c*v0/b*(1-decay))

def glide_s(t, c, b=1.0, v0=4.0):
    if c == 0:
        return v0/b*(-np.expm1(-b*t))
    return np.log1p(c*v0/b*(-np.expm1(-b*t)))/c

print("准备完成。按正文顺序运行B1、B2、B3；E1、E2和P1在纸上自查。")
