# 实验5：同初值、同终止时刻，比较缩步与换算法。
T = 18.                         # 再试36年
steps = [.1,.05,.025]
methods = ["euler","rk4"]        # 前沿P1可将rk4换成split
fig,axs = plt.subplots(1,2,figsize=(10,3.4),layout="constrained")
rows = []
for method in methods:
    errors = []
    for h in steps:
        t,z = simulate(T=T,h=h,method=method)
        _,ref = simulate(T=T,h=h,method="reference")
        error = np.max(np.linalg.norm(z-ref[:len(z)],axis=1))
        drift = np.nanmax(np.abs(invariant(z)-invariant(z[0])))
        rows.append([method,h,error,drift]); errors.append(error)
        if h == steps[0]: phase(axs[0],z,label=method)
    axs[1].loglog(steps,errors,"o-",label=method)
axs[1].set(xlabel="步长（年）",ylabel="同时间状态最大误差（百只）")
for ax in axs: ax.legend()
plt.show()
display(table(rows,columns=["算法","步长","状态误差","H漂移"]))
