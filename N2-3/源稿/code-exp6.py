L,x0,v=5.,3.,.6  # 米、米、米每秒
answer=None  # 顶端带符号速度，米每秒
if not (L>0 and 0<x0<L and 0<v<=2):
    checks.pop('2-3-C2',None)
    raise ValueError('请保持 L>0、0<x0<L、0<v≤2')
y0=np.sqrt(L*L-x0*x0);speed=float(-x0*v/y0)
rows=[]
for dt in [.1,.01,.001,.0001]:
    dt=min(dt,.1*(L-x0)/v)
    sec=(np.sqrt(L*L-(x0+v*dt)**2)-y0)/dt
    rows.append((dt,sec,speed))
table(['时间增量（秒）','高度差商（米每秒）','瞬时速度（米每秒）'],rows)
check('2-3-C2',answer,speed,(L,x0,v))
