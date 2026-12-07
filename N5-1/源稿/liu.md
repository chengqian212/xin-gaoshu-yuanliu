## 2. 刘徽怎样追踪圆内的损失

263年，刘徽在《九章算术注》“方田”篇中讨论圆田面积，反复割细圆弧，追踪内接多边形尚未覆盖的部分。这个问题与抛物线求积相似，都需要说明曲边旁的损失怎样变小。[圆田术注](https://arivero.github.io/navstokgap/sources/NineChapters_juan1_LiuHui_circle_cutting_zh_wikisource.html) 保留了他的论述。

### 🧠 思维实验 `5-1-E2`　新增得少，是否已经很准

![同一个单位圆中的内接与外切多边形，分别留下缺口和覆盖余量。](https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/5a61ae9fbbf27275688e9e8fdeca2baa042dc9d7/N5-1/%E5%9B%BE%E7%A4%BA/F2.png)

两位计算者都不断倍增边数。一位说，新增面积很小，可以停下；另一位坚持还要从外面包住圆。你支持哪一位？

✍️ 写下你的选择，并指出你想控制的是哪块区域。

用现代三角函数作比较。单位圆内接正 $n$ 边形分成 $n$ 个两腰为1的三角形，每块顶角为 $2\pi/n$，所以面积 $A_n=\frac n2\sin(2\pi/n)$。外切正 $n$ 边形每边长 $2\tan(\pi/n)$，对应三角形高为1，面积 $U_n=n\tan(\pi/n)$。这组内外夹逼是现代模型，与刘徽原来的算法应作区别。

运行下格，将 `base=6` 改为8或12。比较4次边数倍增时的内接面积、外切面积和两者之差；`base` 可取3到24的整数。
