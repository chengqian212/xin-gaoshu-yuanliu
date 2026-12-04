t0=1.  # t0>0，可比较 0.5、2
if t0<=0:raise ValueError('本题限定 t>0')
rows=[]
for h in [.01,.001,.0001]:
    diff=(1.5*(t0+h)-1.5*t0)/((t0+h)**2-t0**2)
    rows.append((h,diff,3/(4*t0),3*t0))
table(['参数增量','斜率对 x 的差商','参数二阶导数公式','y″/x″'],rows)
