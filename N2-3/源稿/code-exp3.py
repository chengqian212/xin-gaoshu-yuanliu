a,t0=1.,1.  # a>0，0.2≤t0≤2，排除竖直临界值
answer=None  # 填当前切线斜率
if a<=0 or not .2<=t0<=2 or abs(t0-2**(-1/3))<1e-12:
    checks.pop('2-3-C1',None)
    raise ValueError('请选择范围内的非竖直点')
x0,y0=folium(t0,a);vx,vy=derivatives(t0,a)
implicit=float((a*y0-x0*x0)/(y0*y0-a*x0));parametric=float(vy/vx)
rows=[('隐式求导',implicit),('参数求导',parametric)]
for h in [.01,.001,.0001]:
    x1,y1=folium(t0+h,a);rows.append((f'割线 h={h}',float((y1-y0)/(x1-x0))))
table(['方法','斜率'],rows)
check('2-3-C1',answer,parametric,(a,t0))
