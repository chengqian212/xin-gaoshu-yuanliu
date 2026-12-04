scale = 0.1  # 可改，试0.05
valid(scale,.001,.1,'scale')
rows=[]
for label,base,A,kind in [('x²，基点1',1,2,'square'),('x²，基点0',0,0,'square'),('|x|，基点0，候选A=0',0,0,'abs')]:
    for step in [scale,scale/10,-scale/10]:
        delta=2*base*step+step**2 if kind=='square' else abs(step)
        linear=A*step;rho=delta-linear
        relative=abs(rho/delta) if delta!=0 else float('nan')
        rows.append((label,step,linear,delta,rho/step,relative))
table(['情形','h','候选线性变化','实际增量','余项/h','|误差/实际增量|'],rows)
