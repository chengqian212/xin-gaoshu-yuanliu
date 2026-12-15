from manim import *
import numpy as np
from pathlib import Path

# LaTeX formulas are pre-typeset by bundled MathJax as editable vector paths.
# Keep these SVG inputs beside the scene for offline, reproducible Manim renders.
def formula_svg(index, color, height=.36):
    return SVGMobject(str(Path(__file__).with_name(f'公式{index}.svg')),color=color,height=height)

class SynchronizedReading(Scene):
    def construct(self):
        self.camera.background_color='#fafbf8'
        ink='#233740';rabbit='#167d9a';fox='#c56837';green='#61786d'
        title=Text('同一时刻的两种读法',font='Microsoft YaHei',font_size=32,color=ink).to_edge(UP)
        left=Axes(x_range=[0,3,1],y_range=[0,2.6,1],x_length=5,y_length=3.2,
                  axis_config={'color':ink,'include_tip':False}).move_to(LEFT*3.3+UP*.25)
        right=Axes(x_range=[0,2.6,1],y_range=[0,2.6,1],x_length=4.4,y_length=3.2,
                   axis_config={'color':ink,'include_tip':False}).move_to(RIGHT*3.4+UP*.25)
        labels=VGroup(Text('时间（年）',font='Microsoft YaHei',font_size=22,color=ink).next_to(left,DOWN),
                      Text('数量（百只）',font='Microsoft YaHei',font_size=22,color=ink).next_to(left,UP),
                      Text('兔量（百只）',font='Microsoft YaHei',font_size=22,color=rabbit).next_to(right,DOWN),
                      Text('狐量（百只）',font='Microsoft YaHei',font_size=22,color=fox).next_to(right,UP))
        labels.add(Text('兔子',font='Microsoft YaHei',font_size=19,color=rabbit).move_to(LEFT*4.1+UP*2.7),
                   Text('狐狸',font='Microsoft YaHei',font_size=19,color=fox).move_to(LEFT*2.5+UP*2.7))
        for axes in [left,right]:
            for n in [0,1,2]:
                labels.add(Text(str(n),font_size=16,color=ink).next_to(axes.c2p(n,0),DOWN,buff=.1))
            for n in [1,2]:
                labels.add(Text(str(n),font_size=16,color=ink).next_to(axes.c2p(0,n),LEFT,buff=.1))
        labels.add(Text('3',font_size=16,color=ink).next_to(left.c2p(3,0),DOWN,buff=.1))
        t=np.linspace(0,3,301);z=np.empty((301,2));z[0]=[1.5,.5]
        for k in range(300):x,y=z[k];z[k+1]=z[k]+.01*np.array([x*(1-y),y*(x-1)])
        curve1=VMobject(color=rabbit).set_points_as_corners([left.c2p(a,b) for a,b in zip(t,z[:,0])])
        curve2=VMobject(color=fox).set_points_as_corners([left.c2p(a,b) for a,b in zip(t,z[:,1])])
        trajectory=VMobject(color=green).set_points_as_corners([right.c2p(x,y) for x,y in z])
        tracker=ValueTracker(0)
        def values():return [np.interp(tracker.get_value(),t,z[:,j]) for j in [0,1]]
        rdot=always_redraw(lambda:Dot(left.c2p(tracker.get_value(),values()[0]),color=rabbit))
        fdot=always_redraw(lambda:Dot(left.c2p(tracker.get_value(),values()[1]),color=fox))
        pair=always_redraw(lambda:Dot(right.c2p(*values()),color=green,radius=.09))
        vline=always_redraw(lambda:DashedLine(left.c2p(tracker.get_value(),0),left.c2p(tracker.get_value(),2.6),color=green))
        caption=Text('左图同一时刻的两个数，在右图合成一个点。',font='Microsoft YaHei',font_size=25,color=ink).move_to(DOWN*2.6)
        formula=formula_svg(0,ink).move_to(DOWN*3.25)
        self.play(FadeIn(title),run_time=1);self.play(Create(left),Create(right),FadeIn(labels),run_time=2)
        self.play(Create(curve1),Create(curve2),run_time=2)
        self.add(rdot,fdot,pair,vline);self.play(FadeIn(caption),Write(formula),run_time=2);self.wait(5)
        self.play(Indicate(rdot),Indicate(fdot),Indicate(pair),run_time=2);self.wait(6)
        caption2=Text('拖动同一个时间：两种数量变化，右边的点也移动。',font='Microsoft YaHei',font_size=25,color=ink).move_to(caption)
        formula2=formula_svg(1,ink).move_to(formula)
        self.play(Transform(caption,caption2),Transform(formula,formula2),Create(trajectory),run_time=2)
        self.play(tracker.animate.set_value(1),run_time=12,rate_func=linear);self.wait(6)
        caption3=Text('向右看兔子增加，向上看狐狸增加；左上表示兔减狐增。',font='Microsoft YaHei',font_size=24,color=ink).move_to(caption)
        formula3=formula_svg(2,ink).move_to(formula)
        self.play(Transform(caption,caption3),Transform(formula,formula3),run_time=2)
        self.play(tracker.animate.set_value(3),run_time=12,rate_func=linear)
        end=Text('右图横轴是兔量，不是时间；轨迹表示数量组合的变化。',font='Microsoft YaHei',font_size=24,color=ink).move_to(caption)
        self.play(Transform(caption,end),run_time=1)
        self.wait(max(0,60-self.time))
