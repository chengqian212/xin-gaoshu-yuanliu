# 只改length=1或0.5 m；end=60或80 s；dt=0.01或0.005 s。
length = 1.0
end = 60.0
dt = 0.01
number("length", length, .25, 1.5); number("end", end, 20, 80); number("dt", dt, .0025, .02)
def gain_acceleration(t, x, v):
    return -4*x + (.8/(1+(x/length)**2)-.4)*v
fig, axes = plt.subplots(1, 2, figsize=(10, 3.4))
rows = []
for h, col in [(dt, BLUE), (dt/2, ORANGE)]:
    t, x, v = rk4(gain_acceleration, end, h, .01, 0.)
    mask = t >= end-10
    rows.append([h, f"{np.max(np.abs(x[mask])):.6f}", f"{np.max(np.abs(v[mask])):.6f}"])
    axes[0].plot(t, x, color=col, label=f"dt≤{h:g} s")
    axes[1].plot(x[mask], v[mask], color=col, label=f"末10秒，dt≤{h:g}")
axes[0].set(xlabel="时间/s", ylabel="位移/m")
axes[1].set(xlabel="位移/m", ylabel="速度/(m/s)")
for ax in axes: ax.legend(); ax.grid(alpha=.25)
plt.tight_layout(); plt.show()
table(["最大步长/s", "末10秒最大位移/m", "末10秒最大速度/(m/s)"], rows)
print("固定增益会持续放大扰动；此处改成随位移降低的增益。有限轨迹和减半步长只支持当前数值比较。")
