"""36秒Manim动画，物理时间与播放时间分别显示；不使用LaTeX。"""
from manim import *
import numpy as np

class ResonanceWindows(Scene):
    def construct(self):
        self.camera.background_color = '#f8fafb'
        title = Text('有限观察窗能认出共振吗', font='Microsoft YaHei', color='#193548', font_size=32).to_edge(UP)
        conditions = Text('m=1 kg  k=4 N/m  F0=1 N  无阻尼  零初值',font='Microsoft YaHei',color=GRAY_D,font_size=20).next_to(title,DOWN)
        self.add(title,conditions)
        self.wait(1)
        self.window(16, 4.5, 15, '物理时间0至16秒；本段播放15秒')
        self.window(80, 21, 18, '物理时间0至80秒；本段播放18秒')
        self.wait(2)

    def window(self, stop, amplitude, duration, caption):
        axes = Axes(x_range=[0,stop,stop/4],y_range=[-amplitude,amplitude,amplitude/2],
                    x_length=10.7,y_length=3.9,axis_config={'color':GRAY_D,'include_tip':False}).shift(DOWN*.25)
        labels=VGroup(Text('时间 t / s',font='Microsoft YaHei',font_size=18,color=GRAY_D).next_to(axes,DOWN),
                      Text('位移 x / m',font='Microsoft YaHei',font_size=18,color=GRAY_D).to_edge(LEFT).shift(UP*.2))
        for value in [0,stop/2,stop]:labels.add(Text(str(int(value)),font_size=16,color=GRAY_D).move_to(axes.c2p(value,0)+DOWN*.25))
        for value in [-amplitude,amplitude]:labels.add(Text(f'{value:g}',font_size=15,color=GRAY_D).move_to(axes.c2p(0,value)+LEFT*.35))
        footer=Text(caption,font='Microsoft YaHei',font_size=20,color=GRAY_D).to_edge(DOWN)
        legend=Text('蓝 Ω=2.02 rad/s   橙 Ω=2 rad/s   同一坐标尺度',font='Microsoft YaHei',font_size=20,color='#193548').next_to(axes,UP,buff=.18)
        clock=ValueTracker(0)
        def curve(omega,color):
            tt=np.linspace(0,max(clock.get_value(),.0001),650)
            if omega==2: yy=tt*np.sin(2*tt)/4
            else: yy=(np.cos(omega*tt)-np.cos(2*tt))/(4-omega**2)
            points=[axes.c2p(float(t),float(y)) for t,y in zip(tt,yy)]
            return VMobject(color=color,stroke_width=2).set_points_as_corners(points)
        blue=always_redraw(lambda:curve(2.02,'#186a8d'))
        orange=always_redraw(lambda:curve(2,'#ba5b2d'))
        panel=VGroup(axes,labels,footer,legend,blue,orange)
        self.add(panel)
        self.play(clock.animate.set_value(stop),run_time=duration,rate_func=linear)
        self.remove(panel)
        if stop==80:self.add(panel.copy().clear_updaters())

class Preview(ResonanceWindows):
    def construct(self):
        self.camera.background_color='#f8fafb'
        self.window(16,4.5,2,'短预览 物理时间0至16秒')
