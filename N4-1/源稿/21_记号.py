p = 2
if type(p) is not int or not 1<=p<=4: raise ValueError('p须为1至4的整数')
candidates = [x**(p+1),x**(p+1)/sp.Integer(p+1)]
table(['候选','导数','导数减x的p次方'],
      [[F,sp.diff(F,x),sp.simplify(sp.diff(F,x)-x**p)] for F in candidates])
