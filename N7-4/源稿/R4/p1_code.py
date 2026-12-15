# 只改delta，比较1e-5与1e-7；方程和参数固定。
delta=1e-5
if not (1e-10<=delta<=.01):raise ValueError('请把delta设在1e-10至0.01之间。')
def lorenz(t,s):
    X,Y,Z=s
    return [10*(Y-X),X*(28-Z)-Y,X*Y-(8/3)*Z]
tt=np.linspace(0,35,3501)
def flow(start,tol):
    out=solve_ivp(lorenz,[0,35],start,t_eval=tt,rtol=tol,atol=tol*.01,method='DOP853')
    if not out.success:raise RuntimeError(out.message)
    return out.y.T
z1=flow([1,1,1],1e-11);z2=flow([1+delta,1,1],1e-11)
zcheck=flow([1,1,1],2e-13)
gap=np.linalg.norm(z2-z1,axis=1);numerical=np.linalg.norm(zcheck-z1,axis=1)
fig,axs=plt.subplots(1,2,figsize=(11,3.8))
axs[0].plot(tt,z1[:,0],label='起点甲');axs[0].plot(tt,z2[:,0],ls='--',label='起点乙');axs[0].set(xlabel='模型时间',ylabel='X');axs[0].legend()
axs[1].semilogy(tt,np.maximum(gap,1e-15),label='不同起点的距离')
axs[1].semilogy(tt,np.maximum(numerical,1e-15),label='同起点两种精度的距离',alpha=.7)
axs[1].set(xlabel='模型时间',ylabel='空间距离（对数刻度）');axs[1].legend();fig.tight_layout();plt.show()
fig=plt.figure(figsize=(8,4));ax=fig.add_subplot(111,projection='3d')
ax.plot(*z1.T,lw=.55);ax.set(xlabel='X',ylabel='Y',zlabel='Z',title='三个数共同变化的空间轨迹');plt.show()
print('改变起点与求解精度是两种不同的比较；长时间的数值细节需谨慎解读。')
