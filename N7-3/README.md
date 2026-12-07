# N7-3　振动与共振

[在线阅读](https://chengqian212.github.io/xin-gaoshu-yuanliu/N7-3/notebook/%E9%98%85%E8%AF%BB%E9%A2%84%E8%A7%88.html) · [Notebook](https://github.com/chengqian212/xin-gaoshu-yuanliu/blob/main/N7-3/notebook/N7-3_%E6%8C%AF%E5%8A%A8%E4%B8%8E%E5%85%B1%E6%8C%AF.ipynb)

2026年12月7日r4润色与格式版。沿用六部分主线，正文每部分一个关键代码实验，背景正文之后再安排思维实验，计算后继续解释知识点。思维实验、预测题及三层提示按N1-1样式整理。

打开 `notebook/N7-3_振动与共振.ipynb`。第一次使用时，从菜单选择重启内核并运行全部单元格。准备格集中放置公共导入和辅助函数，默认折叠代码，选中后也能运行。正文实验的代码保持展开。

先不用工具完成情境中的判断、预测或构造，再按题旁要求改参数并运行。3项Python自动核对的答案初始为 `None`，留空不阻止顺序运行；输入后重跑即可核对。思维题和解释按折叠提示自查。完成情况格只汇总这3项，不代表解释和前沿卡全部完成。

Python 3.12 环境已完成核验，依赖见 `requirements.txt`。可在本目录执行 `jupyter lab` 并打开Notebook。图片、三处交互页、视频及在线预览的公式组件通过本仓库的GitHub或GitHub Pages链接加载，需要联网。代码计算在本地运行。第3、4、5部分的交互页都先猜后看，改参会清空旧预测；中文解释在Notebook中自查。

本包包含6个正文实验、3个教学HTML、6个思维实验、26张图示、1个36秒视频和3张前沿卡。准备、汇总与前沿代码另计，Notebook共10个代码格。前沿卡的论文阅读需要联网。本包不依赖原版或上轮修订包。

如需从源稿重新组装，在本目录执行以下命令。组装会清除现存计算输出，请保留自己的作答副本。

```powershell
python 制作材料/build_notebook.py --config 制作材料/构建配置.json --output notebook/N7-3_振动与共振.ipynb --overwrite
```

公开包提供教材、全部教学素材和可复建源码；内部制作记录留在本地。公式组件的许可见 `资源/mathjax/LICENSE`。重新制作动画才需要Manim，运行本节代码无需安装。

HTML源模板位于 `制作材料/交互源`，计算与显示源码位于 `交互/math.js`、`view.js`、`common.css`。修改后运行 `python 制作材料/bundle_interactions.py` 生成三个独立页面；源模板与生成页都随包保存。


素材本地副本与链接映射见 `素材清单.json`、`制作材料/GitHub发布配置.json`。按源稿重新组装会继续使用GitHub链接；只改文字且代码未变时，可运行 `python 制作材料/refresh_formatted_notebook.py` 保留原计算输出并更新预览。
