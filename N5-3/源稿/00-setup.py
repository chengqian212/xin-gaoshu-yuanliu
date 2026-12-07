import math
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad
from IPython.display import display, Markdown

plt.rcParams.update({'font.sans-serif':['Microsoft YaHei','DejaVu Sans'],
                     'axes.unicode_minus':False,'figure.figsize':(8,3.3),'figure.dpi':110})
checks = {}

def table(headers, rows):
    text = '| '+' | '.join(headers)+' |\n| '+' | '.join(['---']*len(headers))+' |\n'
    text += '\n'.join('| '+' | '.join(str(x) for x in row)+' |' for row in rows)
    display(Markdown(text))

def area_power(p,R):
    R=np.asarray(R,dtype=float)
    return np.log(R) if p==1 else np.expm1((1-p)*np.log(R))/(1-p)

def near_area(q,eps):
    eps=np.asarray(eps,dtype=float)
    return -np.log(eps) if q==1 else -np.expm1((1-q)*np.log(eps))/(1-q)

def check_cutoff(tol,answer):
    if answer is None:state='未作答'
    elif isinstance(answer,bool) or not isinstance(answer,(int,np.integer)) or answer<1:
        state='请填正整数'
    else:
        good=answer*tol>=1
        minimal=answer==1 or (answer-1)*tol<1
        state='已通过' if good and minimal else '未通过，请检查尾部界与最小性'
    checks['5-3-C1']=(state,tol)
    return state

print('准备完成。先读背景，作出判断，再运行本部分的实验。')
