P = 1.0  # 正数，不超过 1000000
r = 0.1  # 0 至 0.2；再试 0、0.2
n = 12  # 整数 1 至 120；再试 1、120
if not np.isfinite(P) or not 0<P<=1e6 or not 0<=r<=.2:
    raise ValueError('请按题面选择 P 与 r。')
integer(n,1,120,'n')
table(['结息次数','A 固定年利率','连续复利参考值','B 每段固定利率'],
      [(k,float(P*compound(k,r)),P*math.exp(r),P*(1+r)**k) for k in [n,2*n,4*n]])
