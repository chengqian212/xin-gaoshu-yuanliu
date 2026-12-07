ps=[1,1.01,2]
K=6  # 再改为 12
assert K in [3,6,12] and all(p in [0.99,1,1.01,2] for p in ps)
Rs=np.geomspace(1,10.0**K,180)
fig,ax=plt.subplots();rows=[]
for p in ps:
    values=area_power(p,Rs)
    ax.semilogx(Rs,values,label=f'p={p:g}')
    rows.append([p,f'{values[-1]:.6f}',f'{values[-1]-area_power(p,10.0**(K-1)):.6f}'])
ax.set(xlabel='R',ylabel='从 1 到 R 的面积');ax.legend();plt.show()
table(['p','截断面积','最后十倍区间新增面积'],rows)
