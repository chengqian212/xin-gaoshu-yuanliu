# 改seed=0与0.001 m；反馈力a*v，a=0.8 N*s/m，阻力c=0.4 N*s/m。
seed = 0.001           # 初始位移/m，范围0至0.1
end = 20.0             # s，范围4至30
number("seed", seed, 0, .1); number("end", end, 4, 30)
t = np.linspace(0, end, int(100*end)+1)
x_feedback = free_motion(t, -.2, seed, 0.)
v_feedback = free_velocity(t, -.2, seed, 0.)
tf, forced, vf = rk4(lambda t,x,v: np.cos(2*t)-.4*v-4*x, end, .01, seed, 0.)
fig, axes = plt.subplots(1, 2, figsize=(10, 3.4))
axes[0].plot(t, x_feedback, color=ORANGE, label="速度反馈，初始扰动为seed")
axes[0].plot(tf, forced, color=BLUE, label="预定余弦外力，相同初始位移")
axes[1].plot(t, (v_feedback**2+4*x_feedback**2)/2, color=ORANGE, label="反馈模型的机械能")
axes[0].set(xlabel="时间/s", ylabel="位移/m")
axes[1].set(xlabel="时间/s", ylabel="机械能/J")
for ax in axes: ax.legend(); ax.grid(alpha=.25)
plt.tight_layout(); plt.show()
print(f"反馈模型末时刻能量 {((v_feedback[-1]**2+4*x_feedback[-1]**2)/2):.8g} J。")
print("将seed改为0，检验线性反馈模型是否会从精确静止自行产生运动。")
