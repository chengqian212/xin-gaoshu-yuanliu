eps = 0.01  # 正数，1e-8 至 0.1；再试 0.0001
answer = None  # 填自己选择的 delta；例如尝试后再更换候选值
if not 1e-8<=eps<=.1:raise ValueError('eps 请选 1e-8 至 0.1。')
certificate(answer,eps)
xx=np.linspace(-.2,.2,402)[1:-1]
fig,ax=plt.subplots()
ax.plot(xx,abs(1-sinc(xx)),label='样本误差')
ax.plot(xx,xx**2/2,'--',label='逐点二次上界')
ax.axhline(eps,color='C3',linestyle=':',label='指定误差')
ax.plot(0,0,'o',markerfacecolor='white',markeredgecolor='C0',markersize=5)
ax.set(xlabel='x / 弧度',ylabel='比值的绝对误差');ax.legend()
plt.tight_layout();plt.show()
