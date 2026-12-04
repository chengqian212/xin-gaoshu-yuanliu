d = 1.0                       # 杆长，米，d>0
heights = [0.6,1.2,1.8]       # 米，每项在(0,2d)内
if not (np.isfinite(d) and d>0 and all(np.isfinite(h) and 0<h<2*d for h in heights)):
    raise ValueError('须满足d>0，且每个高度在(0,2d)内。')
rows=[]
for h in heights:
    r=np.sqrt(d*d/4-h*h/16); rows.append([h,r,np.pi*r*r*h])
table(['高 / m','半径 / m','容量 / m³'],rows)
fig,ax=plt.subplots(figsize=(7,2.8),layout='constrained')
ax.bar([str(h) for h in heights],[row[2] for row in rows],color='#287e8d')
finish(ax,'高度 / m','容量 / m³');plt.show()
