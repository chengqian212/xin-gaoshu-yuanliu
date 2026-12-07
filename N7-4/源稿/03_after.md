对正数量，两式分别除以 $x,y$，得到 $x'/x=a-by$、$y'/y=-c+dx$。因为除数为正，符号不变。默认参数下，$y=1$ 使兔子变化率为零，$x=1$ 使狐狸变化率为零。

![四个区域的增减方向与实际轨道](https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/main/N7-4/%E5%9B%BE%E7%A4%BA/F03_regions.png)

图中箭头只表示方向。从右下区域出发，越过 $y=1$ 后兔子从增转减，狐狸还在增加；兔子随后降至 $x=1$，狐狸才到峰值。这解释了峰值错开，无须再加固定等待时间。

平衡要求两种变化率同时为零。非负区域的平衡为 $(0,0)$ 和 $(c/d,a/b)$；默认正平衡是 $(1,1)$。

### 预测题 `7-4-Y1`　3年以后，谁的数量多？

![从已知初值出发，等待比较同一时刻的两种数量](https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/main/N7-4/%E5%9B%BE%E7%A4%BA/F05.png)

保持实验3的参数和初值，先猜模型时间3年时哪一种数量较多。

- **A**　狐狸较多。
- **B**　兔子较多。

**先不要操作！** 先选一项，再[打开同步轨迹页](https://chengqian212.github.io/xin-gaoshu-yuanliu/N7-4/%E4%BA%A4%E4%BA%92/H01_%E5%90%8C%E6%AD%A5%E8%BD%A8%E8%BF%B9.html)提交预测、揭晓曲线。随后拖动时间，核对两种读法。

<details><summary>预测题解析</summary>

默认参数和初值下，3年时狐狸较多。读取同一时刻的两种数量，才能把时间曲线上的值配成相图中的一个点。

</details>

### 预测题 `7-4-Y2`　一种变化率为零，系统会停下吗？

![同在分界线上，但需要分别判断的两个状态](https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/main/N7-4/%E5%9B%BE%E7%A4%BA/F04.png)

在[方向判断页](https://chengqian212.github.io/xin-gaoshu-yuanliu/N7-4/%E4%BA%A4%E4%BA%92/H02_%E6%96%B9%E5%90%91%E5%88%A4%E6%96%AD.html)，逐个判断给定状态下兔子和狐狸的增减，重点检查分界线上的点。

**先不要操作！** 先在纸上判断两种变化率的符号，再到网页中分别选出方向，核对后看箭头。

<details><summary>预测题解析</summary>

例如 $(2,1)$ 只让兔子瞬间不增不减，狐狸仍增加，接着就会改变兔子的变化率。两种变化率同时为零才是平衡，单独一种为零只描述此刻。

</details>

[观看45秒短片](https://chengqian212.github.io/xin-gaoshu-yuanliu/N7-4/%E8%A7%86%E9%A2%91/V74_%E5%90%8C%E4%B8%80%E7%8A%B6%E6%80%81%E7%9A%84%E4%B8%A4%E7%A7%8D%E8%AF%BB%E6%B3%95.mp4)，在兔子峰值处暂停，辨认狐狸是否已转为减少。局部方向说明点怎样走；它还没有证明最后一定回到原点。

<details><summary>思维实验解析</summary>

默认初值下兔子先到峰值。兔子到峰值要求跨过 $y=1$，狐狸到峰值要求随后从右侧跨过 $x=1$。平衡初值没有这个峰值先后问题。代码只检测当前时间窗口中的峰值，不能替代下一部分的闭轨道证明。

</details>
