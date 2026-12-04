S = 6*np.pi                   # 用料面积，m²，S>0
a,b = 0.4,0.8                # 工厂允许半径，米
answer_r = None              # 当前允许区间内的最优半径，米
if not (np.isfinite(S) and S>0 and np.isfinite(a) and np.isfinite(b) and 0<a<b<np.sqrt(S/(2*np.pi))):
    raise ValueError('须满足S>0和0<a<b<sqrt(S/(2π))。')
free=np.sqrt(S/(6*np.pi)); best=float(np.clip(free,a,b))
volume=lambda r:S*r/2-np.pi*r**3
candidates=[a,b]+([free] if a<free<b else [])
table(['候选半径 / m','高度 / m','容量 / m³'],[[r,S/(2*np.pi*r)-r,volume(r)] for r in candidates])
fig,ax=plt.subplots(figsize=(7,2.8),layout='constrained')
rr=np.linspace(a,b,201);ax.plot(rr,volume(rr));ax.scatter(candidates,[volume(r) for r in candidates])
finish(ax,'允许半径 r / m','容量 / m³');plt.show()
check('3-4-C3',answer_r,best,(float(S),float(a),float(b)))
