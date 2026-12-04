from manim import *

class RepairContinuity(Scene):
    def construct(self):
        self.camera.background_color = '#102139'
        title = Text('只改一点，能修好哪一种缺口？', font='Microsoft YaHei', font_size=36).to_edge(UP)
        axes = [Axes(x_range=[-1,1,1], y_range=[-2,3,1], x_length=4.4, y_length=3.5,
                     tips=False).shift(LEFT*3+DOWN*.1),
                Axes(x_range=[-1,1,1], y_range=[-2,3,1], x_length=4.4, y_length=3.5,
                     tips=False).shift(RIGHT*3+DOWN*.1)]
        labels=VGroup(Text('直线缺口',font='Microsoft YaHei',font_size=28).move_to([-3,2.3,0]),
                      Text('跳跃',font='Microsoft YaHei',font_size=28).move_to([3,2.3,0]))
        lines=VGroup(axes[0].plot(lambda x:1+x,x_range=[-1,1],color=BLUE),
                     Line(axes[1].c2p(-1,-1),axes[1].c2p(0,-1),color=BLUE),
                     Line(axes[1].c2p(0,1),axes[1].c2p(1,1),color=BLUE))
        holes=VGroup(*[Circle(radius=.08,color=BLUE,fill_color='#102139',fill_opacity=1).move_to(a.c2p(0,y))
                       for a,y in [(axes[0],1),(axes[1],-1),(axes[1],1)]])
        value=ValueTracker(2)
        dots=always_redraw(lambda: VGroup(*[Dot(a.c2p(0,value.get_value()),color=RED,radius=.075) for a in axes]))
        cap=Text('红点是0处的实际取值，蓝线记录附近值',font='Microsoft YaHei',font_size=28).to_edge(DOWN,buff=.65)
        self.add(title,*axes,labels,lines,holes,dots,cap)
        self.wait(6)
        self.play(value.animate.set_value(1),run_time=4)
        cap2=Text('左图两侧都趋于1，点值改成1便能接上',font='Microsoft YaHei',font_size=28).move_to(cap)
        self.play(Transform(cap,cap2),run_time=1)
        self.wait(7)
        self.play(value.animate.set_value(-1),run_time=4)
        cap3=Text('右图两侧趋于不同数，一个点值无法同时接上',font='Microsoft YaHei',font_size=28).move_to(cap)
        self.play(Transform(cap,cap3),run_time=1)
        self.wait(3)
        self.play(value.animate.set_value(0),run_time=4)
        self.wait(6)
