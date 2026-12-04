from manim import *


class TangentIteration(Scene):
    def construct(self):
        self.camera.background_color = '#102335'
        font = 'Microsoft YaHei'
        title = Text('切线到横轴，再回曲线', font=font, font_size=34).to_edge(UP)
        axes = Axes(x_range=[1.1, 2.1, .2], y_range=[-1, 6, 1],
                    x_length=7.8, y_length=4.6, tips=False,
                    axis_config={'color':GREY_B, 'include_ticks':True}).shift(LEFT*2+DOWN*.2)
        curve = axes.plot(lambda x:x**3-x-1, x_range=[1.15,2.04], color=BLUE_B)
        x_label=Text('x',font_size=22).next_to(axes.x_axis,RIGHT)
        curve_label=Text('f(x) = x^3 - x - 1',font_size=25,color=BLUE_B).move_to(RIGHT*3.7+UP*2)
        subtitle=Text('从 x = 2 开始，先找当前曲线上的点',font=font,font_size=26).to_edge(DOWN)
        point=Dot(axes.c2p(2,5),color=YELLOW,radius=.07)
        self.play(FadeIn(title),Create(axes),FadeIn(x_label),FadeIn(curve_label),run_time=2)
        self.play(Create(curve),FadeIn(point),FadeIn(subtitle),run_time=2)
        self.wait(1)
        x=2.
        panel=None
        for n in range(3):
            fx=x**3-x-1
            slope=3*x*x-1
            nxt=x-fx/slope
            tangent=Line(axes.c2p(nxt-.025,-.025*slope),axes.c2p(x+.025,fx+.025*slope),color=ORANGE)
            new_panel=VGroup(Text(f'n = {n}',font_size=26),
                             Text(f'x = {x:.9f}',font_size=24),
                             Text(f'next = {nxt:.9f}',font_size=24)).arrange(DOWN,aligned_edge=LEFT,buff=.3).move_to(RIGHT*3.5+UP*.4)
            cap=Text('经过当前点，作一条切线',font=font,font_size=26).to_edge(DOWN)
            animations=[Create(tangent),Transform(subtitle,cap)]
            animations.append(FadeIn(new_panel) if panel is None else ReplacementTransform(panel,new_panel))
            self.play(*animations,run_time=1.5)
            panel=new_panel
            cap=Text('沿切线到横轴，得到下一次横坐标',font=font,font_size=26).to_edge(DOWN)
            self.play(MoveAlongPath(point,Line(axes.c2p(x,fx),axes.c2p(nxt,0))),Transform(subtitle,cap),run_time=1.5)
            self.wait(1)
            rise=Line(axes.c2p(nxt,0),axes.c2p(nxt,nxt**3-nxt-1),color=TEAL_B)
            cap=Text('竖直返回曲线，再从这里作下一条切线',font=font,font_size=26).to_edge(DOWN)
            self.play(Create(rise),MoveAlongPath(point,rise),Transform(subtitle,cap),run_time=1.5)
            self.wait(2)
            x=nxt
        cap=Text('横轴交点给出横坐标，曲线上的点决定下一条切线',font=font,font_size=25).to_edge(DOWN)
        self.play(Transform(subtitle,cap),run_time=1)
        self.wait(3)
