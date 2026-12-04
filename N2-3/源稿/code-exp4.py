delta=.01  # 0<delta≤0.05，可比较 0.001
if not 0<delta<=.05:raise ValueError('delta 请取 (0,0.05]')
tv=2**(-1/3);rows=[]
for name,t in [('普通点',1),('竖直点左侧',tv-delta),('精确竖直点',tv),('竖直点右侧',tv+delta),('原点 t 分支',0)]:
    vx,vy=derivatives(t)
    if name=='精确竖直点':vx=0.
    norm=np.hypot(vx,vy)
    rows.append((name,'无有限值' if vx==0 else vy/vx,vx/norm,vy/norm))
rows.append(('原点 u 分支','无有限值',0.,1.))
table(['位置/分支','dy/dx','单位方向 x','单位方向 y'],rows)
small=[delta,delta/10,delta/100]
table(['停住的笔 t','原点割线 y/x'],[(v,v**3) for v in small])
fig,axes=plt.subplots(1,2)
t=np.linspace(tv-.15,tv+.15,200);x,y=folium(t)
axes[0].plot(x,y,label='竖直点附近')
axes[0].axvline(2**(2/3),ls='--',label='竖直切线')
axes[0].set(xlim=(1.15,1.95),ylim=(.9,1.7))
t=np.linspace(0,.12,200);x,y=folium(t)
axes[1].plot(x,y,label='t 分支');axes[1].plot(y,x,label='u 分支')
for ax in axes:finish(ax,equal=True)
fig.tight_layout();plt.show()
