## 4. 给每根截线一点宽度

沿横轴把区域分成窄条，每条用一个矩形代替，就不必为每条曲线另找一种内接多边形。设连续非负函数为 $f(x)$，区间为 $[a,b]$、$a<b$。分点为 $a=x_0<x_1<\cdots<x_n=b$，第 $i$ 条宽为 $\Delta x_i=x_i-x_{i-1}$；在其中取代表点 $\xi_i$，矩形高为 $f(\xi_i)$。

### 🧠 思维实验 `5-1-E5`　同一小条，该选哪种高度

![用有限宽度的矩形近似曲线下的小条，取样高度有不同选择。](https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/5a61ae9fbbf27275688e9e8fdeca2baa042dc9d7/N5-1/%E5%9B%BE%E7%A4%BA/F4.png)

面对 $x^2$ 在 $[0,1]$ 下方的区域，三个同学分别选左端点、中点和右端点作高。哪一种能保证少算，哪一种能保证多算？

✍️ 先根据递增性写下判断，再比较计算结果。

### 预测题 `5-1-Y2`　先猜，再看矩形怎样盖住曲线

![用有限宽度的矩形近似曲线下的小条，取样高度有不同选择。](https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/5a61ae9fbbf27275688e9e8fdeca2baa042dc9d7/N5-1/%E5%9B%BE%E7%A4%BA/F4.png)

保持分段数相同，右端点和会高估、低估，还是无法判断？

**先作出预测，再打开交互页。** 在[矩形交互页](https://chengqian212.github.io/xin-gaoshu-yuanliu/N5-1/%E4%BA%A4%E4%BA%92/I5-1a.html)提交选择后揭晓图形。改变取点位置，观察同一小条中矩形怎样越过或低于曲线，完成观察题 `P5-1a`。

把矩形面积相加，得到 $S=\sum_{i=1}^nf(\xi_i)\Delta x_i$。$\sum$ 表示将第1项到第 $n$ 项逐项相加。下格比较三种取样方法。将 `n=4` 改为10、40，观察结果之间的差距；`n` 可取2到200的整数。
