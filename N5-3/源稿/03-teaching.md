利用 $(2\sqrt{x})'=1/\sqrt{x}$，先在有限连续区间上求积分，得到

$$\int_\varepsilon^1\frac{dx}{\sqrt{x}}=2(1-\sqrt\varepsilon)\longrightarrow2.$$

而 $\int_\varepsilon^1 dx/x=-\ln\varepsilon\to+\infty$。两条曲线都无限高，积分性质却不同。窄条的宽度与高度共同决定面积，不能只看最高处。

若 $f$ 在 $(a,b]$ 上连续，在 $a$ 附近无界，就称 $a$ 为瑕点，并定义瑕积分

$$\int_a^b f(x)dx=\lim_{t\to a^+}\int_t^b f(x)dx.$$

有限极限存在时收敛，否则发散。对 $q>0$，原函数作差给出

$$\int_\varepsilon^1x^{-q}dx=
\begin{cases}-\ln\varepsilon,&q=1,\\
\dfrac{1-\varepsilon^{1-q}}{1-q},&q\ne1.\end{cases}$$

当 $0<q<1$，$\varepsilon^{1-q}\to0$，总面积为 $1/(1-q)$；$q\geq1$ 时发散。在 $0<x<1$ 上增大指数会提高曲线，在 $x>1$ 上却会压低曲线，所以这里与无穷远的收敛范围相反。

<details><summary>提示 1 · 方向</summary>

窄条的面积取决于宽度和高度，仅凭高度无界还无法判断。

</details>

<details><summary>提示 2 · 关键步骤</summary>

先从 ε 积到1，再看 ε 趋于0时，各项怎样变化。

</details>

<details><summary>提示 3 · 完整解答</summary>

$q=0.5$ 的总面积为2，$q=1$ 发散。$q=1$ 每缩小10倍截断距离都增加 $\ln10$，$q=0.5$ 的新增面积逐步缩小。图表让我们看到区别，原函数和极限运算则说明这种区别为什么会一直保持。

</details>

瑕点位于右端时，就从左侧逼近右端；位于内部时，两侧须各自收敛。

![内部瑕点两侧不能用抵消代替检查](https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/main/N5-3/%E5%9B%BE%E7%A4%BA/F5-3h_%E5%86%85%E7%91%95%E7%82%B9.png)

**找漏洞 `5-3-Q2`** 若直接用 $\ln|x|$ 在 $-1,1$ 作差，把 $\int_{-1}^1dx/x$ 算成0，错误发生在哪里？先指出所用区间的条件，再展开解释。

<details><summary>找漏洞的解释</summary>

$1/x$ 在0处无定义。正确做法是分别计算 $\int_{-1}^{-a}dx/x=\ln a$ 和 $\int_b^1dx/x=-\ln b$。$a,b\to0^+$ 时，它们分别趋于负无穷、正无穷，故反常积分发散。若强令 $a=b$，相加得到0，只说明一种对称配对抵消了；这与上一部分两个无穷端点的问题相同。

</details>
