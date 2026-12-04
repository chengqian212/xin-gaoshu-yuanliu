from manim import *
import numpy as np

class FoliumDirections(Scene):
    def construct(self):
        self.camera.background_color='#f5f7fb'
        dark='#183447';teal='#177e88';orange='#bd6420'
        def label(text,size=28):return Text(text,font='Microsoft YaHei',font_size=size,color=dark)
        title=label('同一条叶形线，三个需要分清的位置',32).to_edge(UP)
        axes=Axes(x_range=[0,1.8,.5],y_range=[0,1.8,.5],x_length=4.8,y_length=4.8,
                  axis_config={'color':'#8194a2','include_tip':False}).shift(LEFT*3+DOWN*.25)
        def point(t,swap=False):
            x=3*t/(1+t**3);y=3*t*t/(1+t**3)
            return (y,x) if swap else (x,y)
        ph=np.linspace(0,np.pi/2,400);c=np.cos(ph);s=np.sin(ph);den=c**3+s**3
        path=VMobject(color=teal).set_points_as_corners([axes.c2p(x,y) for x,y in zip(3*c*c*s/den,3*c*s*s/den)])
        parameter=ValueTracker(1)
        swapped=False
        def location():return axes.c2p(*point(parameter.get_value(),swapped))
        def direction():
            t=parameter.get_value();vx=3*(1-2*t**3)/(1+t**3)**2;vy=3*t*(2-t**3)/(1+t**3)**2
            if swapped:vx,vy=vy,vx
            v=np.array([vx,vy,0.]);return v/np.linalg.norm(v)
        dot=always_redraw(lambda:Dot(location(),color=dark))
        tangent=always_redraw(lambda:Line(location()-.75*direction(),location()+.75*direction(),color=orange))
        note=label('t=1\n横向减少，纵向增加\n切线斜率为 -1',27).move_to(RIGHT*3+UP*.4)
        footer=label('参数是射线斜率，两个坐标导数在同一点比较',23).to_edge(DOWN)
        self.add(title,axes,path,dot,tangent,note,footer);self.wait(4)
        self.play(parameter.animate.set_value(2**(-1/3)),run_time=6,rate_func=linear)
        new=label('t=2^(-1/3)\nx′=0，y′非零\n改看 dx/dy，切线竖直',27).move_to(RIGHT*3+UP*.4)
        self.play(ReplacementTransform(note,new),run_time=1);note=new;self.wait(5)
        self.play(parameter.animate.set_value(0),run_time=6,rate_func=linear)
        new=label('t 趋于 0\n第一支靠近原点\n方向趋于横轴',27).move_to(RIGHT*3+UP*.4)
        self.play(ReplacementTransform(note,new),run_time=1);note=new;self.wait(4)
        swapped=True;parameter.set_value(.16)
        new=label('换用 u=x/y\n另一支靠近同一原点\n方向趋于纵轴',27).move_to(RIGHT*3+UP*.4)
        self.play(ReplacementTransform(note,new),run_time=1);self.play(parameter.animate.set_value(0),run_time=6,rate_func=linear);self.wait(4)
