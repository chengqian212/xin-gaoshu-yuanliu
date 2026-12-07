z=0.5  # 再改为 2
assert z in [0.25,0.5,1,2]
rows=[]
for eps,R in [(0.1,2),(0.01,8),(1e-5,24),(1e-8,40)]:
    # t=e^u，让有限截断区间上的计算避开原点尖峰
    I=lambda a:quad(lambda u:np.exp(a*u-np.exp(u)),np.log(eps),np.log(R),epsabs=1e-11)[0]
    diff=I(z+1)-z*I(z)
    boundary=eps**z*np.exp(-eps)-R**z*np.exp(-R)
    rows.append([eps,R,f'{diff:.9g}',f'{boundary:.9g}',f'{diff-boundary:.2g}'])
table(['ε','R','两个积分的差','边界项','差减边界项'],rows)
