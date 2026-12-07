import math
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import brentq
from IPython.display import display, HTML
from html import escape

plt.rcParams.update({'font.sans-serif': ['Microsoft YaHei', 'DejaVu Sans'],
                     'axes.unicode_minus': False, 'font.size': 12,
                     'figure.figsize': (8, 3.4), 'axes.grid': True,
                     'grid.alpha': .2, 'figure.constrained_layout.use': True})
BLUE, ORANGE, GREEN = '#235a91', '#c75a21', '#168275'
checks = {}

def table(rows):
    def fmt(v):
        return f'{v:.7g}' if isinstance(v, (float, np.floating)) else str(v)
    keys = list(rows[0])
    header = '<tr>' + ''.join('<th>'+escape(k)+'</th>' for k in keys) + '</tr>'
    body = ''.join('<tr>'+''.join('<td>'+escape(fmt(r[k]))+'</td>' for k in keys)+'</tr>' for r in rows)
    display(HTML('<table>'+header+body+'</table>'))

def grade(pid, answer, parameters, expected):
    old, signature = checks.get(pid, {}), repr(parameters)
    if answer is None:
        state = '未作答'
    elif old.get('answer') == repr(answer) and (old.get('state') == '参数已变，需重新作答'
         or (old.get('state') == '已通过' and old.get('signature') != signature)):
        state = '参数已变，需重新作答'
    else:
        state = '已通过' if isinstance(answer, str) and answer == expected else '需再检查'
    checks[pid] = dict(state=state, signature=signature, answer=repr(answer))
    print(pid, state)

def broken_path(r=.3, d=.8, X=math.pi/2, H=1., g=9.8):
    if not (0 < r < 1 and min(d, X, H, g) > 0):
        raise ValueError('需要0<r<1，且d、X、H、g为正。')
    points = np.array([[0., 0.], [r*X, d], [X, H]])
    lengths = np.linalg.norm(np.diff(points, axis=0), axis=1)
    speeds = np.sqrt(2*g*points[:, 1])
    return points, lengths, 2*lengths/(speeds[:-1]+speeds[1:])

def cycloid(theta, a=.5):
    theta = np.asarray(theta)
    return a*(theta-np.sin(theta)), 2*a*np.sin(theta/2)**2

def fall_speed(t, b=.5, g=9.8, v0=0.):
    t = np.asarray(t)
    return v0*np.exp(-b*t) + g/b*(-np.expm1(-b*t)) if b > 0 else v0+g*t

def fall_position(t, b=.5, g=9.8, v0=0., s0=0.):
    t = np.asarray(t)
    return s0+g*t/b+(v0-g/b)*(-np.expm1(-b*t))/b if b > 0 else s0+v0*t+g*t*t/2

def coast_speed(t, b=.4, c=.15, v0=8.):
    t = np.asarray(t)
    if min(b, c, v0) < 0:
        raise ValueError('滑行公式需要b、c、v0非负。')
    if b == 0:
        return v0/(1+c*v0*t)
    return v0*np.exp(-b*t)/(1+c*v0/b*(-np.expm1(-b*t)))

print('准备完成。六个正文实验共用这些函数。')
