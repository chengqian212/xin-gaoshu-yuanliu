import math
from fractions import Fraction
from numbers import Real
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams.update({'font.sans-serif': ['Microsoft YaHei', 'SimHei', 'DejaVu Sans'],
                     'axes.unicode_minus': False, 'figure.dpi': 110,
                     'axes.grid': True, 'grid.alpha': 0.2})

checks = {}

def table(headers, rows):
    print(' | '.join(headers))
    for row in rows:
        print(' | '.join(f'{v:.9g}' if isinstance(v, float) else str(v) for v in row))

def grade_delta(epsilon, answer):
    try:
        if not isinstance(epsilon, str):
            raise ValueError()
        e = Fraction(epsilon)
        if e <= 0:
            raise ValueError()
    except (ValueError, TypeError, ZeroDivisionError, OverflowError):
        return {'state': 'invalid', 'message': '误差请输入正有理数字符串。'}
    if answer is None or answer == '':
        return {'state': 'unanswered', 'message': '尚未填写 δ。'}
    try:
        if not isinstance(answer, str):
            raise ValueError()
        d = Fraction(answer)
        if d <= 0:
            raise ValueError()
    except (ValueError, TypeError, ZeroDivisionError, OverflowError):
        return {'state': 'invalid', 'message': 'δ 请输入正有理数字符串，例如 "1/20"。'}
    ok = 2*d+d*d <= e
    return {'state': 'passed' if ok else 'rejected',
            'message': '数据条件通过；请自查覆盖全部输入的理由。' if ok else '距离过大，边界超过允许误差，请缩小 δ。'}

def grade_splice(b, answer):
    if isinstance(b, bool) or not isinstance(b, Real) or not math.isfinite(b):
        return {'state': 'invalid', 'message': 'b 请输入有限实数。'}
    if answer is None or answer == '':
        return {'state': 'unanswered', 'message': '尚未填写 a。'}
    if isinstance(answer, bool) or not isinstance(answer, Real) or not math.isfinite(answer):
        return {'state': 'invalid', 'message': 'a 请输入有限实数，不接受文字或布尔值。'}
    ok = answer == 1
    return {'state': 'passed' if ok else 'rejected',
            'message': '数据条件通过；请自查两侧与点值的理由。' if ok else '左右极限没有接合，请重算接口。'}

def save_check(pid, signature, result):
    checks[pid] = {'signature': signature, **result}
    print(pid, result['message'])

def completion(current):
    rows = []
    for pid, signature in current.items():
        item = checks.get(pid)
        state = ('unanswered' if item is None else
                 'stale' if item['signature'] != signature else item['state'])
        rows.append((pid, state))
    table(['自动检查题', '当前状态'], rows)
    print('通过', sum(state == 'passed' for _, state in rows), '/ 2；unanswered=未作答，stale=改参后需重跑，rejected=未通过，invalid=输入不合法。')
    print('其余预测、解释、观察及三张前沿卡按折叠依据自查，未计入自动通过数。')
