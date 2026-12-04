base = 2.0       # 可改
direction = 1   # 可改，只取1或-1
valid(base,-3,3,'base')
if direction not in (-1,1):raise ValueError('direction只取1或-1。')
hs=direction*np.array([.1,.01,.001,.0001])
rho=3*base*hs**2+hs**3
table(['h','真实增量','线性变化','余项ρ','ρ/h'],zip(hs,3*base**2*hs+rho,3*base**2*hs,rho,rho/hs))
fig,ax=plt.subplots()
ax.loglog(abs(hs),abs(rho),'o-',label='|ρ|');ax.loglog(abs(hs),abs(rho/hs),'s-',label='|ρ/h|')
ax.set(xlabel='|h|，每大格相差10倍',ylabel='绝对值');ax.legend();ax.grid(alpha=.2);plt.show()
