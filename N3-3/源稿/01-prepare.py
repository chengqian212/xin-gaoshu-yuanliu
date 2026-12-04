import math
from fractions import Fraction
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import font_manager
import mpmath as mp
from IPython.display import display, Markdown

fonts = {f.name for f in font_manager.fontManager.ttflist}
plt.rcParams['font.sans-serif'] = [next((f for f in ['Microsoft YaHei', 'SimHei', 'Noto Sans CJK SC'] if f in fonts), 'DejaVu Sans')]
plt.rcParams.update({'axes.unicode_minus': False, 'font.size': 11, 'axes.grid': True, 'grid.alpha': 0.2})
mp.mp.dps = 70
checks, answer_cases = {}, {}

def table(headers, rows):
    def fmt(v):
        return f'{v:.8g}' if isinstance(v, (float, np.floating)) else str(v)
    display(Markdown('| '+' | '.join(headers)+' |\n|'+'|'.join(['---']*len(headers))+'|\n' +
                     '\n'.join('| '+' | '.join(fmt(v) for v in row)+' |' for row in rows)))

def valid(value, low, high, name, integer=False):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or not low <= value <= high or (integer and type(value) is not int):
        raise ValueError(f'{name} 请填 {low} 至 {high} 内的'+('整数' if integer else '有限实数'))

def coefficients(a, n):
    cycle = [math.sin(a), math.cos(a), -math.sin(a), -math.cos(a)]
    return [cycle[k % 4]/math.factorial(k) for k in range(n+1)]

def sin_poly(x, m):
    return sum((-1)**k*np.asarray(x)**(2*k+1)/math.factorial(2*k+1) for k in range(m))

def bound(x, m):
    return abs(Fraction(str(x)))**(2*m+1)/math.factorial(2*m+1)

def check(qid, answer, expected, tolerance=1e-12, integer=False, case=None):
    old_case = answer_cases.get(qid, case)
    if answer is None:
        state = '未作答'; answer_cases[qid] = case
    elif case != old_case:
        state = '参数已改变，请先把答案恢复 None 运行，再重新作答'
    elif isinstance(answer, bool) or not isinstance(answer, (int, float)) or not math.isfinite(answer) or (integer and type(answer) is not int):
        state = '输入无效，请按题意填数值'
    elif abs(answer-expected) <= tolerance:
        state = '已通过数据检查'; answer_cases[qid] = case
    else:
        state = '尚未通过，请核对题面与计算'
    checks[qid] = state
    print(qid, state)

print('准备好了。每部分先作判断，再运行本部分的计算。')
