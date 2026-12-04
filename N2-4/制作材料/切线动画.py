from manim import Scene, Text, Axes, VGroup, ValueTracker, Dot, Line, FadeIn, always_redraw, linear, config
import numpy as np

config.background_color = '#f7f8fb'
INK='#243c4d'
TEAL='#168b88'
GOLD='#bd751f'
PURPLE='#805aa2'
FONT='Microsoft YaHei'

class TangentIncrement(Scene):
    def construct(self):
        def text(s,size=24,color=INK):
            return Text(s,font=FONT,font_size=size,color=color)
        title=text('同一个步长，比较曲线与切线',34).move_to([0,3.35,0])
        subtitle=text('y = x²，固定基点 a = 1，纵坐标都从基点的高度量起',21).move_to([0,2.75,0])
        axes=Axes(x_range=[-.5,.5,.25],y_range=[-1,1.3,.5],x_length=6.2,y_length=4.1,
                  axis_config={'color':INK,'include_ticks':True,'include_tip':False}).move_to([-3.05,-.05,0])
        labels=VGroup(text('h',21).next_to(axes.x_axis.get_end(),np.array([1,0,0]),buff=.12),
                      text('纵向变化',19).next_to(axes.y_axis.get_end(),np.array([0,1,0]),buff=.12))
        curve=axes.plot(lambda h:2*h+h*h,x_range=[-.5,.5],color=TEAL)
        tangent=axes.plot(lambda h:2*h,x_range=[-.5,.5],color=GOLD)
        legend=VGroup(text('青色  曲线的真实变化',20,TEAL),text('橙色  切线给出的变化',20,GOLD)).arrange(np.array([0,-1,0]),buff=.14).move_to([-3.1,-2.65,0])
        h=ValueTracker(.3)
        q=always_redraw(lambda:Dot(axes.c2p(h.get_value(),2*h.get_value()+h.get_value()**2),radius=.055,color=TEAL))
        t=always_redraw(lambda:Dot(axes.c2p(h.get_value(),2*h.get_value()),radius=.055,color=GOLD))
        gap=always_redraw(lambda:Line(axes.c2p(h.get_value(),2*h.get_value()),axes.c2p(h.get_value(),2*h.get_value()+max(h.get_value()**2,1e-8)),color=PURPLE,stroke_width=4))
        qlabel=always_redraw(lambda:text('Q',18,TEAL).next_to(q,np.array([1,1,0]),buff=.08))
        tlabel=always_redraw(lambda:text('T',18,GOLD).next_to(t,np.array([1,-1,0]),buff=.08))
        def panel():
            v=h.get_value()
            strings=[f'dx = h = {v:+.5f}',f'dy = 2h = {2*v:+.6f}',
                     f'Δy = 2h + h² = {2*v+v*v:+.6f}',f'余项 h² = {v*v:.7f}',
                     f'余项 / h = h = {v:+.5f}' if abs(v)>1e-10 else 'h = 0，此时不计算余项 / h']
            group=VGroup(*[text(s,23,c) for s,c in zip(strings,[INK,GOLD,TEAL,PURPLE,PURPLE])]).arrange(np.array([0,-1,0]),aligned_edge=np.array([-1,0,0]),buff=.34)
            group.move_to([3.1,.35,0])
            return group
        numbers=always_redraw(panel)
        caption=text('先比较同一横坐标处的Q与T',23).move_to([0,-3.45,0])
        self.add(title,subtitle,axes,labels,curve,tangent,legend,q,t,gap,qlabel,tlabel,numbers,caption)
        self.wait(3)
        self.play(h.animate.set_value(.1),run_time=10,rate_func=linear)
        self.wait(5)
        caption.become(text('步长缩小时，余项与步长的比值也在缩小',23).move_to([0,-3.45,0]))
        self.play(h.animate.set_value(.02),run_time=8,rate_func=linear)
        self.wait(3)
        caption.become(text('改用负步长，留意真实变化与余项的符号',23).move_to([0,-3.45,0]))
        self.play(h.animate.set_value(-.1),run_time=6,rate_func=linear)
        self.wait(3)
        caption.become(text('回到0时两个变化都为0，导数仍由极限确定',23).move_to([0,-3.45,0]))
        self.play(h.animate.set_value(0),run_time=3,rate_func=linear)
        self.wait(3)
