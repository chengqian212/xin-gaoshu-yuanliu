n = 9                         # 均匀格点数，3至501的整数
probe = 0.4                   # 0<probe<1
answer_t = None               # 最优比例t，初始留空
if not (isinstance(n,int) and 3<=n<=501 and np.isfinite(probe) and 0<probe<1):
    raise ValueError('n须为3至501的整数，probe须在(0,1)内。')
t=np.linspace(0,1,n); derivative=lambda z:(1-3*z*z)/2
fig,axes=plt.subplots(2,1,figsize=(7,4),sharex=True,layout='constrained')
for ax,func,label in zip(axes,[W,derivative],['W','W′']):
    ax.plot(t,func(t),'o-');ax.scatter([probe],[func(probe)],color='#ae6033')
    ax.axhline(0,color='gray',lw=.6);finish(ax,'t',label)
table(['格点数','已采样最大W','探测点W′'],[[n,max(W(t)),derivative(probe)]])
plt.show(); check('3-4-C1',answer_t,1/np.sqrt(3),('t',))
