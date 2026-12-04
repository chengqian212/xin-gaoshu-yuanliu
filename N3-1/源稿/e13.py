tol = 0.005     # 允许绝对误差；再试0.001、0.000001
answer_x = None # 填最大合格候选；无合格候选填 "none"
xs = np.array([0.005,0.01,0.02,0.05,0.1,0.2])
error = xs-np.log1p(xs)
bound = xs*xs/(1+xs)
fig,ax = plt.subplots(figsize=(8.4,3.1),constrained_layout=True)
ax.loglog(xs,error,'o-',label='实际误差 x-ln(1+x)')
ax.loglog(xs,bound,'s--',label='保证上界 x²/(1+x)')
ax.set(xlabel='x',ylabel='绝对误差');ax.grid(alpha=0.2);ax.legend()
plt.show()
show_table(['候选x','实际误差','保证上界'],zip(xs,error,bound))
result_C1 = check_choice(tol,answer_x)
