h = 0.01      # 正的小间隔；再试0.001，范围(0,0.1]
assert 0<h<=0.1
xx = np.linspace(0,1,401)
fig,ax = plt.subplots(1,3,figsize=(10.5,3),constrained_layout=True)
xx_abs=np.linspace(-1,1,401)
ax[0].plot(xx_abs,np.abs(xx_abs));ax[0].set_title('内部尖角 |x|')
ax[1].plot(xx[1:],xx[1:]);ax[1].scatter([0],[0],facecolors='white',edgecolors='C0')
ax[1].scatter([0,1],[1,1],color='black');ax[1].set_title('只改端点值')
ax[2].plot(xx,np.sqrt(xx));ax[2].plot(xx,xx,'--',label='端点连线')
ax[2].scatter([0.25],[0.5],color='darkorange');ax[2].set_title('端点无有限导数')
for a in ax:a.set_xlabel('x');a.grid(alpha=0.2)
plt.show()
show_table(['函数','端点平均变化率','内部导数或差商'],[
 ('|x|',0,f'0点左差商 {abs(-h)/(-h):g}，右差商 {abs(h)/h:g}'),
 ('端点改值',0,'内部导数恒为1'),
 ('sqrt(x)',1,f'1/4处导数 {1/(2*np.sqrt(0.25)):g}，0点右差商 {1/np.sqrt(h):.7g}')])
