qs=[0.5,1]
K=4  # 再改为 8
assert K in [4,6,8] and all(q in [0.5,1,1.5] for q in qs)
eps=10.0**(-np.arange(1,K+1))
fig,ax=plt.subplots();rows=[]
for q in qs:
    A=near_area(q,eps)
    ax.plot(-np.log10(eps),A,'o-',label=f'q={q:g}')
    rows.append([q,f'{A[-1]:.8f}',f'{A[-1]-A[-2]:.8f}'])
ax.set(xlabel=r'$-\log_{10}\varepsilon$，向右更靠近 0',ylabel='已算面积');ax.legend();plt.show()
table(['q','从 ε 到 1 的面积','最后一次新增面积'],rows)
