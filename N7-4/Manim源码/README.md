# 同一时刻的两种读法

- 场景：`V74_同步读图.py` 中的 `SynchronizedReading`。
- 实测：Python 3.12、Manim Community 0.22.0、FFmpeg、Microsoft YaHei字体。
- 在单元根目录执行：

```powershell
python -m manim -qm --fps 20 --media_dir 制作材料/视频重渲染 Manim源码/V74_同步读图.py SynchronizedReading
```

输出为720p、20帧每秒、60秒。无需读取历史文件。对应的正式视频位于视频/V74_同一时刻的两种读法.mp4。

公式来自LaTeX表达式，经包内MathJax预排为独立SVG路径，再由Manim的SVGMobject显示和变换。当前机器MiKTeX未配置完成、Tectonic缓存缺包，因此不依赖它们；三个SVG与场景同目录，离线重渲染只需这些输入。中文说明仍使用Text对象。公式原文如下：

1. `t=0:\quad x=1.5,\ y=0.5\quad\longleftrightarrow\quad(1.5,0.5)`
2. `(x(t),y(t))`
3. `x\uparrow,\ y\uparrow\quad\rightarrow\quad x\downarrow,\ y\uparrow`

如修改公式内容，制作材料/R4公式预排.html给出同版MathJax排版过程，所引用的阅读支持/tex-svg.js也在包内。将对应SVG放回本目录，再重渲染即可。
