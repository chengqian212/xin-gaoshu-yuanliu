## 6　回到那张渔获记录

![两类鱼都被捕捞，影响又沿捕食关系传递](https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/main/N7-4/%E5%9B%BE%E7%A4%BA/F09.png)

现在把 $x,y$ 换回猎物鱼与捕食鱼。若两类鱼都以相同的单位数量捕捞率 $q\ge0$ 被移走，各自减去 $qx,qy$，得到

$$x'=x(a-q-by),\qquad y'=y(-c-q+dx).\tag{4}$$

### 🧠 思维实验 `7-4-E6`　两类都捕，猎物必定变少吗？

![直接移走与间接影响要分别考虑](https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/main/N7-4/%E5%9B%BE%E7%A4%BA/F09.png)

有人认为猎物鱼既被捕食鱼吃，又被渔民捕走，长期平均数量必定降低。你赞成还是反对？画出捕捞先影响捕食者、再影响猎物的一条关系链。

✍️ 先在纸上写下判断和理由，再用模型检查。

两种变化率同时为零给出正共存平衡

$$x_q=(c+q)/d,\qquad y_q=(a-q)/b,\qquad 0\le q<a.$$

**实验6。** 核心计算 `7-4-C3` 先在 `answer` 填 $q$ 的严格上界。运行比较不同捕捞率的完整周期均值，再在 `q_values` 中加入 `a` 和 `a+0.1`，检查边界。数据核对的绝对容差为 $10^{-6}$ 年的倒数。

<details><summary>提示 1 · 方向</summary>

两个平衡坐标都须严格为正。

</details>

<details><summary>提示 2 · 关键步骤</summary>

$c+q>0$ 已满足，还要 $a-q>0$。

</details>

<details><summary>提示 3 · 完整解答</summary>

严格上界为 $a$。默认 $a=1,q=0.2$ 给平衡 $(1.2,0.8)$。等号时捕食者候选数量为零，已失去正共存平衡；超过边界的负候选不能解释为鱼量。

</details>
