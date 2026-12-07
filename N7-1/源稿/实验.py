# %% setup
import math
import numpy as np
import matplotlib.pyplot as plt
from IPython.display import display, Markdown

plt.rcParams.update({"font.sans-serif": ["Microsoft YaHei", "DejaVu Sans"],
                     "axes.unicode_minus": False, "figure.figsize": (9, 3.7),
                     "font.size": 11, "axes.grid": True, "grid.alpha": 0.2})
checks = {}

def show_table(data, columns=None):
    """用Notebook原生Markdown显示数值表，不需额外表格库。"""
    if isinstance(data, dict):
        columns=list(data)
        rows=list(zip(*data.values()))
    else:
        rows=data
    def format_value(value):
        if isinstance(value, (float,np.floating)):
            return f"{value:.15g}"
        return str(value).replace("|", "/")
    lines=["|"+"|".join(columns)+"|", "|"+"|".join(["---"]*len(columns))+"|"]
    lines += ["|"+"|".join(format_value(value) for value in row)+"|" for row in rows]
    display(Markdown("\n".join(lines)))

def height(a, x):
    """最低点在原点，a与x均以米计。等价形式减少浅链条的相消误差。"""
    return 2 * a * np.sinh(np.asarray(x) / (2 * a)) ** 2

def sag(a, D):
    return float(height(a, D / 2))

def length(a, D):
    return float(2 * a * np.sinh(D / (2 * a)))

def bisect_monotone(func, target, low, high, iterations=30, increasing=True):
    """已知单调性及包围区间后，保留包含真根的区间；不从残差猜误差。"""
    if not (np.isfinite(target) and 0 < low < high and iterations >= 1):
        raise ValueError("请使用有限目标值、正的有序区间及正整数迭代次数。")
    f_low, f_high = float(func(low)), float(func(high))
    if not min(f_low, f_high) <= target <= max(f_low, f_high):
        raise ValueError("当前区间没有包住目标，请扩大区间。")
    for _ in range(int(iterations)):
        middle = (low + high) / 2
        if (func(middle) < target) == increasing:
            low = middle
        else:
            high = middle
    return low, high

def numeric_check(task, parameters, answer, expected, atol=1e-6):
    # 每次运行以当前参数重算。旧答案随参数变化重新判断。
    status = "未作答"
    if answer is not None:
        if isinstance(answer, (bool, str)) or not np.isscalar(answer):
            status = "输入无效"
        else:
            try:
                value = float(answer)
                status = ("输入无效" if not np.isfinite(value) else
                          "数据通过" if abs(value - expected) <= atol else "需要再核对")
            except (TypeError, ValueError):
                status = "输入无效"
    checks[task] = {"参数": repr(parameters), "状态": status}
    print(task, status, "。解释和推导请对照折叠说明自查。", sep=" ")

# %% exp02
# a、r的单位为米。只改a或r，保持0.02<=r/a<=1.5。
a, r = 2.0, 1.0
prediction_ratio = None  # 先估计观察半宽减半后，最大误差缩小的倍数。
assert a > 0 and 0.02 <= r / a <= 1.5
rows = []
for radius in [r, r / 2, r / 4]:
    x = np.linspace(-radius, radius, 401)
    error = np.max(np.abs(height(a, x) - x * x / (2 * a)))
    bound = np.cosh(radius / a) * radius ** 4 / (24 * a ** 3)
    rows.append([radius, error, bound])
show_table(rows, columns=["半宽 / m", "网格最大偏差 / m", "一般上界 / m"])
observed_ratio = rows[0][1] / rows[1][1]
print("本次误差缩小倍数", round(observed_ratio, 6))
numeric_check("7-1-C1", (a, r), prediction_ratio, observed_ratio, atol=0.6)
x = np.linspace(-r, r, 401)
fig, axes = plt.subplots(1, 2, figsize=(10, 3.4))
axes[0].plot(x, height(a, x), label="指数平均曲线")
axes[0].plot(x, x*x/(2*a), "--", label="同二次项的抛物线")
axes[1].plot(x, height(a, x)-x*x/(2*a))
axes[0].set(xlabel="x / m", ylabel="y / m")
axes[1].set(xlabel="x / m", ylabel="两曲线之差 / m")
axes[0].legend()
plt.tight_layout(); plt.show()

# %% exp03
# 先用抛物线做一条试验曲线；x_end在0.5至3米间改变。
a, x_end, w = 2.0, 2.0, 2.0
assert a > 0 and 0 < x_end <= 3 and w > 0
rows = []
for n in [2, 4, 8, 16, 32, 64]:
    xx = np.linspace(0, x_end, n+1)
    yy = xx**2/(2*a)
    polygon = np.sum(np.hypot(np.diff(xx), np.diff(yy)))
    rows.append([n, polygon, w*polygon, w*x_end])
show_table(rows, columns=["短段数", "折线长 / m", "按链长算重量 / N", "按投影算重量 / N"])
xx = np.linspace(0, x_end, 9); yy = xx**2/(2*a)
fig, ax = plt.subplots()
ax.plot(xx, yy, "o-", label="8段折线近似")
ax.plot([0, x_end], [0, 0], "k--", label="水平投影")
ax.set(xlabel="x / m", ylabel="y / m", aspect="equal")
ax.legend(); plt.show()

# %% exp04
# 改a或x_max，检查整个区间的局部平衡；一次只改一项。
a, x_max, points = 2.0, 2.0, 201
assert a > 0 and x_max > 0 and points >= 3
x = np.linspace(-x_max, x_max, points)
# R是候选曲线代入方程后左右两边的差。
R_chain = np.cosh(x/a)/a - np.sqrt(1+np.sinh(x/a)**2)/a
R_parabola = np.ones_like(x)/a - np.sqrt(1+(x/a)**2)/a
fig, axes = plt.subplots(1, 2, figsize=(10, 3.4))
axes[0].plot(x, height(a,x), label="指数平均曲线")
axes[0].plot(x, x*x/(2*a), "--", label="抛物线")
axes[1].plot(x, R_chain, label="指数平均曲线")
axes[1].plot(x, R_parabola, "--", label="抛物线")
axes[0].set(xlabel="x / m", ylabel="y / m")
axes[1].set(xlabel="x / m", ylabel="平衡差 R / (1/m)")
for ax in axes: ax.legend()
plt.tight_layout(); plt.show()
show_table({"曲线": ["指数平均曲线", "抛物线"],
                      "网格最大|R|": [np.max(np.abs(R_chain)),np.max(np.abs(R_parabola))]})

# %% exp07
# D单位米，w_values单位N/m。比较时明确保持的量。
D, a0, w_values = 4.0, 2.0, [1.0, 2.0, 4.0]
assert D > 0 and a0 > 0 and all(w > 0 for w in w_values)
H0=2*a0
xs=np.linspace(-D/2,D/2,301)
fig, axes=plt.subplots(1,2,figsize=(10,3.5));rows=[]
for w in w_values:
    a_fixed_length=a0
    a_fixed_force=H0/w
    axes[0].plot(xs,height(a_fixed_length,xs),label=f"w={w:g}")
    axes[1].plot(xs,height(a_fixed_force,xs),label=f"w={w:g}")
    rows.append([w,a0*w,length(a0,D),a_fixed_force,sag(a_fixed_force,D)])
axes[0].set_title("固定跨度及链长")
axes[1].set_title(f"固定跨度及水平拉力 H={H0:g} N")
for ax in axes:
    ax.set(xlabel="x / m",ylabel="从最低点量起的高度 / m");ax.legend()
plt.tight_layout();plt.show()
show_table(rows,columns=["w / (N/m)","左图H / N","左图L / m","右图a / m","右图垂度 / m"])

# %% exp09
# y1是x=1时的高度，无量纲。改成1或3，保留旧answer_y_e后重跑。
y1 = 2.0
answer_y_e = None
xs=np.linspace(.15,3,401)
true_y=xs*(np.log(xs)+y1)
wrong_y=(y1+1)*xs**2-xs
# 错把y′当成x u′，会得到下面的wrong_y。
wrong_derivative=2*(y1+1)*xs-1
wrong_R=wrong_derivative-(1+wrong_y/xs)
fig, axes=plt.subplots(1,2,figsize=(10,3.5))
axes[0].plot(xs,true_y,label="含u项的代换")
axes[0].plot(xs,wrong_y,"--",label="漏掉u项的代换")
axes[1].plot(xs,wrong_R,label="漏项结果代回原方程")
axes[0].set(xlabel="x",ylabel="y");axes[1].set(xlabel="x",ylabel="代回后的差")
for ax in axes:ax.legend()
plt.tight_layout();plt.show()
numeric_check("7-1-C3",(y1,),answer_y_e,math.e*(1+y1),atol=1e-5)

# %% p1a
# 支点(±2,2)m；改a_values或wall_interval，比较障碍区间内的最低高度。
a_values = [2.0, 3.0, 4.0]
wall_interval, wall_top, clearance = (-0.2,0.2), 0.8, 0.2
left,right=wall_interval
assert -2 <= left < right <= 2 and clearance >= 0
xs=np.linspace(-2,2,401);rows=[];fig,ax=plt.subplots()
for aa in a_values:
    assert aa > 0
    lowest_x=float(np.clip(0,left,right))
    lowest=2+height(aa,lowest_x)-height(aa,2)
    ax.plot(xs,2+height(aa,xs)-height(aa,2),label=f"a={aa:g} m")
    rows.append([aa,lowest,lowest-wall_top,length(aa,4),bool(lowest-wall_top>=clearance)])
ax.fill_between([left,right],0,wall_top,color="gray",alpha=.4)
ax.set(xlabel="x / m",ylabel="离地高度 / m");ax.legend();plt.show()
show_table(rows,columns=["a / m","障碍上方最低高度 / m","净空 / m","缆长 / m","满足要求"])

# %% p1b
# 网格中故意没有x=0。改a或n，看采样值与保守保证各能说明什么。
aa, n = 2.15, 6
wall_left, wall_right, top, required = -.2,.2,.9908223213925238,.01
assert aa > 0 and isinstance(n,int) and n >= 2
grid=np.linspace(wall_left,wall_right,n)
Y=2+height(aa,grid)-height(aa,2)
dx=(wall_right-wall_left)/(n-1)
M=float(np.sinh(max(abs(wall_left),abs(wall_right))/aa))
sample_margin=float(Y.min()-top)
guaranteed=sample_margin-M*dx/2
exact_margin=float(2-height(aa,2)-top)
show_table({"网格最小净空 / m":[sample_margin],
                      "由斜率上界保证的净空 / m":[guaranteed],
                      "用对称性算出的真实最小净空 / m":[exact_margin],
                      "要求净空 / m":[required]})
fig,ax=plt.subplots();xx=np.linspace(wall_left,wall_right,301)
ax.plot(xx,2+height(aa,xx)-height(aa,2),label="连续曲线")
ax.scatter(grid,Y,label="检查点")
ax.axhline(top+required,color="black",ls="--",label="要求高度")
ax.set(xlabel="x / m",ylabel="离地高度 / m");ax.legend();plt.show()

# %% p2a
# 两端相距4m；观测垂度的误差noise为米。试0、0.005、0.01。
D, w, true_a, noise = 4.0, 2.0, 4.0, 0.01
assert D > 0 and w > 0 and .5 <= true_a <= 20 and 0 <= noise <= .02
true_f=sag(true_a,D)
rows=[]
for delta in [-noise,0,noise]:
    measured=true_f+delta
    if measured <= 0:
        rows.append([delta,measured,np.nan,np.nan]);continue
    lo,hi=bisect_monotone(lambda aa:sag(aa,D),measured,.05,1000,40,increasing=False)
    recovered=(lo+hi)/2
    rows.append([delta,measured,recovered,recovered*w])
show_table(rows,columns=["观测偏差 / m","观测垂度 / m","反求a / m","反求H / N"])
fig,ax=plt.subplots();xx=np.linspace(max(.5,true_a/2),true_a*2,300)
ax.plot(xx,[sag(aa,D) for aa in xx])
ax.axhspan(true_f-noise,true_f+noise,alpha=.2)
ax.set(xlabel="a / m",ylabel="垂度 / m");plt.show()

# %% p2b
# 先取浅链条，再把a_values中的较小值改成1，比较模型误差。
D, w, a_values = 4.0, 2.0, [2.0,4.0,8.0,16.0]
assert D > 0 and w > 0 and all(aa > 0 for aa in a_values)
rows=[]
for aa in a_values:
    exact_f=sag(aa,D)
    H_approx=w*D**2/(8*exact_f)
    rows.append([aa,D/(2*aa),aa*w,H_approx,(H_approx-aa*w)/(aa*w)])
df=dict(zip(["真实a / m","半跨与a之比","真实H / N","抛物线反求H / N","相对误差"],zip(*rows)))
show_table(df)
fig,ax=plt.subplots();ax.plot(df["半跨与a之比"],df["相对误差"],"o-")
ax.set(xlabel="D/(2a)",ylabel="反求水平拉力的相对误差");plt.show()

# %% p3a
# A为预设摆动幅度m；frequencies为频率Hz。只检查惯性尺度，不求动力学解。
A, frequencies, g = .05, [.2,.5,1.0,2.0], 9.81
assert A > 0 and all(f > 0 for f in frequencies)
rows=[]
for frequency in frequencies:
    omega=2*np.pi*frequency
    accel=A*omega**2
    rows.append([frequency,A,accel,accel/g])
show_table(rows,columns=["频率 / Hz","同一最大位移 / m","最大加速度 / (m/s²)","惯性与重力之比"] )
fig,ax=plt.subplots();time=np.linspace(0,5,801)
for frequency in [frequencies[0],frequencies[-1]]:
    ax.plot(time,A*np.sin(2*np.pi*frequency*time),label=f"{frequency:g} Hz")
ax.set(xlabel="t / s",ylabel="某点预设位移 / m");ax.legend();plt.show()

# %% p3b
# beta是细小空间起伏的幅度，单位m；试0、0.03、0.15。
beta = .15
assert 0 <= beta <= .3
u=np.linspace(0,1,1001)
target=np.sin(np.pi*u)+beta*np.sin(5*np.pi*u)
low=np.sin(np.pi*u)
rich=low+beta*np.sin(5*np.pi*u)
fig,axes=plt.subplots(1,2,figsize=(10,3.4))
axes[0].plot(u,target,label="给定形状")
axes[0].plot(u,low,"--",label="只留第1项")
axes[1].plot(u,target-low,label="第1项的偏差")
axes[1].axhline(beta,ls="--",color="black",label="幅度上界")
axes[0].set(xlabel="归一化位置 u",ylabel="形变量 / m")
axes[1].set(xlabel="归一化位置 u",ylabel="形状误差 / m")
for ax in axes:ax.legend()
plt.tight_layout();plt.show()
show_table({"表示方式":["第1项","第1项加第5项"],
                      "网格最大误差 / m":[np.max(np.abs(target-low)),np.max(np.abs(target-rich))]})

# %% completion
show_table([[key,item["参数"],item["状态"]] for key,item in checks.items()],columns=["题号","参数","状态"])
print("这里仅汇总2道数据核对题。未作答保留为空；解释、预测和前沿探索请另行自查。")
