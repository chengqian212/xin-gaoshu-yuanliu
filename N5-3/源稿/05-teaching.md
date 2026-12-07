要讨论这个积分是否满足阶乘递推，先得确认它收敛。在 $0<t\leq1$ 上，

$$e^{-1}t^{z-1}\leq t^{z-1}e^{-t}\leq t^{z-1}.$$

由瑕积分的幂指数条件，原点段恰在 $z>0$ 时收敛。远端想用已知可积的 $t^{-2}$ 控制，只需证明 $t^{z+1}e^{-t}$ 最终不超过1。对 $t\geq1$，由 $1/x\leq1/\sqrt{x}$ 积分得到 $\ln t\leq2(\sqrt t-1)$，于是

$$t^{z+1}e^{-t}=e^{(z+1)\ln t-t}
\leq e^{2(z+1)\sqrt t-t}\longrightarrow0.$$

最后一步只需令 $v=\sqrt t$，看指数 $2(z+1)v-v^2\to-\infty$。因此充分大的 $t$ 上有 $t^{z-1}e^{-t}\leq t^{-2}$，比较法保证尾部收敛。

现在检验递推。$\Gamma(z+1)$ 比 $\Gamma(z)$ 多一因子 $t$，对 $t^z$ 求导恰好降低一次幂。将乘积求导式

$$(t^ze^{-t})'=zt^{z-1}e^{-t}-t^ze^{-t}$$

在有限区间上积分并移项，得到分部积分关系

$$\int_\varepsilon^R t^ze^{-t}dt
=\varepsilon^ze^{-\varepsilon}-R^ze^{-R}
+z\int_\varepsilon^R t^{z-1}e^{-t}dt.$$

表中两列相等，对应的正是这个有限区间等式。$z>0$ 使左端边界项趋于0，指数衰减使右端边界项趋于0；两端积分也已经证明收敛，于是可以取极限，得到

$$\Gamma(z+1)=z\Gamma(z),\qquad\Gamma(1)=\int_0^\infty e^{-t}dt=1.$$

从1出发反复递推，便有 $\Gamma(2)=1$、$\Gamma(3)=2$、$\Gamma(4)=6$，一般地 $\Gamma(n+1)=n!$。因此定义实数 $s>-1$ 的阶乘延伸为 $\Gamma(s+1)$，它在非负整数上与原阶乘一致，在整数之间也有确定取值。

<details><summary>提示 1 · 方向</summary>

检验几个整数值无法覆盖全部整数，可以寻找从一个值推出下一个值的关系。

</details>

<details><summary>提示 2 · 关键步骤</summary>

阶乘满足 $(n+1)!=(n+1)n!$。让积分中的幂次降低1，尝试乘积求导或分部积分。

</details>

<details><summary>提示 3 · 完整解答</summary>

所需关系是 $\Gamma(z+1)=z\Gamma(z)$，还需起始值 $\Gamma(1)=1$。有限区间中边界项不能随意删去；两端边界项消失和积分收敛之后，才得到反常积分的递推。这些条件与运算共同支持一般结论，数值吻合只核验有限例子。递推与整数取值本身也不保证实数延伸唯一，此处选定了一个积分定义。

</details>

**解释题 `5-3-J1`** 回到本节起点，用小号说明“先截断，再取极限”算的是什么；再用欧拉积分说明，为什么要把两个困难端点分开。回答时分别指出截断量、所需条件和最后的结论。

![本节问题与方法的谱系](https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/main/N5-3/%E5%9B%BE%E7%A4%BA/F5-3b_%E8%B0%B1%E7%B3%BB.png)

连线表示本节的问题联系，不代表直接的历史传承。文献链接见文末。
