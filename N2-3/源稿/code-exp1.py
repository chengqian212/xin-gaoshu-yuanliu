b_values=[1.2,1.5,1.8]  # 可把 1.2 改为 1.4
fig,axes=plt.subplots(1,2)
u=np.linspace(-1.5,1.5,300);theta=np.linspace(0,2*np.pi,300)
axes[0].plot(u*u,u,color='navy',label='抛物线')
rows=[]
for b in b_values:
    R2=(1-b)**2+1
    axes[0].plot(b+np.sqrt(R2)*np.cos(theta),np.sqrt(R2)*np.sin(theta),label=f'b={b}')
    v=np.linspace(.7,1.3,300)
    q=lambda z:(z*z-1)*(z*z+2-2*b)
    axes[1].plot(v,q(v),label=f'b={b}')
    rows.append((b,q(.99),q(1),q(1.01)))
axes[0].scatter([1],[1],color='crimson');axes[1].axhline(0,color='gray')
finish(axes[0],equal=True);finish(axes[1],'y','q(y)')
fig.tight_layout();plt.show()
table(['b','q(0.99)','q(1)','q(1.01)'],rows)
