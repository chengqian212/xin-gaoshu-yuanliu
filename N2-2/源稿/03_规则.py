# E06。c取1、-0.99或-1，x0固定为1。
c, x0 = 1.0, 1.0
d = c+x0*x0
if d == 0:
    print('研究点的分母为零，原函数无定义，不能在此求导。')
else:
    r = lambda x: np.sin(x)/(c+x*x)
    target = (d*np.cos(x0)-2*x0*np.sin(x0))/d**2
    table(['h', '中心差商', '按商规则计算', '绝对误差'],
          [(h, (r(x0+h)-r(x0-h))/(2*h), target,
            abs((r(x0+h)-r(x0-h))/(2*h)-target)) for h in [.002, .0002, .00002]])
