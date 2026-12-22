# 先预测并算出减半时间，再运行。只把k从1改为2作比较。
k = 1.0

require_choice(k, (0.5, 1.0, 2.0), "k")
t = np.linspace(0, 8, 401)
half_time = math.log(2)/k
td = np.linspace(0, 3, 401)
speed_difference = linear_v(td, k, 20)-linear_v(td, k, 0)
fig, axes = plt.subplots(1, 2, figsize=(10, 3.6), constrained_layout=True)
axes[0].plot(t, linear_v(t, k, 0), color="#527a91", label="初速度0")
axes[0].plot(t, linear_v(t, k, 20), color="#298974", label="初速度20")
axes[0].axhline(9.8/k, color="#d99441", ls=":", label="稳定速度")
axes[0].set(xlabel="时间/秒", ylabel="向下速度/米每秒", title="两次运动")
axes[0].legend()
axes[1].plot(td, speed_difference, color="#298974", label="两次速度的差")
axes[1].axhline(10, color="#a7adb3", ls="--")
axes[1].axvline(half_time, color="#d99441", ls="--", label=f"减半时间{half_time:.3f}秒")
axes[1].scatter([half_time], [10], color="#d99441", zorder=3)
axes[1].set(xlabel="时间/秒", ylabel="速度差/米每秒", title="从20缩到10")
axes[1].legend()
plt.show()
print(f"k={k:g}每秒：速度差减半时间 = {half_time:.6f}秒。")
print("把k从1改为2，比较结果与纸上预测；E2的计算和解释按折叠答案自查。")
