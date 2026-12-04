<a id="frontier-cards"></a>

## 前沿问题卡

### 前沿问题卡 P1　连续，能保证多大的稳定范围

`1-5-P1`　🟢 算例　🟡 原文

![从正分差到允许的输入扰动](https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/main/N1-5/%E5%9B%BE%E7%A4%BA/card1.png)

第三部分从输出误差倒推输入范围。分类模型也需要这种保证，设两类分数之差为 $m(x)$，正值表示第一类领先。连续性能保证足够小的扰动不改判，却没告诉我们范围多大。

Hein 与 Andriushchenko 在 2017 年对分数连续可微（变化率也连续）的模型给出了稳定范围的下界。这比连续性要求更强；难点在于算出可信、又不过分保守的变化上界。

#### 1　斜率变大后，还同样稳定吗

![固定起点分差，改变斜率 k](https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/main/N1-5/%E5%9B%BE%E7%A4%BA/card1-step1.png)

取 $m(x)=1-kx$、$k>0$，起点为零。先预测 $k$ 从 $1$ 改为 $100$ 的影响，再求零分差位置。证明 $|h|<1/(2k)$ 时仍领先，并用 $h=2/k$ 检验范围之外的情形。

#### 2　上界估大了，会损失什么

![同一模型采用两种变化上界](https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/main/N1-5/%E5%9B%BE%E7%A4%BA/card1-step2.png)

若只知道 $|m(h)-1|\le L|h|$、$L\ge k$，比较 $L=k$ 与 $L=10k$ 给出的半径 $1/(2L)$。结合原论文 Theorem 2.1 后的局部上界讨论，解释保证为何可能保守。

<details><summary>参考解释与评价依据</summary>

两种模型都连续，零点分别为 $1$、$0.01$。所选开邻域内 $m(h)>1/2$，而 $m(2/k)=-1$。把上界估大十倍，给出的半径缩小十倍，函数本身却没变。需区分实际稳定范围与已证明的范围；本算例不代表真实分类器。

</details>

原文为 Hein、Andriushchenko，[Formal Guarantees on the Robustness of a Classifier against Adversarial Manipulation](https://proceedings.neurips.cc/paper_files/paper/2017/file/e077e1a544eec4f0307cf5c3c721d944-Paper.pdf)，2017，§2.1 Theorem 2.1、§5。
