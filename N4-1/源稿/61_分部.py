n = 1
if type(n) is not int or not 1<=n<=3: raise ValueError('n须为1、2或3')
table(['拆法','剩余积分的被积函数','多项式次数'],
      [['甲，令u=x的n次方',n*x**(n-1)*sp.exp(x),n-1],
       ['乙，令u=e的x次方',x**(n+1)*sp.exp(x)/sp.Integer(n+1),n+1]])
F = primitive_exp(n)
display(F)
print('所得原函数的导数残差',sp.simplify(sp.diff(F,x)-x**n*sp.exp(x)))
