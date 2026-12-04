import math
from fractions import Fraction
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams.update({'font.sans-serif': ['Microsoft YaHei', 'SimHei', 'DejaVu Sans'],
                     'axes.unicode_minus': False, 'figure.dpi': 110,
                     'figure.figsize': (7, 3), 'axes.grid': True})
results = {}

def compound(n, r=1.0):
    n = np.asarray(n, dtype=float)
    return np.exp(n*np.log1p(r/n))

def sinc(x):
    return np.sinc(np.asarray(x)/np.pi)

def table(headers, rows):
    print(' | '.join(headers))
    for row in rows:
        print(' | '.join(f'{v:.9g}' if isinstance(v,(float,np.floating)) else str(v) for v in row))

def integer(value, low, high, name):
    if isinstance(value,bool) or not isinstance(value,(int,np.integer)) or not low <= value <= high:
        raise ValueError(f'{name} 请填 {low} 至 {high} 的整数。')

def terms(n):
    values=[1.0]
    for k in range(1,n+1):
        values.append(values[-1]*(n-k+1)/(n*k))
    return np.array(values)

def numeric_check(qid, answer, expected):
    if answer is None:
        state='未作答'
    elif isinstance(answer,bool) or not isinstance(answer,(int,float,np.number)) or not np.isfinite(answer):
        state='请输入有限实数'
    else:
        state='数据通过' if abs(float(answer)-expected)<=1e-8 else '请再比较'
    results[qid]=state
    print(qid,state,'（绝对容差 1e-8）')

def certificate(answer, eps):
    if answer is None:
        state='未作答'
    elif isinstance(answer,bool) or not isinstance(answer,(int,float,np.number)) or not np.isfinite(answer):
        state='请输入有限实数'
    else:
        d,e=Fraction(str(answer)),Fraction(str(eps))
        state='数据通过' if 0<d<=1 and d*d<=2*e else '此充分条件不成立'
    results['1-4-C1']=state
    print('1-4-C1',state,'（按所填十进制数精确比较）')

print('准备完成。正文每部分运行一个实验，再阅读计算后的讲解，核对自己的判断与解释。')
