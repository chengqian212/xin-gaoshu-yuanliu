b, Amax, D = .5, 4., 10.
V_values=[6.,10.]
if b<=0 or Amax<=0 or D<=0 or min(V_values)<=0:raise ValueError("b、Amax、D和V均须为正。")
table([dict(V_m_s=V,所需A_m_s2=b*V,上限A_m_s2=Amax,可行=b*V<=Amax) for V in V_values])
def distance_at(t):return float(fall_position(t,b,Amax,0.))
upper=1.
while distance_at(upper)<D:upper*=2
lo,hi=0.,upper
for _ in range(50):
    mid=(lo+hi)/2
    if distance_at(mid)<D:lo=mid
    else:hi=mid
arrival=(lo+hi)/2
print(f"恒定最大输入的到达时间约 {arrival:.8f} s，二分区间宽 {hi-lo:.3g} s。")
print(f"到达时速度约 {float(fall_speed(arrival,b,Amax)):.5f} m/s。")
t=np.linspace(0,
    arrival*1.1,
    250)
fig,ax=plt.subplots()
ax.plot(t,
    fall_position(t,
        b,
        Amax),
    color=BLUE)
ax.axhline(D,
    color=ORANGE,
    ls="--")
ax.set(xlabel="t / s",
    ylabel="水平位置 / m")
plt.show()
