import math
from numbers import Real
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
from IPython.display import display, Markdown

x = sp.symbols('x', real=True)
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei','DejaVu Sans'],
                     'axes.unicode_minus':False,'figure.dpi':110})
checks = {}

def table(headers, rows):
    display(Markdown('| '+' | '.join(headers)+' |\n|'+'|'.join(['---']*len(headers))+'|\n'+
                     '\n'.join('| '+' | '.join(map(str,row))+' |' for row in rows)))

def check_C(answer, x0, y0):
    if answer is None: return '未作答'
    if isinstance(answer,bool) or not isinstance(answer,Real) or not math.isfinite(float(answer)):
        return '请输入有限实数'
    return '已通过' if abs(answer-(y0-x0*x0-x0))<=1e-9 else '请重新核对指定点'

def primitive_exp(n):
    value = sp.exp(x)
    for j in range(1,n+1): value=x**j*sp.exp(x)-j*value
    return sp.factor(value)
