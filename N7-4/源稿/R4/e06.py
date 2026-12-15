# 只比较两种捕捞条件，其他参数和起点固定。
conditions=[.2,0.]
fig,axs=plt.subplots(1,2,figsize=(11,3.8),sharey=True)
rows=[]
for ax,q in zip(axs,conditions):
    t,z,mean,interval=fishing(q=q)
    ax.plot(t,z[:,0],color=BLUE,label='猎物鱼');ax.plot(t,z[:,1],color=ORANGE,label='捕食鱼')
    if interval:ax.axvspan(*interval,color='#b9d4c8',alpha=.35,label='取平均的一轮')
    ax.set(xlabel='时间（年）',title='有捕捞' if q else '停止捕捞');ax.legend()
    if mean is None:rows.append([q,'不足完整一轮','不足完整一轮'])
    else:rows.append([q,*list(mean*100)])
axs[0].set_ylabel('数量（百只）');fig.tight_layout();plt.show()
table(rows,['捕捞率（每年）','猎物周期平均（只）','捕食鱼周期平均（只）'])
