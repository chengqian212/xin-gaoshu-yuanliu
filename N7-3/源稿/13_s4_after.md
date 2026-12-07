同频时试 $x_p=at\sin\omega_0t$，逐次求导

$$x_p'=a\sin\omega_0t+a\omega_0t\cos\omega_0t,$$
$$x_p''=2a\omega_0\cos\omega_0t-a\omega_0^2t\sin\omega_0t.$$

最后一项与 $\omega_0^2x_p$ 抵消，留下 $2a\omega_0\cos\omega_0t$。取 $a=h/(2\omega_0)$ 即满足方程及零初值。异频时用齐次项抵消特解的初始位置，得到

$$x(t)=\begin{cases}\dfrac{h(\cos\Omega t-\cos\omega_0t)}{\omega_0^2-\Omega^2},&\Omega\ne\omega_0,\\[4pt]\dfrac{h}{2\omega_0}t\sin\omega_0t,&\Omega=\omega_0.\end{cases}$$

无阻尼时齐次项一直保留。同频的外包络线性增长，位移仍正负交替，这种理想增长称为共振。

一般结论由公式保证。异频时 $|x(t)|\le2h/|\omega_0^2-\Omega^2|$；同频时取 $t_n=(\pi/2+2\pi n)/\omega_0$，位移沿此列时刻趋于无穷。前提包括无阻尼、线性和持续驱动，真实弹簧可能先失去线性或损坏。

还可看[本节唯一的36秒动画](https://chengqian212.github.io/xin-gaoshu-yuanliu/N7-3/%E8%A7%86%E9%A2%91/V7-3_%E6%9C%89%E9%99%90%E6%97%B6%E7%AA%97.webm)，追踪16秒与80秒物理时窗中的差异。播放时间与物理时间分别标在画面内。接下来恢复阻尼，看看无限增长会怎样改变。

<details><summary>提示 1 · 方向</summary>

候选代入后，左端减右端须对所有时间恒为0；几个采样点接近0不够。

</details>

<details><summary>提示 2 · 关键步骤</summary>

单纯的余弦已经是齐次解，需要能留下非零余弦项的另一种形状。

</details>

<details><summary>提示 3 · 完整解答</summary>

`7-3-C1` 在 `omega=2` 时选B；改为1.5或2.01时选C。时间乘正弦的候选系数按同频2选定，不能沿用到其他频率。思维实验中，频差足够小就能在任意指定的有限时窗内保持相近；延长观察有帮助，却不能把某段数值图当作全时间证明。

</details>
