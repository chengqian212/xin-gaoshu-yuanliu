a = 1.0             # 可改，基点
h = 0.1             # 可改，横向步长
answer_dy = None     # 先填预测；改参数后重新填写
valid(a,-2,2,'a'); valid(h,-.3,.3,'h')
dy=2*a*h
delta=dy+h*h
check('2-4-C1',answer_dy,dy,(a,h))
table(['dx','dy','Δy','余项'],[(h,dy,delta,h*h)])
fig,axes=plt.subplots(1,2,figsize=(8,3))
xs=np.linspace(a-.4,a+.4,201)
axes[0].plot(xs,xs**2,label='曲线');axes[0].plot(xs,a*a+2*a*(xs-a),label='切线')
axes[0].scatter([a+h,a+h],[a*a+delta,a*a+dy]);axes[0].set(xlabel='x',ylabel='y');axes[0].legend()
axes[1].scatter([0,0],[dy,delta],color=['#bf7927','#168b88'])
axes[1].annotate('T 切线变化',(0,dy),xytext=(8,-15),textcoords='offset points')
axes[1].annotate('Q 真实变化',(0,delta),xytext=(8,8),textcoords='offset points')
pad=max(h*h*.5,.001);axes[1].set(xlim=(-.4,.6),ylim=(dy-pad,delta+pad),xticks=[],ylabel='从P量起的纵向变化')
for ax in axes:ax.grid(alpha=.2)
fig.tight_layout();plt.show()
