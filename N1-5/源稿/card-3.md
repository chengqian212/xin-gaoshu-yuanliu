### 前沿问题卡 P3　补上点值，计算机就能证明连续吗

`1-5-P3`　🟢 构造反例　🟡 查阅官方文档

![函数定义与连续性前提需要分别检查](https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/main/N1-5/%E5%9B%BE%E7%A4%BA/card3.png)

第四部分改点值的经验，也适用于数学软件。证明助手 Lean 的数学库 Mathlib 把实对数扩充为 $\ell(x)=\ln|x|$（$x\ne0$），并规定 $\ell(0)=0$。定义完整了，连续性是否也随之成立？

库中已有定理说明它恰在非零点连续。自动证明的困难还包括认准函数定义、找到合适定理，并证明每个前提；已有库定理不能直接替新题完成这些步骤。

#### 1　用一列输入检验补值

![正输入逐渐靠近零，输出留待计算](https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/main/N1-5/%E5%9B%BE%E7%A4%BA/card3-step1.png)

先预测 $\ell$ 在零处是否连续，再取 $x_n=e^{-n}$，算 $n=1,2,3$ 时的输出，并说明一般的 $n$ 会怎样。不必另写代码。

#### 2　删去一个条件会怎样

![内层输出须满足外层定理的条件](https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/main/N1-5/%E5%9B%BE%E7%A4%BA/card3-step2.png)

在官方文档找到 `ContinuousAt.log` 的非零条件。取 $g(x)=\sin x$，比较零与 $\pi/2$ 两处；再用 $g(x)=x$ 检验删去该条件的说法。无须安装 Lean。

<details><summary>参考解释与评价依据</summary>

$\ell(e^{-n})=-n$，没有趋于点值零，所以补值后仍不连续。正弦在两处都连续，但只有 $\pi/2$ 处内层值非零，可用该复合规则。取 $g(x)=x$ 便得到删去条件后的反例。解释应同时核对定义与前提，读懂签名不等于已编译新证明。

</details>

原始依据为 Mathlib 官方[Log.Basic 文档与源码](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Analysis/SpecialFunctions/Log/Basic.html)，定位 `Real.log_zero`、`Real.continuousAt_log_iff`、`ContinuousAt.log`。
