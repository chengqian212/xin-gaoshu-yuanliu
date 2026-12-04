"""Manim Community 0.22 source for the unit's one authored video."""
import math
from manim import Scene, Text, Axes, VGroup, Dot, Line, Create, FadeIn, Transform, WHITE, config

config.background_color = '#faf9f5'
FONT = 'Microsoft YaHei'
INK = '#243f48'
BLUE = '#256a9a'
ORANGE = '#b96c20'
GREEN = '#246d58'
RED = '#b94940'

def label(text, size=27, color=INK):
    return Text(text, font=FONT, font_size=size, color=color)

class TaylorBudget(Scene):
    def construct(self):
        title = label('算 sin 0.3，误差不超过 0.000001', 34).move_to([0, 3.35, 0])
        note = label('先预测需要几项，再看右侧保证', 25).move_to([0, 2.78, 0])
        self.play(FadeIn(title), FadeIn(note), run_time=1)
        self.wait(3)
        axes = Axes(x_range=[-1.5,1.5,0.5], y_range=[-1.2,1.2,0.5],
                    x_length=6.4, y_length=4.0,
                    axis_config={'color':INK,'include_tip':False}).move_to([-3.15,-0.15,0])
        reference = axes.plot(math.sin, x_range=[-1.5,1.5], color=BLUE, stroke_width=4)
        legends = VGroup(label('蓝色为 sin x',22,BLUE),label('橙色为多项式',22,ORANGE)).arrange().move_to([-3.15,2.15,0])
        self.play(Create(axes), Create(reference), FadeIn(legends), run_time=1)
        self.add(label('x 用弧度表示',20).move_to([-3.15,-2.6,0]))
        marker = Dot(axes.c2p(0.3,math.sin(0.3)),color=RED,radius=0.055)
        self.add(marker, label('x = 0.3',20,RED).move_to([-1.7,-1.55,0]))
        formulas = ['x', 'x − x³/6', 'x − x³/6 + x⁵/120']
        curve = None
        panel = None
        for m in [1,2,3]:
            def polynomial(t, count=m):
                return sum((-1)**k*t**(2*k+1)/math.factorial(2*k+1) for k in range(count))
            approximate = polynomial(0.3)
            actual = abs(approximate-math.sin(0.3))
            bound = 0.3**(2*m+1)/math.factorial(2*m+1)
            new_curve = axes.plot(polynomial,x_range=[-1.5,1.5],color=ORANGE,stroke_width=3)
            lines = [label(f'{m} 个非零项',30),label(formulas[m-1],28,ORANGE),
                     label(f'近似值  {approximate:.8f}',26),
                     label(f'实际误差核对  {actual:.4g}',24),
                     label(f'可证明上界  {bound:.4g}',25,GREEN),
                     label('上界已满足预算' if bound<=1e-6 else '这条界尚未保证达标',25,GREEN if bound<=1e-6 else RED)]
            new_panel=VGroup(*lines).arrange(direction=[0,-1,0],buff=0.36).move_to([3.35,0.0,0])
            if curve is None:
                self.play(Create(new_curve),FadeIn(new_panel),run_time=1)
                curve, panel = new_curve, new_panel
            else:
                self.play(Transform(curve,new_curve),Transform(panel,new_panel),run_time=2)
            self.wait(8)
        footer=label('保留 3 项可停下，保证来自整段导数界',27,GREEN).move_to([0,-3.35,0])
        self.play(FadeIn(footer),run_time=1)
        self.wait(6)
