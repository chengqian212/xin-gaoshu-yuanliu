a = 2
if not isinstance(a,Real) or not .5<=a<=3: raise ValueError('a须在0.5至3内')
aa = sp.Rational(str(a))
f = 2*x*sp.cos(aa*x*x)
candidates = [sp.sin(aa*x*x),sp.sin(aa*x*x)/aa]
table(['候选','导数减被积函数'],
      [[F,sp.simplify(sp.diff(F,x)-f)] for F in candidates])
