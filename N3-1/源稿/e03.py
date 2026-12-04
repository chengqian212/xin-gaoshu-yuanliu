roots = [1, 2, 3]   # 三个不同实根；再试 [0, 2, 4]
assert len(roots)==3 and len(set(roots))==3, '请填写三个不同实根'
P = np.poly1d(np.poly(roots))
dP, ddP = np.polyder(P), np.polyder(P,2)
root_layers = [np.sort(roots),np.sort(dP.r),np.sort(ddP.r)]
xx = np.linspace(min(roots)-0.3,max(roots)+0.3,501)
fig,ax = plt.subplots(1,3,figsize=(10.5,3.1),constrained_layout=True)
for a,f,rr,title in zip(ax,[P,dP,ddP],root_layers,['P',"P'", "P''"]):
    a.plot(xx,f(xx)); a.axhline(0,color='black',lw=0.7)
    a.scatter(rr,np.zeros(len(rr)),color='darkorange',zorder=4)
    a.set(xlabel='x',title=title); a.grid(alpha=0.2)
plt.show()
show_table(['层','根'],[(name,np.round(rr,6)) for name,rr in zip(['P',"P'","P''"],root_layers)])
