A = 0.2       # km/min²，范围 [-0.25, 0.25]
B = 0.04      # km/min³，范围 [-0.04, 0.04]
limit = 100   # 比较速度 km/h；再试130
assert -0.25<=A<=0.25 and -0.04<=B<=0.04
t = np.linspace(0,5,501)
v1 = 60*(2+A*(2*t-5))
v2 = 60*(2+B*(3*t*t-15*t+12.5))
fig,ax = plt.subplots(figsize=(8.4,3.2),constrained_layout=True)
ax.plot(t,v1,label='二次行程'); ax.plot(t,v2,label='三次行程')
ax.axhline(120,color='black',ls='--',label='平均速度120')
ax.axhline(limit,color='gray',ls=':',label=f'比较速度{limit:g}')
ax.set(xlabel='t (min)',ylabel='速度 (km/h)'); ax.legend(); ax.grid(alpha=0.2)
plt.show()
print('二次行程的匹配时刻', [2.5] if A!=0 else '全部内部时刻')
print('三次行程的匹配时刻', np.sort(np.roots([3,-15,12.5])) if B!=0 else '全部内部时刻')
print('二次行程 t=4 时速度',60*(2+3*A),'km/h')
