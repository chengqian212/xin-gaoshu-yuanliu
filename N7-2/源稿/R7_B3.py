# 先记录预测，再运行；从显示的两个路程算差。
c = 0.25
answer_C2 = None

require_choice(c, (0.0, 0.25, 0.5), "c")
t = np.linspace(0, 5, 401)
s_no = float(glide_s(1.0, 0.0))
s_now = float(glide_s(1.0, c))
print("前1秒路程（米）：")
print(f"只有一次阻力：{s_no:.6f}")
print(f"当前c={c:g}：{s_now:.6f}")
# 按显示的两个数求差，保证学生的数据与检查对象相同。
expected_C2 = round(s_no, 6)-round(s_now, 6)
state_C2 = check_answer("7-2-C2", answer_C2, expected_C2, (float(c),), 0.002, "米")
fig, ax = plt.subplots(figsize=(8, 3.5), constrained_layout=True)
ax.plot(t, glide_v(t, 0), color="#527a91", label="只有一次阻力")
ax.plot(t, glide_v(t, c), color="#298974", label=f"当前平方阻力c={c:g}")
ax.set(xlabel="时间/秒", ylabel="向前速度/米每秒", title="同初速度、同一次阻力，只改变平方项")
ax.legend(); plt.show()
if answer_C2 is not None:
    print(f"路程差核对：{s_no:.6f} − {s_now:.6f} = {expected_C2:.6f}米。")
    print("这个差值表示当前模型在前1秒比仅一次阻力少走的距离。")
else:
    print("先用两个路程做减法，填answer_C2后再运行；原来的预测也要回看。")
