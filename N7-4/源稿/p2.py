# 本格属于前沿P2，不计入正文10项实验。
N_values = [40,400,4000]
p_birth = .2
group_size = 10    # 需整除400；再试1、40
seed = 74
if not (0<p_birth<1 and isinstance(group_size,int) and group_size>0 and 400%group_size==0):
    raise ValueError("p须在0与1之间，组大小须为400的正整数因子。")
rng=np.random.default_rng(seed)
rows=[]
fig,axs=plt.subplots(1,2,figsize=(10,3.5),layout="constrained")
for N in N_values:
    draws=rng.binomial(N,p_birth,size=4000)
    rows.append([N,1,draws.mean(),draws.std(ddof=1)/draws.mean(),
                 np.sqrt((1-p_birth)/(N*p_birth))])
    axs[0].hist(draws/(N*p_birth),bins=25,density=True,histtype="step",label=f"N={N}")
for N,g in [(400,1),(400,group_size),(4000,10*group_size)]:
    draws=g*rng.binomial(N//g,p_birth,size=4000)
    rows.append([N,g,draws.mean(),draws.std(ddof=1)/draws.mean(),
                 np.sqrt(g*(1-p_birth)/(N*p_birth))])
    axs[1].hist(draws/(N*p_birth),bins=25,density=True,histtype="step",label=f"N={N},g={g}")
for ax in axs:
    ax.set(xlabel="出生数 / 理论平均出生数",ylabel="分布密度");ax.legend(fontsize=8)
plt.show()
display(table(rows,columns=["N","组大小g","样本均值","样本相对标准差","理论相对标准差"]))
