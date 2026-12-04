import numpy as np
import matplotlib.pyplot as plt
from IPython.display import display, Markdown

plt.rcParams.update({'font.sans-serif':['Microsoft YaHei','SimHei','DejaVu Sans'],
                     'axes.unicode_minus':False,'figure.dpi':110})
checks = {}

def table(headers, rows):
    fmt = lambda v: f'{v:.8g}' if isinstance(v,(float,np.floating)) else str(v)
    display(Markdown('| '+' | '.join(headers)+' |\n|'+'|'.join(['---']*len(headers))+'|\n'+
        '\n'.join('| '+' | '.join(fmt(v) for v in row)+' |' for row in rows)))

def check(qid, answer, expected):
    valid = isinstance(answer,(int,float,np.integer,np.floating)) and not isinstance(answer,(bool,np.bool_))
    state = '未作答' if answer is None else ('请填有限实数' if not valid or not np.isfinite(answer) else
             '通过' if abs(answer-expected)<=1e-6 else '请重新核对变化率与适用条件')
    checks[qid] = state
    print(qid, state)
