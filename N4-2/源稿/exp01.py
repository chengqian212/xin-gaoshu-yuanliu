x0 = 1  # 再试 -1
h = 0.001  # 再试 0.00001
if not -2<=x0<=2 or not 1e-7<=h<=.1:
    raise ValueError('x0 在 [-2,2] 内，h 在 [1e-7,0.1] 内')
F = lambda t: -np.exp(-t*t)/2
quotient=(F(x0+h)-F(x0))/h
print('观察点、差商、候选导数、目标值',x0,quotient,x0*np.exp(-x0*x0),np.exp(-x0*x0))
grid=np.linspace(-2,2,300)
plt.plot(grid,grid*np.exp(-grid**2),label='候选导数')
plt.plot(grid,np.exp(-grid**2),'--',label='目标')
plt.scatter([x0],[quotient],color='black',label='差商')
plot_end()
