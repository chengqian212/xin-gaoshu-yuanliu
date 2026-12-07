## 3 少掉的那个因子，换元会带回什么

![同一指数与同一候选式，需要在整个区间上核对导数](https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/main/N4-2/%E5%9B%BE%E7%A4%BA/F4-2-gaussian.png)

回到开头的高斯函数。在 $x>0$ 令 $u=x^2$，则 $x=\sqrt u$、$dx=du/(2\sqrt u)$，因此
$$\int e^{-x^2}\,dx=\frac12\int u^{-1/2}e^{-u}\,du.$$
指数简单了，微分却带来根式。对于含 $x$ 的那道题，$x\,dx=du/2$ 恰好消去这一因子，才得到 $-e^{-x^2}/2+C$。

### 🧠 思维实验 `4-2-Q1`　在一个点通过检查够吗

有人把 $F=-e^{-x^2}/2$ 也交作 $\int e^{-x^2}\,dx$ 的答案，检查器只在 $x=1$ 核对。这份检查可能漏掉什么？你会再选哪个点检查？

✍️ 先不用程序，写下检查点和选择理由。

<details><summary>思维实验解析</summary>

<details><summary>提示 1 · 方向</summary>

原函数的导数必须在整个区间等于目标。

</details>

<details><summary>提示 2 · 关键步骤</summary>

检查候选式的复合求导，并另选一个正负号容易比较的点。

</details>

<details><summary>提示 3 · 完整解答</summary>

可选一个负数点检查。候选导数在该点为负，目标为正，因而不相等。

</details>

能给出一个有效反例点即可，不要求选同一个点。

</details>

### 预测题 `4-2-Y1`　求导后会与哪条曲线重合

$F'$ 与 $e^{-x^2}$ 的图像会有怎样的关系？

- **A**　整段重合。
- **B**　只在个别点相等。
- **C**　处处不同。

**先不要运行！** 先选一项，再到 [候选导数交互页与观察题 4-2-G2](https://chengqian212.github.io/xin-gaoshu-yuanliu/N4-2/%E4%BA%A4%E4%BA%92/I4-2-derivative.html) 选择后揭晓。

下一格把 `x0` 从 `1` 改为 `-1`，比较差商与两个被积函数的值；再把 `h` 从 `0.001` 改为 `0.00001`，看看差商的变化是否影响你的判断。观察点范围为 $-2\le x_0\le2$。

<details><summary>预测题解析</summary>

<details><summary>提示 1 · 方向</summary>

求导时要乘上指数内部的导数。

</details>

<details><summary>提示 2 · 关键步骤</summary>

将候选导数与目标相减，判断差何时为零。

</details>

<details><summary>提示 3 · 完整解答</summary>

选 B。两者只在观察区间内的一个点相等，整段并不重合。

</details>

差商可辅助观察，精确求导及残差才说明相等的范围。

</details>
