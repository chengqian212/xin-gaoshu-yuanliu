from manim import *
import numpy as np
from scipy.integrate import solve_ivp

class CoupledState(Scene):
    def construct(self):
        self.camera.background_color='#fbfcfa'
        color='#263b46';blue='#167d9a';orange='#c56837'
        title=Text('同一时刻的两个数量，组成相平面上的一个点',font='Microsoft YaHei',font_size=29,color=color).to_edge(UP,buff=.22)
        condition=Text('a=b=c=d=1；初值 (1.5,0.5)；数量单位为百只',font='Microsoft YaHei',font_size=20,color=color).next_to(title,DOWN,buff=.18)
        left=Axes(x_range=[0,8,2],y_range=[0,2.5,1],x_length=5.4,y_length=3.6,
                  tips=False,axis_config={'color':color}).shift(LEFT*3.2+DOWN*.1)
        right=Axes(x_range=[0,2.5,1],y_range=[0,2.5,1],x_length=4.4,y_length=3.6,
                   tips=False,axis_config={'color':color}).shift(RIGHT*3.1+DOWN*.1)
        lab=VGroup(Text('时间 t（年）',font='Microsoft YaHei',font_size=20,color=color).next_to(left,DOWN),
                   Text('兔子 x（百只）',font='Microsoft YaHei',font_size=20,color=color).next_to(right,DOWN),
                   Text('数量（百只）',font='Microsoft YaHei',font_size=19,color=color).next_to(left,UP),
                   Text('狐狸 y（百只）',font='Microsoft YaHei',font_size=19,color=color).next_to(right,UP))
        ticks=VGroup()
        for value in [0,2,4,6,8]:
            ticks.add(Text(str(value),font='Microsoft YaHei',font_size=14,color=color).move_to(left.c2p(value,0)+DOWN*.18))
        for axis in [left,right]:
            for value in [1,2]:
                ticks.add(Text(str(value),font='Microsoft YaHei',font_size=14,color=color).move_to(axis.c2p(0,value)+LEFT*.18))
        for value in [1,2]:
            ticks.add(Text(str(value),font='Microsoft YaHei',font_size=14,color=color).move_to(right.c2p(value,0)+DOWN*.18))
        s=solve_ivp(lambda t,z:[z[0]*(1-z[1]),z[1]*(z[0]-1)],[0,8],[1.5,.5],dense_output=True,rtol=1e-11,atol=1e-13)
        ts=np.linspace(0,8,1001);zz=s.sol(ts)
        xline=VMobject(color=blue).set_points_as_corners([left.c2p(t,x) for t,x in zip(ts,zz[0])])
        yline=VMobject(color=orange).set_points_as_corners([left.c2p(t,y) for t,y in zip(ts,zz[1])])
        orbit=VMobject(color='#b2c4c5').set_points_as_corners([right.c2p(x,y) for x,y in zz.T])
        bound=VGroup(DashedLine(right.c2p(1,0),right.c2p(1,2.5),color='#a5b4b7'),
                     DashedLine(right.c2p(0,1),right.c2p(2.5,1),color='#a5b4b7'))
        clock=ValueTracker(0)
        dot=always_redraw(lambda:Dot(right.c2p(*s.sol(clock.get_value())),color=orange,radius=.075))
        cursor=always_redraw(lambda:Line(left.c2p(clock.get_value(),0),left.c2p(clock.get_value(),2.5),color='#6b7f87',stroke_width=2))
        legend=VGroup(Text('兔子',font='Microsoft YaHei',font_size=20,color=blue),Text('狐狸',font='Microsoft YaHei',font_size=20,color=orange)).arrange(RIGHT,buff=.5).to_edge(DOWN,buff=.8)
        caption=Text('先判断两种峰值是否同时出现',font='Microsoft YaHei',font_size=24,color=color).to_edge(DOWN,buff=.25)
        self.add(title,condition,left,right,lab,ticks,xline,yline,orbit,bound,dot,cursor,legend,caption)
        self.wait(4)
        if __import__('os').environ.get('GAOSHU_PREVIEW')=='1':
            self.play(clock.animate.set_value(2),run_time=2,rate_func=linear)
            return
        px=ts[np.argmax(zz[0,:400])];py=ts[np.argmax(zz[1,:600])]
        self.play(clock.animate.set_value(float(px)),run_time=16,rate_func=linear)
        replacement=Text('兔子到峰值时，狐狸仍在增加',font='Microsoft YaHei',font_size=24,color=color).move_to(caption)
        self.remove(caption);self.add(replacement);self.wait(6)
        self.play(clock.animate.set_value(float(py)),run_time=6,rate_func=linear)
        self.remove(replacement)
        caption=Text('兔子降到 x=1 时，狐狸才到峰值',font='Microsoft YaHei',font_size=24,color=color).to_edge(DOWN,buff=.25)
        self.add(caption)
        self.play(clock.animate.set_value(8),run_time=9,rate_func=linear)
        self.remove(caption)
        self.add(Text('数值画面供观察，周期依据见正文论证',font='Microsoft YaHei',font_size=24,color=color).to_edge(DOWN,buff=.25))
        self.wait(4)
