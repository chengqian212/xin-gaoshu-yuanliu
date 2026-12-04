# %% setup
import math
from decimal import Decimal, localcontext
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams.update({'font.sans-serif': ['Microsoft YaHei', 'SimHei', 'DejaVu Sans'],
                     'axes.unicode_minus': False, 'figure.figsize': (8, 3.2), 'figure.dpi': 110})
progress = {}
f = lambda x: x**3-x-1
df = lambda x: 3*x*x-1
with localcontext() as context:
    context.prec = 60
    root_decimal = Decimal('1.3')
    for _ in range(12):
        root_decimal -= (root_decimal**3-root_decimal-1)/(3*root_decimal**2-1)

def table(headers, rows):
    print(' | '.join(headers))
    for row in rows:
        print(' | '.join(f'{x:.10g}' if isinstance(x, (float, np.floating)) else str(x) for x in row))

def iterate(fun, derivative, x, steps=7):
    xs = [float(x)]
    status = '到达步数预算'
    for _ in range(steps):
        value, slope = fun(xs[-1]), derivative(xs[-1])
        if value == 0:
            status = '当前浮点函数值为零'; break
        if abs(slope) < 1e-14:
            status = '分母过小，停止除法'; break
        nxt = xs[-1]-value/slope
        if not np.isfinite(nxt) or abs(nxt) > 1e10:
            status = '候选点过远，停止本次观察'; break
        xs.append(nxt)
    return np.array(xs), status

def bracket(theta=None, rounds=12):
    if theta is not None and not 0 < theta <= .5:
        raise ValueError('theta 取 (0,0.5]。')
    a, b = 1., 2.
    rows = [(0,a,b,b-a,'起始')]
    for n in range(1,rounds+1):
        if a == b: break
        x = a if abs(f(a)) < abs(f(b)) else b
        candidate = x-f(x)/df(x)
        chosen, kind = (a+b)/2, '中点'
        if theta is not None and a+theta*(b-a) <= candidate <= b-theta*(b-a):
            chosen, kind = candidate, '牛顿'
        if f(chosen) == 0: a = b = chosen
        elif f(a)*f(chosen) < 0: b = chosen
        else: a = chosen
        rows.append((n,a,b,b-a,kind))
    return rows

def check_first(answer, x):
    state = '未作答'
    if answer is not None:
        if isinstance(answer,(str,bool)) or not isinstance(answer,(int,float,np.number)) or not np.isfinite(answer):
            state = '输入无效'
        else:
            state = '数据通过' if abs(answer-(x-f(x)/df(x))) <= 1e-10 else '请重算修正量'
    progress['3-5-C1'] = (state,x)
    print('3-5-C1',state,'；解释请对照正文自查。')

def complex_orbit(z, steps):
    roots = np.array([1, complex(-.5,math.sqrt(3)/2), complex(-.5,-math.sqrt(3)/2)])
    path = [complex(z)]
    for n in range(steps+1):
        distances = abs(z-roots)
        if distances.min() < 1e-6:
            return np.array(path),int(distances.argmin())
        if n == steps or abs(z) < 1e-14 or not np.isfinite(z) or abs(z) > 1e10: break
        z = (2*z+1/z**2)/3
        path.append(z)
    return np.array(path),-1

# %% e01
base = 2.0  # 改成 2.1，比较下一次修正
if not 2 <= base <= 2.2:
    raise ValueError('base 取 [2,2.2]。')
constant = base**3-2*base-5
h = -constant/(3*base**2-2)
omitted = 3*base*h*h+h**3
residual = (base+h)**3-2*(base+h)-5
table(['基点','修正量','新猜测','舍项之和','原方程残差'],[(base,h,base+h,omitted,residual)])
plt.bar(['常数项','一次项','二次及三次项'],[constant,(3*base**2-2)*h,omitted])
plt.axhline(0,color='grey',lw=.8); plt.ylabel('各项对方程左边的贡献'); plt.tight_layout(); plt.show()

# %% e02
x0 = 1.5  # 试 2.0
answer = None  # 手算第一步后可填有限实数
if not 1 <= x0 <= 2:
    raise ValueError('x0 取 [1,2]。')
xs, status = iterate(f,df,x0,3)
table(['n','横坐标','函数值'],[(n,x,f(x)) for n,x in enumerate(xs)])
grid = np.linspace(.95,2.05,400)
plt.plot(grid,f(grid),label='曲线')
for x,nxt in zip(xs[:-1],xs[1:]):
    plt.plot([x,nxt],[f(x),0],color='#bf692d')
    plt.plot([nxt,nxt],[0,f(nxt)],'--',color='#188577')
plt.axhline(0,color='grey',lw=.8); plt.xlabel('横坐标'); plt.ylabel('高度'); plt.legend(); plt.tight_layout(); plt.show()
check_first(answer,x0)

# %% e03
x0 = 2.0  # 试 1.5
if not 1.4 <= x0 <= 2:
    raise ValueError('x0 取 [1.4,2]。')
xs, status = iterate(f,df,x0,7)
errors = [float(abs(Decimal.from_float(float(x))-root_decimal)) for x in xs]
ratios = [errors[n+1]/errors[n]**2 if errors[n] > 1e-7 else None for n in range(len(xs)-1)]
table(['n','x_n','残差','残差/2','位置误差','下一误差/本步误差平方'],
      [(n,x,abs(f(x)),abs(f(x))/2,errors[n],ratios[n] if n<len(ratios) and ratios[n] is not None else '舍入区附近，略去') for n,x in enumerate(xs)])
bis = bracket(rounds=16)
bis_errors = [abs((r[1]+r[2])/2-float(root_decimal)) for r in bis]
plt.semilogy(range(len(xs)),np.maximum(errors,1e-17),'o-',label='牛顿点误差')
plt.semilogy(range(len(bis)),np.maximum(bis_errors,1e-17),'s-',label='二分中点误差')
plt.xlabel('迭代轮数'); plt.ylabel('与高精度参考根的距离'); plt.legend(); plt.tight_layout(); plt.show()
print('表格为浮点核对；舍入附近的残差不作为严格误差证书。')

# %% e04
case = 'cycle'  # 试 'flat'、'multiple'
if case not in ['cycle','flat','multiple']:
    raise ValueError('case 请选择 cycle、flat 或 multiple。')
fun,derivative,start = {
    'cycle': (lambda x:x**3-2*x+2, lambda x:3*x*x-2, 0.),
    'flat': (f,df,1/math.sqrt(3)),
    'multiple': (lambda x:(x-1)**2, lambda x:2*(x-1),2.)}[case]
xs,status = iterate(fun,derivative,start,8)
table(['n','横坐标','函数值','导数'],[(n,x,fun(x),derivative(x)) for n,x in enumerate(xs)])
plt.plot(range(len(xs)),xs,'o-',label=case)
if case == 'multiple':
    plt.plot([0,1],[2,1],'s--',label='已知重数2，修正乘2')
plt.xlabel('迭代轮数'); plt.ylabel('横坐标'); plt.title(status); plt.legend(); plt.tight_layout(); plt.show()

# %% e05
theta = 0.1  # 试 0.4、0.5
guarded = bracket(theta,12)
bis = bracket(None,12)
table(['轮数','左端','右端','区间宽度','实际步骤'],guarded)
for rows,label in [(guarded,'保护法'),(bis,'固定二分')]:
    plt.semilogy([r[0] for r in rows],np.maximum([r[3] for r in rows],1e-16),'o-',label=label)
plt.axhline(.01,color='grey',ls='--',label='宽度目标 0.01')
plt.xlabel('轮数'); plt.ylabel('夹根区间宽度'); plt.legend(); plt.tight_layout(); plt.show()

# %% e06
scheme = 'real'  # 试 'rotated'
max_steps = 60  # 试 8
real_starts = [-2,-1,-.5,.5,1.2,2]  # 可在这份实轴初值列表里再添几项
if scheme not in ['real','rotated'] or not isinstance(max_steps,int) or not 1 <= max_steps <= 100:
    raise ValueError('scheme 取 real 或 rotated，max_steps 取 1到100 的整数。')
omega = complex(-.5,math.sqrt(3)/2)
seeds = [complex(x) for x in real_starts] if scheme=='real' else [1.2,1.2*omega,1.2*omega**2]
rows = []
for z in seeds:
    path,k = complex_orbit(z,max_steps)
    rows.append((str(z),'未判定' if k<0 else '根'+str(k+1),len(path)-1))
    plt.plot(path.real,path.imag,'.-',alpha=.65)
table(['初值','预算内到达的根','步数'],rows)
roots = np.array([1,omega,omega**2])
plt.scatter(roots.real,roots.imag,marker='*',s=140,color='black',label='三个已知根')
plt.axhline(0,color='grey',lw=.8); plt.axvline(0,color='grey',lw=.8)
plt.xlabel('实部'); plt.ylabel('虚部'); plt.axis('equal'); plt.legend(); plt.tight_layout(); plt.show()

# %% completion
if '3-5-C1' in progress:
    state,x = progress['3-5-C1']
    print('3-5-C1',state,'对应初值',x)
else:
    print('3-5-C1 未运行或未作答。')
print('思维实验与解释题请按正文自查，不计入数值题的通过状态。')
