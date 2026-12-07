# 牛顿的球壳

[在线阅读](https://chengqian212.github.io/xin-gaoshu-yuanliu/N6-2/%E9%98%85%E8%AF%BB%E9%A2%84%E8%A7%88.html) · [Notebook](https://github.com/chengqian212/xin-gaoshu-yuanliu/blob/main/N6-2/notebook/N6-2_%E7%89%9B%E9%A1%BF%E7%9A%84%E7%90%83%E5%A3%B3.ipynb)


打开 `notebook/N6-2_牛顿的球壳.ipynb`，从第一格往下阅读和运行。正文六部分各有一个代码实验。先读背景，独立完成思维实验，再使用工具；代码之后还有知识讲解，请继续阅读。C1、C2 的 `answer` 初始留空。

Notebook 已保存本轮顺序执行的输出。初次学习时可以先清除全部输出，每题完成预测再运行。改动参数后，重新运行该题，再运行完成汇总。汇总只核对两道核心计算的数值，其他问题对照折叠解释自查。

`阅读预览.html` 供浏览器阅读已有代码和结果。两张 HTML 页面分别在第二、第四部分打开，用来旋转模型和移动测量点；先选择预测，才显示结果，改参后需重答。重新运行 Python 请回 Notebook。图片、交互页、视频和公式工具均通过本单元的 GitHub 链接加载，阅读时需要联网；原始素材也随包保留。交互页与视频使用该仓库的 GitHub Pages 地址。

建议使用 Python 3.12 和 JupyterLab。学生运行实验只需要 NumPy、Matplotlib；安装完整 Notebook 环境可在当前文件夹执行

```powershell
python -m pip install -r requirements.txt
python -m jupyterlab
```

本单元采用源文件编辑。`源稿` 中的 Markdown 与 Python 文件、`制作材料/构建配置.json` 是编辑依据，Notebook 和阅读预览是生成物。需要修改教材时先改源稿，随后运行

```powershell
python 制作材料/组装与运行.py
```

绘图源码与 Manim 视频源码在 `制作材料`。重制图片需要 Pillow；重制视频另需 ManimCE 0.22、可用中文字体和 ffmpeg，不影响学生运行正文实验。

旧版仍保存在项目的 `教材单元/N6-2_牛顿的球壳`。新版没有读取旧稿文件的运行依赖。

发布配置见 `制作材料/GitHub发布配置.json`。重新组装会保留 GitHub 素材链接；若更新素材，请同步更新仓库。`制作材料/登记资源与问题.py` 可重新登记素材与问题。
