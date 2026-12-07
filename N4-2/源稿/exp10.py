terms = 1  # 再试 3
radius = 0.5  # 再试 3
if type(terms) is not int or not 1<=terms<=6 or not .5<=radius<=3:
    raise ValueError('terms 取 1 至 6 的整数，radius 在 [0.5,3] 内')
c=sp.Rational(1); R=x
for k in range(1,terms):
    c=2*c/(2*k+1)
    R+=c*x**(2*k+1)
residual=sp.expand(sp.diff(R,x)-2*x*R-1)
print('候选 R 与精确残差'); display(R,residual)
grid=np.linspace(-radius,radius,301)
plt.plot(grid,abs(values(residual,grid)),label='残差绝对值')
plot_end('残差绝对值')
