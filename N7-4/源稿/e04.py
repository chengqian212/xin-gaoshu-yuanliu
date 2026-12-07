# 实验4：相近初值的轨道与守恒量，不改变模型。
starts = [(1.5,.5), (1.55,.5)]    # 再加入 (1.,1.)
fig, axs = plt.subplots(1, 2, figsize=(10,3.3), layout="constrained")
rows = []
for z0 in starts:
    t,z = simulate(z0,T=20.,h=.02,method="reference")
    H = invariant(z)
    phase(axs[0],z,label=str(z0))
    axs[1].plot(t,H-H[0],label=str(z0))
    rows.append([*z0,H[0],np.max(np.abs(H-H[0]))])
axs[0].plot(1,1,"ko",label="平衡")
axs[1].set(xlabel="时间（年）",ylabel="H(t) − H(0)")
for ax in axs: ax.legend(fontsize=8)
plt.show()
display(table(rows,columns=["初始兔量","初始狐量","初始H","最大H漂移"]))
