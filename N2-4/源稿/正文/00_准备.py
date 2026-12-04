import math
import numpy as np
import matplotlib.pyplot as plt
from IPython.display import display, Markdown

plt.rcParams.update({'font.sans-serif':['Microsoft YaHei','SimHei','DejaVu Sans'],
                     'axes.unicode_minus':False,'figure.figsize':(7,3),'figure.dpi':110})
checks = {}
def table(headers, rows):
    fmt=lambda x: f'{x:.9g}' if isinstance(x,(float,np.floating)) else str(x)
    display(Markdown('| '+' | '.join(headers)+' |\n|'+'|'.join(['---']*len(headers))+'|\n'+
                     '\n'.join('| '+' | '.join(map(fmt,row))+' |' for row in rows)))
def valid(x, lo, hi, name):
    if isinstance(x,bool) or not isinstance(x,(int,float,np.number)) or not np.isfinite(x) or not lo<=x<=hi:
        raise ValueError(f'{name}请取[{lo}, {hi}]内的有限实数。')
def check(key, answer, expected, params):
    if answer is None: state='未作答'
    elif isinstance(answer,bool) or not isinstance(answer,(int,float,np.number)) or not np.isfinite(answer): state='请输入有限实数'
    else: state='数据通过' if math.isclose(answer,expected,rel_tol=1e-9,abs_tol=1e-10) else '待修改'
    checks[key]=(state,params)
    print(key,state)
