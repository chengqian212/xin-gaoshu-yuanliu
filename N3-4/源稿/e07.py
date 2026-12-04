a_curve = 1.0                 # 0.1至2
x_marks = [0,1,2]            # 0至2内的位置
if not (np.isfinite(a_curve) and .1<=a_curve<=2 and all(np.isfinite(z) and 0<=z<=2 for z in x_marks)):
    raise ValueError('a_curve应在0.1至2内，比较位置应在0至2内。')
x=np.linspace(-2,2,401);K=lambda z:2*a_curve/(1+4*a_curve*a_curve*z*z)**1.5
fig,axes=plt.subplots(1,2,figsize=(8,3),layout='constrained')
axes[0].plot(x,a_curve*x*x);axes[0].scatter(x_marks,[a_curve*z*z for z in x_marks])
axes[0].set_aspect('equal',adjustable='box');finish(axes[0],'x / 1 m','y / 1 m')
axes[1].plot(x,K(x));finish(axes[1],'x / 1 m','曲率 / (1/m)')
table(['位置x','二阶导数','曲率 / (1/m)'],[[z,2*a_curve,K(z)] for z in x_marks]);plt.show()
