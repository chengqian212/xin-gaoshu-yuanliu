import math
import numpy as np
from html import escape
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from scipy.signal import find_peaks
from IPython.display import display, HTML

plt.rcParams.update({"font.sans-serif": ["Microsoft YaHei", "SimHei", "DejaVu Sans"],
                     "axes.unicode_minus": False, "figure.figsize": (10, 3.7),
                     "axes.spines.top": False, "axes.spines.right": False})
BLUE, ORANGE = "#167d9a", "#c56837"
RESULTS = {}
CORE_IDS = ["7-4-C1", "7-4-C3"]

def table(data, columns=None, index=None):
    """小表格只排版数值，不引入额外数据处理库。"""
    if isinstance(data,dict):
        columns=list(data)
        data=list(zip(*data.values()))
    data=list(data)
    if columns is None:
        columns=list(data[0]) if data and isinstance(data[0],dict) else []
    if data and isinstance(data[0],dict):
        data=[[row.get(k,"") for k in columns] for row in data]
    def fmt(v):
        return f"{v:.6g}" if isinstance(v,(float,np.floating)) else str(v)
    head=([""] if index is not None else [])+list(columns)
    text="<table><thead><tr>"+"".join("<th>"+escape(str(v))+"</th>" for v in head)+"</tr></thead><tbody>"
    for i,row in enumerate(data):
        values=([index[i]] if index is not None else [])+list(row)
        text+="<tr>"+"".join("<td>"+escape(fmt(v))+"</td>" for v in values)+"</tr>"
    return HTML(text+"</tbody></table>")

def rhs(t, z, p=(1., 1., 1., 1.), q=0., K=np.inf):
    a, b, c, d = p
    x, y = np.asarray(z)
    return np.array([x * (a * (1 - x / K) - q - b*y),
                     y * (-c - q + d*x)])

def simulate(z0=(1.5, .5), T=18., h=.02, method="rk4",
             p=(1., 1., 1., 1.), q=0., K=np.inf):
    z0 = np.asarray(z0, dtype=float)
    if z0.shape != (2,) or not np.all(np.isfinite(z0)) or np.any(z0 <= 0):
        raise ValueError("初始数量须为两个有限正数。")
    if not (np.isfinite(T) and np.isfinite(h) and 0 < h <= T <= 200):
        raise ValueError("请使用 0 < h ≤ T ≤ 200 年。")
    if len(p) != 4 or not np.all(np.isfinite(p)) or np.any(np.asarray(p) <= 0):
        raise ValueError("a、b、c、d 须为有限正数。")
    if not np.isfinite(q) or q < 0 or not (K > 0):
        raise ValueError("捕捞率须非负，资源上限须为正。")
    n = math.ceil(T/h)
    times = np.linspace(0., T, n+1)
    if method == "reference":
        a,b,c,d = p
        def log_field(t,u):
            x,y = np.exp(u)
            return [a*(1-x/K)-q-b*y, -c-q+d*x]
        s = solve_ivp(log_field, [0,T], np.log(z0),
                      t_eval=times, method="DOP853", rtol=2e-11, atol=2e-13)
        if not s.success:
            raise RuntimeError(s.message)
        return s.t, np.exp(s.y.T)
    if method not in ("euler", "rk4", "split"):
        raise ValueError("method 可取 euler、rk4、split、reference。")
    if method == "split" and np.isfinite(K):
        raise ValueError("本节分步指数法仅用于资源上限为无穷大的模型。")
    values = [z0.copy()]
    for i, dt in enumerate(np.diff(times)):
        z = values[-1]
        k1 = rhs(times[i], z, p, q, K)
        if method == "euler":
            new = z + dt*k1
        elif method == "rk4":
            k2 = rhs(times[i]+dt/2, z+dt*k1/2, p,q,K)
            k3 = rhs(times[i]+dt/2, z+dt*k2/2, p,q,K)
            k4 = rhs(times[i]+dt, z+dt*k3, p,q,K)
            new = z + dt*(k1+2*k2+2*k3+k4)/6
        else:
            a,b,c,d = p
            with np.errstate(over="ignore", under="ignore", invalid="ignore"):
                xn = z[0] * np.exp(dt*(a-q-b*z[1]))
                yn = z[1] * np.exp(dt*(-c-q+d*xn))
            new = np.array([xn,yn])
        values.append(new)
        if not np.all(np.isfinite(new)) or np.any(new <= 0):
            # 保留首次失败的一步供比较，不用裁成零来伪造保正。
            break
    return times[:len(values)], np.array(values)

def invariant(z, p=(1.,1.,1.,1.)):
    a,b,c,d = p
    z = np.asarray(z)
    X, Y = d*z[...,0]/c, b*z[...,1]/a
    with np.errstate(divide="ignore", invalid="ignore"):
        out = c*(X-np.log(X)) + a*(Y-np.log(Y))
    return np.where((X>0)&(Y>0), out, np.nan)

def phase(ax, z, label=None, **kwargs):
    ax.plot(z[:,0], z[:,1], label=label, **kwargs)
    ax.set(xlabel="兔子 x（百只）", ylabel="狐狸 y（百只）")

def cycle_mean(a, q):
    if not (0 <= q < a):
        raise ValueError("正周期平均只在0≤q<a时使用。")
    if np.allclose(rhs(0, (1.5,.5), (a,1,1,1),q), 0):
        print("当前初值为平衡，均值等于常数，没有非平凡周期。")
        return np.array([1.5,.5]), np.nan
    def peak(t, z): return z[0]-(1+q)
    peak.direction = -1
    s = solve_ivp(lambda t,z:rhs(t,z,(a,1,1,1),q), [0,120], [1.5,.5],
                  events=peak, dense_output=True, method="DOP853",rtol=1e-10,atol=1e-12)
    if len(s.t_events[0]) < 2:
        print("检测窗口内不足一个完整周期，未计算周期均值。")
        return np.full(2,np.nan),np.nan
    lo,hi = s.t_events[0][:2]
    grid = np.linspace(lo,hi,5001)
    return np.trapezoid(s.sol(grid),grid,axis=1)/(hi-lo),hi-lo

def check_value(pid, answer, target, parameters, atol=1e-6):
    if answer is None:
        state = "未作答"
    elif isinstance(answer, (bool, str)) or not np.isscalar(answer):
        state = "输入无效"
    else:
        try:
            state = ("已通过" if np.isfinite(float(answer)) and
                     abs(float(answer)-target) <= atol else "待修改")
        except (ValueError, TypeError):
            state = "输入无效"
    RESULTS[pid] = {"题号":pid, "状态":state, "当前参数":repr(parameters)}
    print(pid, state, "；按当前参数重新核对，绝对容差", atol)

print("准备完成。正文实验按顺序运行；可修改的量写在每格开头。")
