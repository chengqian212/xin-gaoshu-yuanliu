<details><summary>提示 1 · 方向</summary>

现在 $E'=[a(x)-c]v^2$。小位移时增益较大，位移较大时它会下降。

</details>

<details><summary>提示 2 · 关键步骤</summary>

$|x|=L$ 时 $a(x)=c$，但物体经过这个位置时速度通常不为0，因此 $L$ 不能直接当成极限振幅。要看一整次往返的供能与耗能。

</details>

<details><summary>提示 3 · 完整解答</summary>

线性模型没有幅度调节项。修改后的模型在小位移阶段补能，在较大位移阶段耗能，数值轨迹可能逐渐接近反复的闭合形状。减半步长后相近，只表明当前时间与参数下计算结果相互核对得上；它没有证明所有初值都收敛，也没有证明全局稳定性。

论文讨论两个耦合电路，源端有饱和增益，接收端有负载损耗，耦合还随距离改变。这里的单个机械振子仅检验幅度调节机制。传输效率需要计算供电与接收功率，完整工作频率还取决于两个电路的相互作用。文献在强耦合等条件下的结果已有理论与样机证据，本卡没有把它写成普遍保证。

</details>

原始依据为Sid Assawaworrarit、Xiaofang Yu、Shanhui Fan，*Robust wireless power transfer using a nonlinear parity-time-symmetric circuit*，Nature 546, 387至390，2017，doi 10.1038/nature22404。参考位置为正文387至388页的模型和增益饱和说明；本卡的机械类比方程与参数为教学设计。
