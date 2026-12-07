from manim import *
import numpy as np
import math

class RaceAndEndpoint(Scene):
    def construct(self):
        self.camera.background_color='#102533'
        font='Microsoft YaHei'
        title=Text('两条轨道，共用一个物理时钟',font=font,font_size=34).to_edge(UP)
        subtitle=Text('固定端点，无摩擦，从静止出发',font=font,font_size=25).next_to(title,DOWN)
        origin=LEFT*4+UP*1.2
        scale=4.2
        def point(x,y):return origin+RIGHT*x*scale+DOWN*y*scale
        a,g=.5,9.8;X=math.pi/2
        Ts=math.sqrt(2*(X*X+1)/g);Tc=math.pi*math.sqrt(a/g)
        straight=Line(point(0,0),point(X,1),color='#62a9e9',stroke_width=5)
        cycloid=ParametricFunction(lambda q:point(a*(q-math.sin(q)),a*(1-math.cos(q))),t_range=[0,math.pi],color='#f59b61',stroke_width=5)
        A=Text('A',font_size=26).next_to(point(0,0),LEFT);B=Text('B',font_size=26).next_to(point(X,1),RIGHT)
        self.add(title,subtitle,A,B)
        self.play(Create(straight),Create(cycloid),run_time=4)
        self.wait(2)
        self.play(Transform(subtitle,Text('同一深度速度相同，路径安排改变到达深处的时刻',font=font,font_size=25).next_to(title,DOWN)),run_time=2)
        self.wait(2)
        tracker=ValueTracker(0)
        dot1=Dot(point(0,0),color='#62a9e9',radius=.09)
        dot2=Dot(point(0,0),color='#f59b61',radius=.09)
        dot1.add_updater(lambda d:d.move_to(point(X*min((tracker.get_value()/Ts)**2,1),min((tracker.get_value()/Ts)**2,1))))
        def update_cycloid(d):
            q=min(tracker.get_value()/math.sqrt(a/g),math.pi)
            d.move_to(point(a*(q-math.sin(q)),a*(1-math.cos(q))))
        dot2.add_updater(update_cycloid)
        label=Text('物理时间 t =',font=font,font_size=23).move_to(LEFT*1.5+DOWN*3.3)
        number=DecimalNumber(0,num_decimal_places=3,font_size=26,mob_class=Text).next_to(label,RIGHT)
        number.add_updater(lambda d:d.set_value(tracker.get_value()))
        unit=Text('s',font_size=24).next_to(number,RIGHT)
        self.add(dot1,dot2,label,number,unit)
        self.play(tracker.animate.set_value(.9),run_time=16,rate_func=linear)
        self.play(Transform(subtitle,Text('旋轮线 0.70961 s，直线 0.84121 s',font=font,font_size=27).next_to(title,DOWN)),run_time=2)
        self.wait(6)
        self.play(FadeOut(VGroup(straight,cycloid,A,B,dot1,dot2,label,number,unit)),run_time=1)
        formula=VGroup(Text('θ > 0 时，ds 和 v 中的正弦可以约去',font=font,font_size=29),Text('dt / dθ = √(a/g)',font=font,font_size=38),Text('删去 [0, ε] 会少算 ε√(a/g) 秒',font=font,font_size=30)).arrange(DOWN,buff=.6)
        self.play(FadeIn(formula),Transform(subtitle,Text('起点处先取极限，避免把 0/0 当作结果',font=font,font_size=25).next_to(title,DOWN)),run_time=1)
        self.wait(6)
        self.play(Transform(subtitle,Text('回到E5，比较漏段误差与容许误差',font=font,font_size=25).next_to(title,DOWN)),run_time=1)
        self.wait(3)
