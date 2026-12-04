N = 10
assert isinstance(N,int) and 5 <= N <= 100
n = np.arange(1,N+1)
xn = 1/(2*np.pi*n)
zn = 1/((2*n+1)*np.pi)
Q = lambda t: t*np.sin(1/t)
D = lambda t: 2*t*np.sin(1/t)-np.cos(1/t)
table(['n','x_n处原商','z_n处原商','D(x_n)','D(z_n)'],
      [(int(n[i]),Q(xn[i]),Q(zn[i]),D(xn[i]),D(zn[i])) for i in [0,N//2,-1]])
fig, axes = plt.subplots(1,2,figsize=(9,2.6))
xx = np.linspace(0.004,0.16,800)
axes[0].plot(xx,Q(xx),label='原商的采样连线')
axes[0].plot(xx,xx,'--',color='gray'); axes[0].plot(xx,-xx,'--',color='gray')
axes[0].set(xlabel='x',ylabel='原商与 ±x 界')
axes[1].scatter(xn,D(xn),s=16,label='x_n')
axes[1].scatter(zn,D(zn),s=16,label='z_n')
axes[1].set(xlabel='趋零的两列位置',ylabel='导数商'); axes[1].legend()
plt.tight_layout(); plt.show()
