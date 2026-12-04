span = 4.0                    # 显示范围，2至30
if not (np.isfinite(span) and 2<=span<=30): raise ValueError('span应在2至30内。')
x=np.linspace(-span,span,1001)
g=lambda z:z/(1+z*z)
gp=lambda z:(1-z*z)/(1+z*z)**2
gpp=lambda z:2*z*(z*z-3)/(1+z*z)**3
fig,axes=plt.subplots(3,1,figsize=(7,4.8),sharex=True,layout='constrained')
for ax,f,label in zip(axes,[g,gp,gpp],['g','g′','g″']):
    ax.plot(x,f(x));ax.axhline(0,color='gray',lw=.6)
    for z in [-np.sqrt(3),-1,0,1,np.sqrt(3)]: ax.axvline(z,color='gray',alpha=.2)
    finish(ax,'x',label)
plt.show()
