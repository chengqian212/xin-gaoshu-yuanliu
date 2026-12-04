b = 2.0       # 右端时间 s，范围(1,3]；再试1.2和3
assert 1<b<=3
k = (b*b+b+1)/(b+1)
xi_f = np.sqrt((b*b+b+1)/3)
xi_F = (b+1)/2
xi_common = 2*k/3
t = np.linspace(1,b,401)
fig,ax = plt.subplots(1,2,figsize=(10.5,3.2),constrained_layout=True)
ax[0].plot(t*t,t**3,label='同一t生成的参数曲线')
ax[0].plot(t*t,1+k*(t*t-1),'--',label='端点连线')
ax[0].set(xlabel='F (m)',ylabel='f (m)')
ax[1].plot(t,1.5*t,label="同一时刻 f'/F'")
ax[1].axhline(k,color='black',ls='--',label='端点增量比')
for name,z,color in [('单独f',xi_f,'C1'),('单独F',xi_F,'C2'),('共同',xi_common,'C3')]:
    ax[1].scatter([z],[1.5*z],color=color,label=name)
ax[1].set(xlabel='t (s)',ylabel='比值')
for a in ax:a.legend(fontsize=8);a.grid(alpha=0.2)
plt.show()
show_table(['要求','时刻t','同一时刻导数比'],[(name,z,1.5*z) for name,z in [('单独f',xi_f),('单独F',xi_F),('共同',xi_common)]])
