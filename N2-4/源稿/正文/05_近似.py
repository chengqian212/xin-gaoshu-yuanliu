radius = 10.0       # 可改，mm
eps = 0.01          # 可改，mm
answer_E_pi = None  # 先填严格上界E/π的预测
valid(radius,1,100,'radius');valid(eps,1e-8,radius/2,'eps')
E1=2*np.pi*radius*eps
E=np.pi*(2*radius*eps+eps**2)
check('2-4-C2',answer_E_pi,E/np.pi,(radius,eps))
steps=np.array([-eps,0,eps])
table(['h / mm','真实ΔA / mm²','dA / mm²','E₁ / mm²','E / mm²'],
      [(v,np.pi*(2*radius*v+v*v),2*np.pi*radius*v,E1,E) for v in steps])
hh=np.linspace(-eps,eps,201)
fig,ax=plt.subplots()
ax.plot(hh,abs(np.pi*(2*radius*hh+hh**2)),label='实际面积误差')
ax.axhline(E1,linestyle='--',label='$E_1$');ax.axhline(E,linestyle=':',label='$E$')
ax.set(xlabel='h / mm',ylabel='面积误差 / mm²');ax.legend();ax.grid(alpha=.2);plt.show()
