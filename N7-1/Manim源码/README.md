# 链段平衡到形状方程

视频：../视频/V7-1a.mp4；场景：video_scene.py中的CatenaryBalance；时长120秒，1280×720，30fps。

独立源码只依赖Python、Manim 0.22.0、NumPy、Matplotlib与Microsoft YaHei字体，不需要包外图片、数据或归档模块。数学式由Formula类用LaTeX表达式经Matplotlib mathtext排版为SVG，再用Manim的SVGMobject逐笔动画；中文由Text对象显示。因此本场景不要求额外安装MiKTeX。SVG缓存由渲染时生成，不是缺失的外部输入。

在本目录运行：

```powershell
python -m manim -qm --media_dir render video_scene.py CatenaryBalance
```

视频写入render/videos/video_scene/720p30/CatenaryBalance.mp4。复制到../视频/V7-1a.mp4后，可重新组装阅读页。字体在非Windows系统上需替换为已安装中文字体。

分镜：0—12秒截链段并说明符号；12—30秒画力、分量和两条平衡式；30—48秒相除消去拉力、连接斜率、说明常数a；48—64秒画邻近两点及短弦；64—80秒把勾股式除以水平增量；80—96秒让两点靠近，得到导数关系；96—110秒回到斜率式对x求导；110—120秒代入弧长变化率。每段保留阅读停顿，图中的力箭头采用同一比例。
