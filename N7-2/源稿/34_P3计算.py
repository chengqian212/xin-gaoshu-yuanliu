b_interval=(.45,.55)
v0, g, T, n = 0., 9.8, 4., 8
low_b,high_b=b_interval
if not 0<low_b<=high_b or v0<0 or T<=0 or not isinstance(n,int) or n<1:
    raise ValueError("0<b下界≤b上界，v0非负，T为正，n为正整数。")
t=np.linspace(0,T,301)
lower=fall_speed(t,high_b,g,v0)
upper=fall_speed(t,low_b,g,v0)
fig,ax=plt.subplots()
ax.fill_between(t,lower,upper,alpha=.2,color=BLUE,label="由单调性确定的范围")
for b in np.linspace(low_b,high_b,5):ax.plot(t,fall_speed(t,b,g,v0),lw=1)
ax.set(xlabel="t / s",ylabel="速度 / (m/s)")
ax.legend()
plt.show()
position_low=float(fall_position(T,high_b,g,v0))
position_high=float(fall_position(T,low_b,g,v0))
M=high_b*(g+high_b*v0)
rows=[]
for count in [n,10*n]:
    rows.append(dict(积分段数=count,参数导致的终点位置范围宽_m=position_high-position_low,
                     梯形共同误差界_m=M*T**3/(12*count**2)))
table(rows)
