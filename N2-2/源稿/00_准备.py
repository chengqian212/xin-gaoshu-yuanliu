import numpy as np
import matplotlib.pyplot as plt
from matplotlib import font_manager
from IPython.display import display, Markdown

fonts = {f.name for f in font_manager.fontManager.ttflist}
for name in ['Microsoft YaHei', 'SimHei', 'Noto Sans CJK SC', 'DejaVu Sans']:
    if name in fonts:
        plt.rcParams['font.sans-serif'] = [name]
        break
plt.rcParams.update({'axes.unicode_minus': False, 'figure.figsize': (8, 3), 'font.size': 11})

def table(headers, rows):
    rows = [[f'{v:.8g}' if isinstance(v, (float, np.floating)) else str(v) for v in row] for row in rows]
    display(Markdown('| '+' | '.join(headers)+' |\n|'+'|'.join(['---']*len(headers))+'|\n'+
                     '\n'.join('| '+' | '.join(row)+' |' for row in rows)))

checks = {}
def check(qid, answer, target, parameters):
    if answer is None:
        status = '未作答'
    elif isinstance(answer, (bool, str)) or not isinstance(answer, (int, float, np.number)):
        status = '请填有限实数'
    elif np.iscomplexobj(answer) or not np.isfinite(answer):
        status = '请填有限实数'
    else:
        status = '已通过' if abs(float(answer)-target) <= 1e-8*max(1, abs(target)) else '请再检查'
    checks[qid] = (status, parameters)
    print(qid, status)

print('准备完成。先思考题目，再运行对应实验。')
