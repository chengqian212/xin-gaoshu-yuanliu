from manim import *
import numpy as np

class PeakLoss(Scene):
    def construct(self):
        self.camera.background_color='#122936'
        title=Text('同一量杆，容量先增后减',font='Microsoft YaHei',font_size=32).to_edge(UP)
        ax=Axes(x_range=[0,1,.2],y_range=[0,.22,.05],x_length=9,y_length=4,
                tips=False,axis_config={'include_ticks':True}).shift(DOWN*.3)
        labels=VGroup(Text('t = h/(2d)',font_size=23).next_to(ax,DOWN),
                      Text('W',font_size=23).next_to(ax,LEFT))
        curve=ax.plot(lambda t:.5*t*(1-t*t),x_range=[0,1],color=BLUE_C)
        star=1/np.sqrt(3);mark=DashedLine(ax.c2p(star,0),ax.c2p(star,.21),color=YELLOW)
        t=ValueTracker(.1)
        dot=always_redraw(lambda:Dot(ax.c2p(t.get_value(),.5*t.get_value()*(1-t.get_value()**2)),color=TEAL_A))
        self.play(FadeIn(title),Create(ax),FadeIn(labels),Create(curve),Create(mark),run_time=2)
        self.add(dot)
        self.play(t.animate.set_value(star),run_time=6,rate_func=linear);self.wait(2)
        self.play(t.animate.set_value(.95),run_time=6,rate_func=linear);self.wait(2)
        self.play(*[FadeOut(m) for m in list(self.mobjects)],run_time=1)
        title2=Text('比例偏差减半，损失约为原来的四分之一',font='Microsoft YaHei',font_size=29).to_edge(UP)
        ax2=Axes(x_range=[0,.1,.02],y_range=[0,.05,.01],x_length=9,y_length=4,
                 tips=False,axis_config={'include_ticks':True}).shift(DOWN*.3)
        loss=lambda u:(np.sqrt(3)/2*u*u+.5*u**3)/(1/(3*np.sqrt(3)))
        labels2=VGroup(Text('u',font_size=23).next_to(ax2,DOWN),Text('relative loss',font_size=21).next_to(ax2,LEFT))
        curve2=ax2.plot(loss,x_range=[0,.1],color=BLUE_C)
        v=ValueTracker(.08)
        dot2=always_redraw(lambda:Dot(ax2.c2p(v.get_value(),loss(v.get_value())),color=TEAL_A))
        values=always_redraw(lambda:Text(f'u = {v.get_value():.3f}     loss = {100*loss(v.get_value()):.4f}%',font_size=24).to_edge(DOWN))
        self.play(FadeIn(title2),Create(ax2),Create(curve2),FadeIn(labels2),run_time=2)
        self.add(dot2,values);self.wait(2)
        self.play(v.animate.set_value(.04),run_time=4);self.wait(2)
        self.play(v.animate.set_value(.02),run_time=4);self.wait(3)
