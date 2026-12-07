end = 1.0
n = 40
integer(n,4,400)
if isinstance(end,bool) or not isinstance(end,Real) or not math.isfinite(end) or not .6 <= end <= 1:
    raise ValueError('end 请填写0.6到1之间的实数。')
p = np.linspace(0,end,n+1)
t = (p[:-1]+p[1:])/2
v = 2*t-1
table(['位移近似/米','路程近似/米'],[(float(v@np.diff(p)),float(abs(v)@np.diff(p)))])
