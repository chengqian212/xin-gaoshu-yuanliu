### 前沿问题卡 P2　过渡区越窄，就逼近得越好吗

`1-5-P2`　🟢 比较误差　🟡 阅读定理条件

![用连续过渡段逼近阶跃，比较两种误差](https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/main/N1-5/%E5%9B%BE%E7%A4%BA/card2.png)

第四部分说明跳跃不能只改一个点来修补。若把附近一小段改成陡折线呢？ReLU 把负数变为零，其余保持原值；有限 ReLU 网络由连续运算组成，同样受连续性的限制。

Yarotsky 在 2017 年给出了指定平滑函数类的网络规模与逼近精度界。难点是兼顾误差和网络大小；光滑目标的保证不能直接用于阶跃。

#### 1　先比较误差的高度和范围

![阶跃与半宽为 w 的过渡段](https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/main/N1-5/%E5%9B%BE%E7%A4%BA/card2-step1.png)

仍取正文阶跃 $s$，用 $u_w(x)=\max(-1,\min(1,x/w))$ 逼近，$0<w\le1$。先预测 `w` 从 `0.2` 改为 `0.02` 的影响，再运行本卡下方原有代码，对照最大误差与平均绝对误差。

#### 2　算面积，再检查保证的范围

![误差在过渡区形成两片三角形](https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/main/N1-5/%E5%9B%BE%E7%A4%BA/card2-step2.png)

用三角形面积核实平均误差，再用零处连续性说明为何不能让每一点的误差都小于 $1$。对照原文 §3.2 Theorem 1 的目标函数限制，技术定义可暂略，先判断它是否包含阶跃。

<details><summary>参考解释与评价依据</summary>

最大误差为 $1$，总面积为 $w$，平均误差为 $w/2$。若连续函数在每一点误差都小于 $1$，负侧便有 $u(x)<0$，故 $u(0)\le0$；零处却要求 $u(0)>0$，矛盾。要说明采用哪种误差，也要区分网格观察与这份一般论证。

</details>

原文为 Yarotsky，[Error bounds for approximations with deep ReLU networks](https://arxiv.org/abs/1610.01145v3)，2017 年预印本 v3，§3、§3.2 Theorem 1。
