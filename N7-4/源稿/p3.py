# 本格属于前沿P3。改times、noise、seed，保持其余条件用于比较。
times = np.array([0.,1.,2.,3.,4.])  # 再试 np.array([0.])
noise = .0                       # 数量噪声标准差，百只；再试0.05
seed = 74
if len(times)==0 or np.any(times<0) or np.any(times>6) or np.any(np.diff(times)<0) or noise<0:
    raise ValueError("观测时刻须递增且在0至6年内，noise须非负。")
grid=np.linspace(.6,1.4,25)
aa,cc=np.meshgrid(grid,grid)
states=np.zeros((*aa.shape,2));states[...,0]=1.5;states[...,1]=.5
dt=.01
full_times=np.arange(0,8+dt/2,dt)
_,truth=simulate(T=8,h=dt,method="reference")
rng=np.random.default_rng(seed)
observed=np.array([[np.interp(v,full_times,truth[:,j]) for j in range(2)] for v in times])
observed+=rng.normal(0,noise,observed.shape)
observed[times==0]=[1.5,.5]  # 初值被本卡假设为已知，不当作带噪未知量。
loss=np.zeros_like(aa)
obs_indices=np.rint(times/dt).astype(int)
max_obs=int(max(obs_indices))
for i in range(len(full_times)):
    if i in obs_indices:
        for row in np.where(obs_indices==i)[0]:
            loss+=np.sum((states-observed[row])**2,axis=-1)/len(times)
    if i==max_obs:
        best_at_obs=np.unravel_index(np.argmin(loss),loss.shape)
    if i==len(full_times)-1:
        break
    def field(s):
        return np.stack([s[...,0]*(aa-s[...,1]),s[...,1]*(s[...,0]-cc)],axis=-1)
    k1=field(states);k2=field(states+dt*k1/2);k3=field(states+dt*k2/2);k4=field(states+dt*k3)
    states+=dt*(k1+2*k2+2*k3+k4)/6
best=np.unravel_index(np.argmin(loss),loss.shape)
near=loss<=loss.min()+max(.0005,noise**2)
held_error=np.linalg.norm(states-truth[-1],axis=-1)
fig,axs=plt.subplots(1,2,figsize=(10,3.6),layout="constrained")
im=axs[0].imshow(loss,origin="lower",extent=[.6,1.4,.6,1.4],aspect="auto")
axs[0].set(xlabel="候选 a（1/年）",ylabel="候选 c（1/年）",title="观测位置的平均平方差")
fig.colorbar(im,ax=axs[0])
axs[1].scatter(loss[near],held_error[near],s=10,alpha=.5)
axs[1].set(xlabel="候选在观测窗口的误差",ylabel="第8年的状态距离（百只）")
plt.show()
display(table([[aa[best],cc[best],loss[best],held_error[best],int(near.sum())]],
    columns=["网格最优a","网格最优c","拟合误差","第8年误差","近似合格网格数"]))
print("平方差用于比较候选；近似合格阈值是本卡的演示选择，不是统计置信区间。")
