## 1　先把“多”与“增加”分开

![两种数量及一小段时间内的变化](https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/main/N7-4/%E5%9B%BE%E7%A4%BA/F01_context.png)

要解释数量起伏，先看数量变化得有多快。设 $t$ 的单位为年，$x(t),y(t)$ 分别为兔子、狐狸数量，单位为百只，$x=1.5$ 就表示约150只。短时间 $h$ 内的平均变化率为 $[x(t+h)-x(t)]/h$；当 $h$ 趋近0，若这个比值有极限，就叫导数，记为 $x'$，单位为百只/年。正负号表示当前增减，$y'$ 同理。

假定兔子食物充足，没有狐狸时净增长率为 $ax$；没有兔子时，狐狸按 $-cy$ 衰减。$a,c>0$。捕食把它们连起来，接下来要估算相遇规模。

### 🧠 思维实验 `7-4-E1`　两边都翻倍

![固定区域中两类动物的配对机会](https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/main/N7-4/%E5%9B%BE%E7%A4%BA/F01_pair.png)

在同一片区域，动物均匀混合。

1. 只把兔子数量翻倍，你估计狐狸遇到兔子的机会变为几倍？
2. 如果两类数量都翻倍，选2倍或4倍，并画几个点配对说明理由。

✍️ 先在纸上作出判断，再往下看模型怎样表示这种相遇。

在区域固定、均匀混合且捕食尚未饱和的假设下，每只狐狸遇到兔子的机会与兔子数量成正比，再乘狐狸数量，相遇规模便用 $xy$ 表示。兔子的损失为 $bxy$，摄食支持狐狸的净增长为 $dxy$，得到

$$\begin{cases}x'=ax-bxy=x(a-by),\\y'=-cy+dxy=y(-c+dx),\end{cases}\qquad a,b,c,d>0.\tag{1}$$

![同一次相遇在两个种群中分别记增减账](https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/main/N7-4/%E5%9B%BE%E7%A4%BA/F02.png)

**实验1。** 保持兔子数量相同，只改变 `fox_counts` 中的狐狸数量。先选一组你认为两种动物能同时增加的数量，再运行比较图中的增长与损失。
