import numpy as np
import matplotlib.pyplot as plt
from numbers import Real, Integral
from IPython.display import display

plt.rcParams.update({'font.sans-serif': ['Microsoft YaHei', 'DejaVu Sans'],
                     'axes.unicode_minus': False, 'figure.figsize': (8, 3.6),
                     'figure.dpi': 110, 'axes.spines.top': False,
                     'axes.spines.right': False})
results = {}

def positive(value, name):
    if isinstance(value, bool) or not isinstance(value, Real) or not np.isfinite(value) or value <= 0:
        raise ValueError(f'{name} 请填有限正数。')

def count(value, low=2):
    if isinstance(value, bool) or not isinstance(value, Integral) or not low <= value <= 4096:
        raise ValueError(f'N 请填 {low} 至 4096 的整数。')

def cycloid(t, a=1., k=1.):
    return a*(k*t-np.sin(t)), a*(1-np.cos(t))

def table(headers, rows):
    print(' | '.join(headers))
    for row in rows:
        print(' | '.join(('是' if v else '否') if isinstance(v, (bool, np.bool_)) else
                         f'{v:.8g}' if isinstance(v, Real) else str(v) for v in row))

def numeric_check(pid, answer, expected, signature):
    if answer is None:
        state = '未作答'
    elif isinstance(answer, bool) or not isinstance(answer, Real) or not np.isfinite(answer):
        state = '输入无效'
    elif abs(answer-expected) <= 1e-6*max(1., abs(expected)):
        state = '已通过'
    else:
        state = '需再检查'
    results[pid] = (signature, state)
    print(pid, state, '（仅核对数值，解释请自查）')

def length_enclosure(a, N):
    positive(a, 'a'); count(N, 4)
    edges = np.linspace(0, 2*np.pi, N+1)
    left, right = edges[:-1], edges[1:]
    vl, vr = 2*a*np.sin(left/2), 2*a*np.sin(right/2)
    mins, maxs = np.minimum(vl, vr), np.maximum(vl, vr)
    maxs[(left <= np.pi) & (right >= np.pi)] = 2*a
    return np.sum(mins*np.diff(edges)), np.sum(maxs*np.diff(edges))

def descent_times(a, g, amplitudes, N=2000, beta=0.):
    positive(a, 'a'); positive(g, 'g'); count(N)
    amplitudes = np.asarray(amplitudes, dtype=float)
    if amplitudes.ndim != 1 or len(amplitudes) == 0 or not np.all(np.isfinite(amplitudes)) or np.any((amplitudes <= 0) | (amplitudes >= np.pi)):
        raise ValueError('释放角度请填0与π之间的有限数列，不含端点。')
    if not isinstance(beta, Real) or isinstance(beta, bool) or not np.isfinite(beta) or not 0 <= beta <= 1:
        raise ValueError('beta 请填0至1的有限数。')
    alpha = (np.arange(N)+.5)*np.pi/(2*N)
    # 用变换后的时间积分求和，避开释放点的零速率。
    tc = np.full(amplitudes.shape, np.sum(np.ones(N))*np.pi/(2*N)*2*np.sqrt(a/g))
    circle = np.array([np.sum(1/np.sqrt(1-np.sin(p/2)**2*np.sin(alpha)**2))*np.pi/(2*N)*np.sqrt(4*a/g) for p in amplitudes])
    return tc*np.sqrt(1+beta), circle*np.sqrt(1+beta)

print('准备好了。请按题旁说明先判断，再运行实验。')
