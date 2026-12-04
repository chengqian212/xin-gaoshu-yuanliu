window = 1.0                  # 比较窗口，0.01至2
if not (np.isfinite(window) and .01<=window<=2): raise ValueError('window应在0.01至2内。')
x=np.linspace(-window,window,301)
models=[('x³',lambda z:z**3),('x⁴',lambda z:z**4),('−x⁴',lambda z:-z**4),('|x|',np.abs)]
fig,axes=plt.subplots(1,4,figsize=(10,2.5),layout='constrained')
for ax,(name,f) in zip(axes,models):
    ax.plot(x,f(x));ax.scatter([0],[0]);ax.set_title(name);finish(ax,'x','f(x)')
plt.show()
