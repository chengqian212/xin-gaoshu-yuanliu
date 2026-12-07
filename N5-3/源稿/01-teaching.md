圆盘半径是 $1/x$，底面积便是 $\pi/x^2$。厚度为 $\Delta x$ 时，圆盘体积近似为 $\pi\Delta x/x^2$。把薄片累加并让厚度趋于 0，得到定积分

$$V(R)=\pi\int_1^R\frac{dx}{x^2}=\pi\left(1-\frac1R\right).$$

这里 $\int_a^b f(x)dx$ 表示在有限区间上累加，若 $F'=f$，可用 $F(b)-F(a)$ 计算。$(-1/x)'=1/x^2$ 给出了本题的原函数。剩余差额 $\pi/R$ 趋于 0，所以小号的总体积为 $\pi$。

侧面窄环的周长约为 $2\pi/x$，宽度沿斜面量。下图把这段斜宽单独画出。

![窄环斜宽由勾股定理得到](https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/main/N5-3/%E5%9B%BE%E7%A4%BA/F5-3d_%E6%96%9C%E5%AE%BD.png)

$y=1/x$ 的导数为 $-1/x^2$，表示横向短距离 $\Delta x$ 对应的纵向变化约为 $-\Delta x/x^2$。勾股定理给出斜宽约为 $\sqrt{1+x^{-4}}\Delta x$，于是

$$S(R)=2\pi\int_1^R\frac1x\sqrt{1+x^{-4}}\,dx
\geq2\pi\int_1^R\frac{dx}{x}=2\pi\ln R.$$

$\ln$ 是以 $e\approx2.71828$ 为底的自然对数。右侧随 $R$ 无界增大，因此侧面积无界。不等式也控制了图外继续延伸的部分。体积用半径的平方累加，侧面积用周长与斜宽累加，衰减速度不同。“越来越细”还不足以判断总量。这里的侧面积论证采用现代积分方法。

<details><summary>提示 1 · 方向</summary>

比较薄圆盘与窄环各用到半径的几次幂。

</details>

<details><summary>提示 2 · 关键步骤</summary>

斜宽至少等于横向宽度，可先给侧面积找一个下界。

</details>

<details><summary>提示 3 · 完整解答</summary>

体积趋于 $\pi$，侧面积至少为 $2\pi\ln R$，随截断位置无界增长。回看纸上的两个小图，圆盘面积与窄环周长用到半径的不同次幂。只看半径变小，还无法确定累加后的总量。

</details>

[32 秒动画](https://chengqian212.github.io/xin-gaoshu-yuanliu/N5-3/%E8%A7%86%E9%A2%91/V5-3.mp4)把区间依次扩大 1 倍。比较 $1/x$ 与 $1/x^2$ 在新增区间的面积，暂停时想一想柱高为什么会不同。接下来用极限说明，衰减多快才能保证总面积有限。
