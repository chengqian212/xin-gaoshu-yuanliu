# 先看三段表格，自己计算后再填答案。
H = 1.0
answer_C1 = None

require_choice(H, (0.5, 1.0, 2.0), "H")
lengths, speeds = coarse_A(H, rounded=True)
print("A轨三段（各用中点速度估计）：")
print("段号    路长/米       中点速度/米每秒")
for i, (distance, speed) in enumerate(zip(lengths, speeds), 1):
    print(f"{i}       {distance:.6f}       {speed:.6f}")
expected_C1 = float(np.sum(lengths/speeds))
state_C1 = check_answer("7-2-C1", answer_C1, expected_C1, (float(H),), 0.002, "秒")

if answer_C1 is not None:
    print("\n逐段核对：", " + ".join(f"{q:.6f}" for q in lengths/speeds),
          f" = {expected_C1:.6f} 秒")
    print("A轨分得更细时的中点速度近似：")
    for n in (3, 12, 120, 1200):
        ds, vv = coarse_A(H, n)
        print(f"{n:4d}段：{np.sum(ds/vv):.6f} 秒")
    tracks = race_tracks(H)
    print("\n三条轨道：长度/米    总用时/秒")
    for tr in tracks:
        print(f"{tr['name']}：{tr['length']:.6f}    {tr['time'][-1]:.6f}")
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.6), constrained_layout=True)
    for tr, color in zip(tracks, COLORS):
        axes[0].plot(tr["x"], tr["h"], color=color, label=tr["name"])
        axes[1].plot(np.linspace(0, 1, len(tr["time"])), tr["time"], color=color, label=tr["name"])
    axes[0].invert_yaxis(); axes[0].set(xlabel="水平距离/米", ylabel="下降高度/米")
    axes[1].set(xlabel="沿各自轨道参数的进度（非共同路长）", ylabel="累计时间/秒")
    axes[0].legend(); axes[1].legend(); plt.show()
    print("粗分值是近似；积分把沿路的小段时间连续累加。")
else:
    print("先把三段时间相加，填answer_C1后再运行，查看逐段核对及三轨比较。")
