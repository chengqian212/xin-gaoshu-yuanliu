import math
from fractions import Fraction
import numpy as np
import matplotlib
matplotlib.use('module://matplotlib_inline.backend_inline')
import matplotlib.pyplot as plt

plt.rcParams.update({'font.sans-serif':['Microsoft YaHei','SimHei','DejaVu Sans'],
                     'axes.unicode_minus':False,'font.size':11,'figure.dpi':110})
checks = {}

def show_table(headers, rows):
    print(' | '.join(headers))
    for row in rows:
        print(' | '.join(f'{x:.7g}' if isinstance(x,(float,np.floating)) else str(x) for x in row))

def check_choice(tol, answer):
    candidates = [Fraction(str(x)) for x in [0.005,0.01,0.02,0.05,0.1,0.2]]
    if isinstance(tol,bool) or not isinstance(tol,(int,float,Fraction)) or not math.isfinite(float(tol)) or tol<0:
        state, message = 'error', 'tol 请填非负有限数'
    else:
        good = [x for x in candidates if x*x/(1+x)<=Fraction(str(tol))]
        expected = good[-1] if good else 'none'
        if answer is None:
            state, message = 'unanswered', 'answer_x 尚未填写'
        elif isinstance(answer,str) and answer=='none':
            state = 'passed' if expected=='none' else 'rejected'
            message = '通过' if state=='passed' else '仍有合格候选，请重新比较'
        elif not isinstance(answer,(int,float,Fraction)) or isinstance(answer,bool) or not math.isfinite(float(answer)):
            state, message = 'error', '请填候选数值或字符串 "none"'
        else:
            state = 'passed' if Fraction(str(answer))==expected else 'rejected'
            message = '通过' if state=='passed' else '请检查保证上界，并选最大的合格候选'
    checks['3-1-C1'] = {'state':state,'parameters':repr((tol,answer))}
    print(message+'；文字理由请对照正文自查。')
    return state

print('准备完成。先作出判断，再运行相应部分的实验。')
