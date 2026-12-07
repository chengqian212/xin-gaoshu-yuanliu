a, b = 3, 2
if not (type(a) is int and type(b) is int and -3<=a<=3 and -3<=b<=3):
    raise ValueError('a,b须为-3至3的整数')
f = a*x**2+b*sp.cos(x)
candidates = [a*x**3/3+b*sp.sin(x),x**3/3+sp.sin(x)]
table(['候选','求导后','与目标的残差'],
      [[F,sp.diff(F,x),sp.simplify(sp.diff(F,x)-f)] for F in candidates])
