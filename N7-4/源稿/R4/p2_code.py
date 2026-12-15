# 只改record_count为3或5，重新运行。其余条件固定。
record_count=5
if record_count not in (3,5):raise ValueError('record_count只取3或5。')
step=.05;nstep=40
tt=np.arange(nstep+1)*step
truth=np.column_stack([np.cos(tt),np.sin(tt)])
seen=np.linspace(0,nstep,record_count).astype(int)
# 两种记录数共用同一组检查时刻，便于直接比较。
possible_seen=np.linspace(0,nstep,5).astype(int)
unseen=np.array([i for i in range(nstep+1) if i not in possible_seen])
rng=np.random.default_rng(12)
# 小型网络：2个输入→12个中间值→2个速度。
params=[rng.normal(0,.25,(2,12)),np.zeros(12),rng.normal(0,.15,(12,2)),np.zeros(2)]
first=[np.zeros_like(p) for p in params];second=[np.zeros_like(p) for p in params]
def rollout(params):
    W,b,V,c=params;traj=[np.array([1.,0.])];hidden=[]
    for k in range(nstep):
        a=np.tanh(traj[-1]@W+b);hidden.append(a)
        traj.append(traj[-1]+step*(a@V+c))
    return np.array(traj),hidden
history=[]
for epoch in range(1,901):
    traj,hidden=rollout(params);W,b,V,c=params
    difference=traj[seen]-truth[seen];history.append(float(np.mean(difference**2)))
    # 沿完整求解过程反向传播：训练的是推进后的轨迹，而非给定的速度标签。
    forcing=np.zeros_like(traj);forcing[seen]=difference/record_count
    grads=[np.zeros_like(p) for p in params];adj=forcing[-1].copy()
    for k in range(nstep-1,-1,-1):
        a=hidden[k];gout=step*adj;ga=(gout@V.T)*(1-a*a)
        grads[0]+=np.outer(traj[k],ga);grads[1]+=ga
        grads[2]+=np.outer(a,gout);grads[3]+=gout
        adj=adj+ga@W.T+forcing[k]
    for j,g in enumerate(grads):
        first[j]=.9*first[j]+.1*g;second[j]=.999*second[j]+.001*g*g
        params[j]-=.01*(first[j]/(1-.9**epoch))/(np.sqrt(second[j]/(1-.999**epoch))+1e-8)
traj,_=rollout(params)
train_error=float(np.mean((traj[seen]-truth[seen])**2))
test_error=float(np.mean((traj[unseen]-truth[unseen])**2))
table([[record_count,train_error,test_error]],['学习记录数','学习时刻均方误差','未见时刻均方误差'])
fig,axs=plt.subplots(1,2,figsize=(11,3.8))
axs[0].plot(tt,truth[:,0],color='#78908b',label='生成记录的参考曲线')
axs[0].plot(tt,traj[:,0],color=BLUE,label='网络与求解器的曲线')
axs[0].scatter(tt[seen],truth[seen,0],color=ORANGE,label='学习记录')
axs[0].scatter(tt[unseen[::4]],truth[unseen[::4],0],facecolors='none',edgecolors='#333333',label='检查记录')
axs[0].set(xlabel='时间',ylabel='第一个数');axs[0].legend(fontsize=8)
axs[1].semilogy(np.maximum(history,1e-14));axs[1].set(xlabel='调整次数',ylabel='学习记录均方误差');fig.tight_layout();plt.show()
print('比较3个与5个记录的结果；在已知记录上拟合，不保证其他时间或其他起点都准确。')
