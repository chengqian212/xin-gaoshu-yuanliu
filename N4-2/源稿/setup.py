import math
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
from sympy.integrals.risch import NonElementaryIntegral
from IPython.display import display

x = sp.Symbol('x', real=True)
checks = {}
plt.rcParams.update({'figure.figsize': (6.8, 3.0), 'font.size': 11,
                    'font.family': 'Microsoft YaHei', 'axes.unicode_minus': False})

def plot_end(ylabel='函数值'):
    plt.xlabel('x'); plt.ylabel(ylabel)
    plt.legend(); plt.grid(alpha=.2); plt.tight_layout(); plt.show(); plt.close('all')

def values(expr, grid):
    return np.broadcast_to(np.asarray(sp.lambdify(x, expr, 'numpy')(grid), dtype=float), grid.shape)

def check_coefficients(answer, p, q, A, B):
    if answer is None:
        state = '未作答'
    elif not (isinstance(answer, (tuple, list)) and len(answer)==2
              and all(type(v) is int for v in answer)):
        state = '请提交两个整数的二元组'
    elif tuple(answer)!=(A,B):
        state = '提交值与当前系数不同，请重新核对'
    elif A+B==p and -2*A-3*B==q:
        state = '系数检查通过，恒等式理由与区间条件请自查'
    else:
        state = '系数未通过，请检查一次项和常数项'
    checks['4-2-C1'] = state
    print(state)
