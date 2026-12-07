n = 4
integer(n,2,200)
p = np.linspace(0,1,n+1)
w = np.diff(p)
table(['取样方法', '矩形和'],
      [(name,float((p[:-1]+t*w)**2 @ w)) for name,t in [('左端点',0),('中点',.5),('右端点',1)]])
lower, upper = bounds_x2(p)
print(f'上下界差 {upper-lower:.8f}')
