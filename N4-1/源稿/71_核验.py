m = 2
if type(m) is not int or not 2<=m<=5: raise ValueError('m须为2至5的整数')
nodes = [sp.Rational(j,m) for j in range(m+1)]
B = sp.prod((x-z)**2 for z in nodes)
residual = sp.diff(B,x)
display(B)
table(['检查位置','新增项的导数残差'],
      [[z,sp.simplify(residual.subs(x,z))] for z in nodes+[sp.Rational(1,2*m)]])
