alpha = 1.0
x_end = 0.5
assert -2 <= alpha <= 2 and 0.05 <= x_end <= 0.5
xi = 2*x_end/3
Q = 1+alpha*x_end
D_end = 1+1.5*alpha*x_end
D_xi = 1+1.5*alpha*xi
table(['右端点x','原商Q(x)','端点导数商D(x)','一个内部点ξ','内部导数商D(ξ)'],
      [(x_end,Q,D_end,xi,D_xi)])
t = np.linspace(0,x_end,200)
fig, ax = plt.subplots(figsize=(7,2.6))
ax.plot(t,1+1.5*alpha*t,label='D(t)')
ax.axhline(Q,color='tab:orange',label='Q(x)')
ax.plot(xi,D_xi,'o',color='tab:red',label='一个共同点')
ax.set(xlabel='内部位置 t',ylabel='比值'); ax.legend(); plt.show()
