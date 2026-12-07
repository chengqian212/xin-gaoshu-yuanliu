c = .5
if isinstance(c,bool) or not isinstance(c,Real) or not math.isfinite(c) or not .05 <= c <= .95:
    raise ValueError('c 请填写0.05到0.95之间的实数。')
table(['函数','平均高度','该高度对应的点'],
      [('x²',1/3,math.sqrt(1/3)),('阶梯函数',1-c,'请比较0、1与平均高')])
x = np.linspace(0,1,301)
fig,axes = plt.subplots(1,2,figsize=(8,3),layout='constrained')
axes[0].plot(x,x*x); axes[0].axhline(1/3,color='orange'); axes[0].set_title('连续曲线')
axes[1].plot([0,c],[0,0]); axes[1].plot([c,1],[1,1]); axes[1].axhline(1-c,color='orange')
axes[1].set_title('阶梯函数'); axes[1].set_ylim(-.1,1.1)
for ax in axes: ax.set_xlabel('x'); ax.set_ylabel('高度')
plt.show()
