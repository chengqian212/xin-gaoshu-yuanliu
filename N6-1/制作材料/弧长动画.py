from manim import *
import numpy as np

class Chords(Scene):
    def construct(self):
        self.camera.background_color = '#f7fafb'
        title = Text('沿弯路量长度', font='Microsoft YaHei', color='#19465a', font_size=36).to_edge(UP)
        ax = Axes(x_range=[0, 7, 1], y_range=[0, 3, 1], x_length=10, y_length=3,
                  axis_config={'color':GRAY, 'include_ticks':False}).shift(DOWN*.2)
        curve = ParametricFunction(lambda t:ax.c2p(t-np.sin(t),1-np.cos(t)),
                                   t_range=[0,2*np.pi], color='#75aeb9', stroke_width=6)
        note = Text('先用短弦替代弯弧',font='Microsoft YaHei',color='#19465a',font_size=27).to_edge(DOWN)
        self.play(FadeIn(title), Create(ax), run_time=2)
        self.play(Create(curve), FadeIn(note), run_time=3)
        self.wait(2)
        old = None
        for n in [4, 8, 16, 32]:
            ts = np.linspace(0,2*np.pi,n+1)
            pts = [ax.c2p(t-np.sin(t),1-np.cos(t)) for t in ts]
            poly = VGroup(*[Line(pts[i],pts[i+1],color='#c87534',stroke_width=3) for i in range(n)])
            dots = VGroup(*[Dot(p,color='#19465a',radius=.035) for p in pts])
            group = VGroup(poly,dots)
            label = Text(f'{n} 条弦',font='Microsoft YaHei',color='#19465a',font_size=24).next_to(title,DOWN)
            if old is None:
                self.play(Create(group),FadeIn(label),run_time=2)
            else:
                self.play(ReplacementTransform(old,group),ReplacementTransform(old_label,label),run_time=2)
            self.wait(3)
            old, old_label = group,label
        new_note = Text('加分点时长度不减，误差保证仍需另作论证',font='Microsoft YaHei',color='#19465a',font_size=26).to_edge(DOWN)
        self.play(ReplacementTransform(note,new_note),run_time=2)
        self.wait(4)
