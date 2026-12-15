# 只改这一行的狐量，单位：百只；兔量固定1.5百只。
fox_values = [.5, 1., 1.5]
x=1.5
rows=[]
for y in fox_values:
    if y<=0:raise ValueError('狐量须为正数。')
    rows.append([100*y,100*x,100*x*y,100*(x-x*y),100*x*y,100*y,100*(x*y-y)])
table(rows,['狐狸（只）','兔增长','兔损失','兔净变化','狐增长','狐死亡','狐净变化'])
fig,axs=plt.subplots(1,2,figsize=(10,3.5))
for ax,cols,title in [(axs[0],(1,2),'兔子'),(axs[1],(4,5),'狐狸')]:
    ax.bar(np.arange(len(rows))-.17,[r[cols[0]] for r in rows],width=.34,label='增长')
    ax.bar(np.arange(len(rows))+.17,[r[cols[1]] for r in rows],width=.34,label='损失')
    ax.set(xticks=np.arange(len(rows)),xticklabels=[str(r[0]) for r in rows],xlabel='狐量（只）',ylabel='变化率（只每年）',title=title);ax.legend()
fig.tight_layout();plt.show()
