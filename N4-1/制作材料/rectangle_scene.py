from manim import Scene, Text, Rectangle, VGroup, ValueTracker, always_redraw, FadeIn, FadeOut, Write, BLUE, ORANGE, PURPLE, WHITE, LEFT, RIGHT, UP, DOWN

class RectangleChange(Scene):
    def construct(self):
        self.camera.background_color = '#102033'
        def text(s,size=27):
            return Text(s,font='Microsoft YaHei',font_size=size)
        title=text('矩形增加的面积，怎样变成变化率',32).to_edge(UP)
        self.play(Write(title),run_time=2)
        h=ValueTracker(.4)
        origin=LEFT*4+DOWN*1.8
        def rect(w,ht,dx,dy,color):
            return Rectangle(width=w,height=ht,fill_color=color,fill_opacity=.85,stroke_width=1).move_to(origin+RIGHT*(dx+w/2)+UP*(dy+ht/2))
        base=rect(2,3,0,0,'#647b91')
        side=always_redraw(lambda:rect(h.get_value(),3,2,0,ORANGE))
        top=always_redraw(lambda:rect(2,2*h.get_value(),0,3,BLUE))
        corner=always_redraw(lambda:rect(h.get_value(),2*h.get_value(),2,3,PURPLE))
        labels=VGroup(text('原矩形  u=2，v=3'),text('橙色边带  3h'),text('蓝色边带  4h'),text('先猜角落还缺多少面积')).arrange(DOWN,aligned_edge=LEFT,buff=.35).move_to(RIGHT*2.6+UP*.4)
        self.play(FadeIn(base),FadeIn(labels),run_time=2)
        self.play(FadeIn(side),FadeIn(top),run_time=2)
        self.wait(4)
        self.play(FadeIn(corner),run_time=2)
        formula=text('ΔA = 7h + 2h²',31).to_edge(DOWN,buff=.6)
        self.play(Write(formula),run_time=2)
        self.wait(3)
        self.play(FadeIn(text('紫色角块  2h²').move_to(RIGHT*2.6+DOWN*1.4)),run_time=1)
        values=always_redraw(lambda:text(f'h = {h.get_value():.3f}     角块/h = {2*h.get_value():.3f}',24).move_to(RIGHT*2.5+UP*2.35))
        self.add(values)
        self.play(h.animate.set_value(.04),run_time=12)
        self.play(FadeOut(formula),FadeIn(text('ΔA/h = 7 + 2h',30).move_to(DOWN*2.5)),run_time=2)
        self.play(FadeIn(text('h趋于0时，角块/h趋于0',25).move_to(DOWN*3.25)),run_time=2)
        self.wait(5)
