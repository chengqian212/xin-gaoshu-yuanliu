from manim import Scene, Text, Axes, VGroup, ValueTracker, Dot, Line, FadeIn, FadeOut, Create, always_redraw, linear


class TwoCars(Scene):
    def construct(self):
        self.camera.background_color = '#F7F6F1'
        ink, blue, orange = '#193E4C', '#007F8B', '#C17B20'
        def label(text, size=24, color=ink):
            return Text(text, font='Microsoft YaHei', font_size=size, color=color)
        title=label('区间测速　同一时刻的两车与位置差',32).move_to([0,3.3,0])
        formula=label('s(t)=2t+0.2t(t−5)　　L(t)=2t　　φ(t)=s(t)−L(t)',23).move_to([0,2.65,0])
        left=Axes(x_range=[0,5,1],y_range=[0,10,2],x_length=5.4,y_length=3.6,
                  tips=False,axis_config={'color':ink,'include_ticks':True}).move_to([-3.2,0.1,0])
        right=Axes(x_range=[0,5,1],y_range=[-1.5,0.3,0.5],x_length=5.4,y_length=3.6,
                   tips=False,axis_config={'color':ink,'include_ticks':True}).move_to([3.2,0.1,0])
        axes_labels=VGroup(label('位置 / km',19).move_to([-5.1,2.1,0]),
                           label('位置差 / km',19).move_to([1.4,2.1,0]),
                           label('t / min',18).move_to([-0.5,-2,0]),
                           label('t / min',18).move_to([5.9,-2,0]))
        for axes in [left,right]:
            for x in [0,2.5,5]:
                axes_labels.add(label(str(x),16).move_to(axes.c2p(x,0)+[0,-0.22,0]))
        curve=left.plot(lambda t:2*t+0.2*t*(t-5),x_range=[0,5],color=blue)
        ref=left.plot(lambda t:2*t,x_range=[0,5],color=orange)
        diff=right.plot(lambda t:0.2*t*(t-5),x_range=[0,5],color=blue)
        legend=VGroup(label('实际车',19,blue).move_to([-4.6,-2.5,0]),
                      label('参照车',19,orange).move_to([-2.4,-2.5,0]))
        note=label('两车同时出发，也同时到达。比较同一时刻的位置差。',23).move_to([0,-3.25,0])
        t=ValueTracker(0)
        actual=always_redraw(lambda:Dot(left.c2p(t.get_value(),2*t.get_value()+0.2*t.get_value()*(t.get_value()-5)),color=blue,radius=0.075))
        reference=always_redraw(lambda:Dot(left.c2p(t.get_value(),2*t.get_value()),color=orange,radius=0.065))
        connector=always_redraw(lambda:Line(actual.get_center(),reference.get_center(),color=ink,stroke_width=2))
        delta=always_redraw(lambda:Dot(right.c2p(t.get_value(),0.2*t.get_value()*(t.get_value()-5)),color=blue,radius=0.075))
        self.add(title,formula,left,right,axes_labels,curve,ref,diff,legend,note,connector,actual,reference,delta)
        self.wait(6)
        self.play(t.animate.set_value(2.5),run_time=10,rate_func=linear)
        self.remove(note)
        note=label('t=2.5 min　两车同速，位置差的变化率为零。',23).move_to([0,-3.25,0])
        tangent=left.plot(lambda x:3.75+2*(x-2.5),x_range=[1.2,3.8],color=blue)
        horizontal=right.plot(lambda x:-1.25,x_range=[1.2,3.8],color=orange)
        equalities=label("s'(2.5)=2 km/min　　　φ'(2.5)=0",23).move_to([2.5,-2.5,0])
        self.add(note,equalities)
        self.play(Create(tangent),Create(horizontal),run_time=2)
        self.wait(6)
        self.remove(tangent,horizontal,equalities,note)
        note=label('继续前进，位置差在终点回到零。',23).move_to([0,-3.25,0])
        self.add(note)
        self.play(t.animate.set_value(5),run_time=10,rate_func=linear)
        self.remove(note)
        note=label('减去端点连线后，两端等高。罗尔定理给出内部零导数点。',22).move_to([0,-3.25,0])
        self.add(note)
        self.wait(11)
