回到刚才的情境，按位移和路程说明甲、乙的判断，完成解释自查 `5-1-J1`。默认情形下，位移为0，路程为 $1/2$ 米，前后两块三角形各有 $1/4$ 的面积。保留速度的正负，两段贡献抵消；取绝对值后，两段路程相加。一般定积分给出横轴上方面积减下方面积，几何面积总和则为 $\int|f|$。

矩形和还保留了几种运算规则。设 $f,g$ 在 $[a,b]$ 上可积，$a<c<b$，$\alpha,\beta$ 为常数。

- 线性性为 $\int_a^b(\alpha f+\beta g)\,\mathrm dx=\alpha\int_a^bf\,\mathrm dx+\beta\int_a^bg\,\mathrm dx$。同一取点下逐项分配常数，再取极限。
- 区间可加性为 $\int_a^bf=\int_a^cf+\int_c^bf$。把同一批局部贡献在 $c$ 处分成两组。
- 若区间内处处 $f\le g$，则 $\int_a^bf\le\int_a^bg$。相同分割下每一项保序，取极限后仍保序。

常数函数的积分为 $C(b-a)$，所以 $m\le f\le M$ 给出 $m(b-a)\le\int_a^bf\le M(b-a)$。还约定同端点积分为0，反向积分 $\int_b^af=-\int_a^bf$。这些性质要求相关积分存在；比较性还需要整个区间上的大小关系，少数测点不足以保证它。

<details><summary>提示 1 · 方向</summary>

明确甲乙各自在累积什么。

</details>

<details><summary>提示 2 · 关键步骤</summary>

在换向时刻分开，再决定正负贡献怎样合并。

</details>

<details><summary>提示 3 · 完整解答</summary>

甲可指位移，乙可指路程。到0.75秒时，精确值分别为-3/16米与5/16米；跨换向点的矩形仍可能带近似误差。

</details>
