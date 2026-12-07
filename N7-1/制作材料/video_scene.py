from manim import *
import numpy as np

class ArcLength(Scene):
    def construct(self):
        self.camera.background_color='#f6f8f9'
        ink='#203b48'; blue='#146b82'; orange='#bd6b24'
        title=Text('短弧怎样变成长度变化率',font='Microsoft YaHei',font_size=34,color=ink).to_edge(UP)
        axes=Axes(x_range=[0,2.5,.5],y_range=[0,1.5,.5],x_length=7,y_length=4.2,
                  axis_config={'color':GRAY,'include_ticks':True,'include_tip':False}).shift(.2*DOWN)
        # x_length/2.5与y_length/1.5相等，保留几何长度比例。
        curve=axes.plot(lambda x:2*(np.cosh(x/2)-1),x_range=[0,2],color=blue)
        label=VGroup(Text('x / m',font_size=20,color=ink).next_to(axes.x_axis,DOWN,buff=.12),
                     Text('y / m',font_size=20,color=ink).next_to(axes.y_axis,LEFT,buff=.12))
        caption=Text('水平投影固定，实际长度沿曲线累计',font='Microsoft YaHei',font_size=26,color=ink).to_edge(DOWN)
        self.add(title,axes,label,caption)
        self.play(Create(curve),run_time=2)
        self.wait(4)
        old=None;counter=None
        for n in [2,4,8,16,32]:
            xx=np.linspace(0,2,n+1)
            pts=[axes.c2p(x,2*(np.cosh(x/2)-1)) for x in xx]
            polyline=VMobject(color=orange,stroke_width=4).set_points_as_corners(pts)
            steps=VGroup(*[VGroup(Line(pts[i],axes.c2p(xx[i+1],2*(np.cosh(xx[i]/2)-1)),color=GRAY,stroke_width=1),
                                  Line(axes.c2p(xx[i+1],2*(np.cosh(xx[i]/2)-1)),pts[i+1],color=GRAY,stroke_width=1)) for i in range(n)])
            poly=VGroup(steps,polyline)
            newcounter=Text(f'{n} 段折线近似',font='Microsoft YaHei',font_size=26,color=ink).to_corner(UL).shift(.9*DOWN)
            if old is None:
                self.play(Create(poly),FadeIn(newcounter),run_time=2)
            else:
                self.play(ReplacementTransform(old,poly),ReplacementTransform(counter,newcounter),run_time=2)
            self.wait(2.8)
            old=poly;counter=newcounter
        end=Text('s′ = sqrt(1 + y′²)\n短线段近似后取极限，依据见正文',font='Microsoft YaHei',font_size=27,color=ink).to_edge(DOWN)
        self.play(ReplacementTransform(caption,end),run_time=1)
        self.wait(5)
