# 短片源码

在本目录运行：

    python -m manim -qm V7_2_科普.py BrachistochroneStory

依赖：Python 3.12、Manim Community 0.22.0、NumPy、Matplotlib、ffmpeg。
中文字体为Microsoft YaHei；其他系统可把源码中的字体名改为本机中文字体。
数学公式保留LaTeX数学语法，由Matplotlib MathText生成SVG矢量路径，再由Manim的SVGMobject显示分式与积分。无需配置系统LaTeX。所有动画对象由本文件创建，无外部图片依赖。

输出为media/videos/V7_2_科普/720p30/BrachistochroneStory.mp4。
正式视频复制到../视频/V7-2_分层思路与旋轮线.mp4。
五段时间分别12、16、15、13、9秒，总长65秒。视频为无旁白字幕讲解。
