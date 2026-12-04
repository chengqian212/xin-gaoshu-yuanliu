import numpy as np
import matplotlib.pyplot as plt
from IPython.display import display, Markdown
from numbers import Real

plt.rcParams.update({'font.sans-serif':['Microsoft YaHei','SimHei','DejaVu Sans'],
                     'axes.unicode_minus':False,'figure.dpi':110})
checks = {}
def W(t):
    return np.asarray(t)*(1-np.asarray(t)**2)/2
def table(head, rows):
    fmt=lambda x:f'{x:.8g}' if isinstance(x,Real) else str(x)
    display(Markdown('\n'.join([' | '.join(head),' | '.join(['---']*len(head))]
                     +[' | '.join(map(fmt,row)) for row in rows])))
def finish(ax,x,y):
    ax.set(xlabel=x,ylabel=y); ax.grid(alpha=.25)
def check(q, answer, expected, signature):
    old=checks.get(q)
    if answer is None: state='未作答'
    elif isinstance(answer,bool) or not isinstance(answer,Real) or not np.isfinite(answer): state='请填有限实数'
    elif old and old[0]!=signature and old[1]==answer:
        print(q,'参数已变，请重新作答'); checks[q]=(old[0],old[1],'参数已变，请重新作答'); return
    else: state='数据通过，理由另作自查' if abs(answer-expected)<=1e-8 else '尚未通过，请检查条件与单位'
    checks[q]=(signature,answer,state); print(q,state)
print('准备完成。')
