# N4-2 积不出来的积分

本单元沿原稿六部分推进，从有理函数积分、换元走到刘维尔判据与里施算法。保留六个关键代码实验、六个思维实验、三页先猜后看的交互、十一张解释图、一段视频和三张前沿卡。准备格与完成统计格不计入实验。

打开 [Notebook](https://github.com/chengqian212/xin-gaoshu-yuanliu/blob/main/N4-2/notebook/N4-2_%E7%A7%AF%E4%B8%8D%E5%87%BA%E6%9D%A5%E7%9A%84%E7%A7%AF%E5%88%86.ipynb)。下载后从头运行，Python 依赖见 `requirements.txt`。图片使用本仓库的原文件链接，交互页和视频通过 GitHub Pages 打开，阅读素材时需要联网。代码计算仍在 Notebook 中执行。

- [半角换元交互](https://chengqian212.github.io/xin-gaoshu-yuanliu/N4-2/%E4%BA%A4%E4%BA%92/I4-2-branch.html)
- [候选导数交互](https://chengqian212.github.io/xin-gaoshu-yuanliu/N4-2/%E4%BA%A4%E4%BA%92/I4-2-derivative.html)
- [多项式残差交互](https://chengqian212.github.io/xin-gaoshu-yuanliu/N4-2/%E4%BA%A4%E4%BA%92/I4-2-polynomial.html)
- [30 秒视频](https://chengqian212.github.io/xin-gaoshu-yuanliu/N4-2/%E8%A7%86%E9%A2%91/V4-2a.mp4)

先在纸上思考，再选择预测、运行工具。提示和解析默认折叠，可按需要逐层打开；实验后的关键知识直接保留在正文。完成统计只记录一项系数检查，不代替解释与理解。

正文编辑依据在 `源稿`，顺序见 `制作材料/构建配置.json`。只用包内文件即可重建 Notebook，素材引用仍指向 GitHub。

```powershell
python 制作材料/组装.py --config 制作材料/构建配置.json --output 重建.ipynb
```

`制作材料/运行核验.py` 可从头执行并测试主要改参，会更新输出；`制作材料/本轮检查.py` 核对当前链接模式、源稿、资源映射与代码身份。用户指定正文六部分各一个实验，覆盖项目默认的实验配额。本地制作记录另行保留，不随公开教学文件上传。
