from manim import *
import math


class ShrinkAndRatio(Scene):
    def construct(self):
        self.camera.background_color = '#122233'
        font = 'Microsoft YaHei'
        title = Text('角缩小时，长度与比值怎样变化？', font=font, font_size=30).to_edge(UP)
        caption = Text('左边看长度，右边看比例', font=font, font_size=25).to_edge(DOWN)
        self.add(title, caption)
        center = LEFT*3 + DOWN*.1
        radius = 2.0
        angle = ValueTracker(.9)
        def point(t):
            return center+radius*np.array([math.cos(t), math.sin(t), 0])
        circle = Arc(radius=radius, start_angle=0, angle=PI/2, color=GRAY_B).shift(center)
        base = Line(center, point(0), color=GRAY_B)
        ray = always_redraw(lambda: Line(center,point(angle.get_value()),color=WHITE))
        arc = always_redraw(lambda: Arc(radius=radius,start_angle=0,angle=angle.get_value(),color=ORANGE).shift(center))
        sine = always_redraw(lambda: Line(point(angle.get_value()),
                                           center+radius*math.cos(angle.get_value())*RIGHT,color=BLUE))
        chord = always_redraw(lambda: Line(point(0),point(angle.get_value()),color=YELLOW))
        bdot = always_redraw(lambda: Dot(point(angle.get_value()),radius=.045))
        self.add(circle,base,ray,arc,sine,chord,bdot)
        self.add(Text('O',font_size=22).next_to(center,LEFT),
                 Text('A',font_size=22).next_to(point(0),DOWN),
                 Text('弧为橙色，弦为黄色',font=font,font_size=20).move_to(LEFT*3+DOWN*1.5))
        # 右侧尺子把 0.6 至 1.02 映射到固定长度，固定尺度贯穿全片。
        start = RIGHT*.7 + DOWN*.6
        def mark(value):
            return start + RIGHT*((value-.6)/.42*4.5)
        self.add(Line(mark(.6),mark(1.02),color=GRAY_B))
        for value in [.6,.7,.8,.9,1.0]:
            p=mark(value)
            self.add(Line(p+DOWN*.08,p+UP*.08,color=GRAY_B),
                     Text(f'{value:.1f}',font_size=19).move_to(p+DOWN*.3))
        lower = always_redraw(lambda: Dot(mark(math.cos(angle.get_value())),color=GREEN,radius=.065))
        middle = always_redraw(lambda: Dot(mark(math.sin(angle.get_value())/angle.get_value())+UP*.25,color=BLUE,radius=.065))
        self.add(lower,middle,Dot(mark(1)+UP*.5,color=ORANGE,radius=.065))
        legend = VGroup(Text('cos x',color=GREEN,font_size=23),
                        Text('sin x / x',color=BLUE,font_size=23),
                        Text('1',color=ORANGE,font_size=23)).arrange(DOWN,aligned_edge=LEFT).move_to(RIGHT*2.8+UP*1.2)
        numeric = always_redraw(lambda: Text(f'x = {angle.get_value():.3f} rad',font_size=23).move_to(LEFT*3+UP*2.3))
        self.add(legend,numeric)
        self.wait(6)
        self.play(angle.animate.set_value(.35),run_time=12,rate_func=linear)
        newcaption = Text('下界靠近 1，正弦比值夹在中间',font=font,font_size=25).to_edge(DOWN)
        self.play(Transform(caption,newcaption),angle.animate.set_value(.06),run_time=10,rate_func=linear)
        self.wait(2)
        endcaption = Text('x 仍不等于 0；一般保证见正文误差界',font=font,font_size=25).to_edge(DOWN)
        self.play(Transform(caption,endcaption),run_time=1)
        self.wait(5)
