## 2 换变量，把根式和三角式送回分式

![根式换元对应两个变量，半角换元先在各自区间内工作](https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/main/N4-2/%E5%9B%BE%E7%A4%BA/F4-2-substitution.png)

知道有理函数能处理，就可以尝试把其他函数改写成它。对 $\int\sqrt{x-1}/x\,dx$，在 $x>1$ 上令 $u=\sqrt{x-1}$，便有 $x=u^2+1$、$u>0$。由 $dx/du=2u$，小宽度也必须跟着换，记作 $dx=2u\,du$。于是
$$\int\frac{\sqrt{x-1}}x\,dx=2\int\frac{u^2}{u^2+1}\,du
=2\int\left(1-\frac1{u^2+1}\right)du.$$
求导表给出原函数 $2(\sqrt{x-1}-\arctan\sqrt{x-1})$。

三角有理式可用 $u=\tan(x/2)$。在 $((2k-1)\pi,(2k+1)\pi)$ 内，高中倍角公式及 $x=2\arctan u+2k\pi$ 给出
$$\sin x=\frac{2u}{1+u^2},\quad\cos x=\frac{1-u^2}{1+u^2},\quad dx=\frac2{1+u^2}\,du.$$
所以 $\int dx/(2+\cos x)$ 化为 $\int2\,du/(u^2+3)$，各段上得到
$$H(x)=\frac2{\sqrt3}\arctan\frac{\tan(x/2)}{\sqrt3}.$$

### 🧠 思维实验 `4-2-E12`　两张纸上的原函数能接起来吗

两位同学分别在 $\pi$ 左右算出了 $H$，各自都可加常数。原被积函数 $1/(2+\cos x)$ 在 $\pi$ 处有定义。你认为原函数必须断开，还是可以给两段选择不同常数，把它们接起来？提出一种检查接续的方法。

✍️ 先在纸上画出你设想的接法，再打开工具核对。

<details><summary>思维实验解析</summary>

<details><summary>提示 1 · 方向</summary>

两段都可以各加一个常数。

</details>

<details><summary>提示 2 · 关键步骤</summary>

先比较左右端点的极限，再判断需要改变哪一段。

</details>

<details><summary>提示 3 · 完整解答</summary>

可以用不同常数接续两段。先使两侧极限相等，再核查接点的导数。

</details>

接续的具体数值留给下一道预测题；不要提前运行。

</details>

### 预测题 `4-2-Y3`　该平移哪一段

要把左右两段接起来，你预测右段需要怎样移动？

- **A**　向上平移。
- **B**　向下平移。
- **C**　无须平移。

**先不要运行！** 写下预测，再打开 [半角换元交互页与观察题 4-2-G1](https://chengqian212.github.io/xin-gaoshu-yuanliu/N4-2/%E4%BA%A4%E4%BA%92/I4-2-branch.html)，选择后揭晓。让观察点逐渐靠近 $\pi$，比较平移前后两侧的值。

下一格仍做这项接续比较。把 `eps` 从 `0.1` 改为 `0.001`，观察两侧的差怎样变化；允许 $10^{-4}\le\texttt{eps}\le0.1$。

<details><summary>预测题解析</summary>

<details><summary>提示 1 · 方向</summary>

想想反正切的取值范围。

</details>

<details><summary>提示 2 · 关键步骤</summary>

分别判断从左、右靠近分界点时半角正切的符号。

</details>

<details><summary>提示 3 · 完整解答</summary>

选 A。左段极限为正，右段为相反数，应向上移动右段，使两侧相接。

</details>

具体平移量及接点可导性见实验后的正文。

</details>
