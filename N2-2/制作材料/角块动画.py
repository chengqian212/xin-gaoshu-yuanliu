from manim import Scene, Text, VGroup, Rectangle, ValueTracker, always_redraw, FadeIn, Transform
from manim import BLUE, GREEN, YELLOW, RED, WHITE
import numpy as np

class ProductIncrement(Scene):
    def construct(self):
        self.camera.background_color = '#172333'
        h = ValueTracker(.4)
        font = 'Microsoft YaHei'
        title = Text('角块怎样进入面积差商', font=font, font_size=36).move_to([0, 3.2, 0])
        self.add(title)
        def rect(w, z, cx, cy, color):
            return Rectangle(width=w, height=z, fill_color=color, fill_opacity=.72,
                             stroke_color=WHITE, stroke_width=1).move_to([cx, cy, 0])
        # 图形尺度每单位1.4，原矩形左下固定(-5,-1)。
        def pieces():
            du, dv, s = h.get_value(), 2*h.get_value(), 1.4
            left, bottom, u, v = -5., -1., 2., 1.
            return VGroup(
                rect(u*s, v*s, left+u*s/2, bottom+v*s/2, BLUE),
                rect(du*s, v*s, left+(u+du/2)*s, bottom+v*s/2, GREEN),
                rect(u*s, dv*s, left+u*s/2, bottom+(v+dv/2)*s, YELLOW),
                rect(du*s, dv*s, left+(u+du/2)*s, bottom+(v+dv/2)*s, RED))
        shape = always_redraw(pieces)
        labels = VGroup(Text('u = 2', font_size=27).move_to([-3.6, -1.5, 0]),
                        Text('v = 1', font_size=27).move_to([-5.8, -.3, 0]))
        self.play(FadeIn(shape), FadeIn(labels), run_time=2)
        note = Text('先猜一猜，角块能直接删去吗？', font=font, font_size=28).move_to([0, -2.6, 0])
        self.add(note); self.wait(5)
        def info():
            value = h.get_value()
            lines = [f'h = {value:.3f}', 'Δu = h       Δv = 2h',
                     f'两条带面积    5h = {5*value:.4f}',
                     f'角块面积    2h² = {2*value**2:.4f}',
                     f'角块 / h      2h = {2*value:.4f}',
                     f'完整差商    5+2h = {5+2*value:.4f}']
            return VGroup(*[Text(line, font=font, font_size=25) for line in lines]).arrange(
                direction=np.array([0., -1., 0.]), aligned_edge=np.array([-1., 0., 0.]), buff=.26).move_to([2.5, .2, 0])
        numbers = always_redraw(info)
        self.play(FadeIn(numbers), run_time=1)
        self.play(Transform(note, Text('有限面积保留两条带和角块', font=font, font_size=28).move_to(note)), run_time=1)
        self.wait(8)
        self.play(h.animate.set_value(.15), run_time=5)
        self.wait(5)
        self.play(Transform(note, Text('面积先除以 h，角块贡献 2h 再趋近 0', font=font, font_size=28).move_to(note)), run_time=1)
        self.play(h.animate.set_value(.02), run_time=5)
        self.wait(5)
