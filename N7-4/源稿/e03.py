# 实验3：同一组解的两种表示。
z0 = (1.5, .5)          # 百只；再试 (1., 1.)
t, z = simulate(z0, T=15., h=.02, method="reference")
fig, axs = plt.subplots(1, 2, figsize=(10,3.4), layout="constrained")
axs[0].plot(t,z[:,0],label="兔子",color=BLUE)
axs[0].plot(t,z[:,1],"--",label="狐狸",color=ORANGE)
axs[0].set(xlabel="时间（年）",ylabel="数量（百只）"); axs[0].legend()
phase(axs[1],z,color=BLUE)
axs[1].axvline(1,color="gray",ls="--"); axs[1].axhline(1,color="gray",ls=":")
plt.show()
peaks = [find_peaks(z[:,j],prominence=1e-5)[0] for j in range(2)]
print("当前窗口检测到的首个峰值时间（年）",
      [float(t[p[0]]) if len(p) else "未检测到" for p in peaks])
