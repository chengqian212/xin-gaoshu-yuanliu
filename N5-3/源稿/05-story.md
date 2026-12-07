## 五　欧拉怎样让阶乘走出整数

阶乘把从1到 $n$ 的整数乘起来，$3!=6$，并规定 $0!=1$。欧拉研究了如何在这些整数取值之间插入新的数值。他在 E19 论文中给出一种积分表示，档案记为1729年写成、1738年发表。用现代符号写为

$$H(s)=\int_0^1(-\ln u)^sdu\qquad(s>-1).$$

令 $t=-\ln u$，则 $u=e^{-t}$，宽度变化为 $du=-e^{-t}dt$；$u$ 从0向1移动时，$t$ 从无穷远向0移动。在内部有限区间先换元再取极限，得到 $H(s)=\int_0^\infty t^s e^{-t}dt$。今天令 $z=s+1$，定义伽马函数

$$\Gamma(z)=\int_0^\infty t^{z-1}e^{-t}dt\qquad(z>0).$$

![同一个积分的两个困难端点](https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/main/N5-3/%E5%9B%BE%E7%A4%BA/F5-3j_%E4%BC%BD%E9%A9%AC.png)

图以 $z=1/2$ 为例。把积分在1处分开，左边要检查原点附近无限升高的曲线，右边要检查无穷远处的累积。[欧拉原文与英译入口](https://scholarlycommons.pacific.edu/euler-works/19/)
