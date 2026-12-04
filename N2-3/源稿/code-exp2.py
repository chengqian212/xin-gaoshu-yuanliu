x0=.6  # -1<x0<1，可比较 0.9
if not -1<x0<1:raise ValueError('请保持 -1<x0<1')
y0=np.sqrt(1-x0*x0);hs=(1-abs(x0))*np.array([.1,.01,.001,.0001])
slopes=(np.sqrt(1-(x0+hs)**2)-y0)/hs
table(['横坐标增量','割线斜率'],zip(hs,slopes))
xx=np.linspace(max(-.999,x0-.08),min(.9999,x0+.08),200)
fig,ax=plt.subplots()
ax.plot(xx,np.sqrt(1-xx**2),label='上半圆')
for h,s in zip(hs[:2],slopes[:2]):ax.plot(xx,y0+s*(xx-x0),'--',label=f'割线 h={h:.4g}')
finish(ax);plt.show()
