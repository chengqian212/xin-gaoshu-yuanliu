import math
from fractions import Fraction
from numbers import Real
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams.update({'font.sans-serif': ['Microsoft YaHei', 'SimHei', 'DejaVu Sans'],
                     'axes.unicode_minus': False, 'figure.dpi': 110})
checks = {}

def integer(x, lo, hi):
    if type(x) is not int or not lo <= x <= hi:
        raise ValueError(f'请填写 {lo} 到 {hi} 的整数。')

def table(headers, rows):
    print(' | '.join(headers))
    for row in rows:
        print(' | '.join(f'{v:.8g}' if isinstance(v, (float, np.floating)) else str(v) for v in row))

def bounds_x2(points):
    widths = np.diff(points)
    return float(points[:-1]**2 @ widths), float(points[1:]**2 @ widths)

def check_round(answer, eps, budget):
    if answer is None:
        return '未作答'
    if type(answer) is not int or not 0 <= answer <= budget:
        return '请输入0到预算轮数之间的整数'
    candidates = [k for k in range(1, budget+1) if Fraction(2,4**k) < Fraction(str(eps))]
    target = min(candidates) if candidates else 0
    return '已通过' if answer == target else '请再比较相邻两轮的上界和误差要求'
