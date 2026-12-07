degree = 1  # 依次试 0、2
if type(degree) is not int or not 0<=degree<=5:
    raise ValueError('degree 请取 0 至 5 的整数')
R=x**degree
factor=sp.expand(sp.diff(R,x)-2*x*R)
primitive=R*sp.exp(-x*x)
print('R、生成的因子 f、原函数'); display(R,factor,primitive)
print('精确导数残差'); display(sp.simplify(sp.diff(primitive,x)-factor*sp.exp(-x*x)))
grid=np.linspace(-2,2,300)
plt.plot(grid,values(factor*sp.exp(-x*x),grid),label='构造的被积函数')
plt.plot(grid,np.exp(-grid*grid),'--',label='原高斯函数')
plot_end()
