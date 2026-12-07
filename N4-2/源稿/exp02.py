p, q = 1, 1  # 再试 2,-1
A, B = 0, 0  # 填写你的待定系数
answer = None  # 提交当前系数组，例如 (整数,整数)
if not (all(type(v) is int and -2<=v<=2 for v in (p,q))
        and all(type(v) is int and -10<=v<=10 for v in (A,B))):
    raise ValueError('p,q 请在 [-2,2] 内取整数，A,B 请在 [-10,10] 内取整数')
residual = sp.expand(A*(x-2)+B*(x-3)-(p*x+q))
print('通分后的精确分子残差'); display(residual)
grid = np.linspace(-1,5,250)
plt.plot(grid,p*grid+q,label='目标分子')
plt.plot(grid,A*(grid-2)+B*(grid-3),'--',label='候选分子')
plot_end('分子值')
check_coefficients(answer,p,q,A,B)
