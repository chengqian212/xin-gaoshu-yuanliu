import math
import numbers
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams.update({'font.sans-serif': ['Microsoft YaHei','DejaVu Sans'],
                     'axes.unicode_minus': False,'figure.figsize':(8,3.2)})
checks={}

def table(headers,rows):
    print(' | '.join(headers))
    for row in rows:
        print(' | '.join(f'{v:.8g}' if isinstance(v,numbers.Real) else str(v) for v in row))

def folium(t,a=1):
    t=np.asarray(t,dtype=float)
    return 3*a*t/(1+t**3),3*a*t**2/(1+t**3)

def derivatives(t,a=1):
    return 3*a*(1-2*t**3)/(1+t**3)**2,3*a*t*(2-t**3)/(1+t**3)**2

def check(key,answer,expected,parameters):
    if answer is None:
        status='未作答'
    elif isinstance(answer,(bool,np.bool_)) or not isinstance(answer,numbers.Real) or not math.isfinite(float(answer)):
        status='输入无效，请填有限实数'
    else:
        status='已通过' if abs(float(answer)-expected)<=1e-8 else '待订正'
    checks[key]={'状态':status,'参数':tuple(parameters)}
    print(key,status)

def finish(ax,x='x',y='y',equal=False):
    ax.set(xlabel=x,ylabel=y);ax.grid(alpha=.2);ax.legend(fontsize=9)
    if equal:ax.set_aspect('equal',adjustable='box')

print('准备完成。先读情境并作判断，再运行对应实验。')
