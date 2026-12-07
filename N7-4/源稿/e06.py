# 实验6：比较捕捞率与完整周期平均。
a = 1.                           # 1/年；再试.8
q_values = [0.,.2,.8]            # 再加入 a 和 a+.1
answer = None                   # 7-4-C3，q的严格上界
check_value("7-4-C3",answer,a,(a,))
rows = []
fig,axs = plt.subplots(1,2,figsize=(10,3.3),layout="constrained")
for q in q_values:
    t,z = simulate(T=60.,h=.03,p=(a,1,1,1),q=q,method="reference")
    for j,ax in enumerate(axs): ax.plot(t,z[:,j],label=f"q={q:g}")
    if q < a:
        mean, period = cycle_mean(a,q)
        rows.append([q,1+q,a-q,*mean,period])
    else:
        print(f"q={q:g} 时没有正共存平衡，不套用正周期均值公式。")
for ax,name in zip(axs,["猎物鱼","捕食鱼"]):
    ax.set(xlabel="时间（年）",ylabel=name+"（百只）"); ax.legend(fontsize=8)
plt.show()
display(table(rows,columns=["q","平衡x","平衡y","周期平均x","周期平均y","周期（年）"]))
