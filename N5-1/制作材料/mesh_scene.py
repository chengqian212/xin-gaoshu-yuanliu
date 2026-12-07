from manim import Scene,Text,Line,Polygon,VMobject,VGroup,Transform
import numpy as np

BLUE='#3b779d'; ORANGE='#d58a31'; INK='#263c4b'
class MeshComparison(Scene):
    def construct(self):
        self.camera.background_color='#f6f8fa'
        def text(s,size=25):return Text(s,font='Microsoft YaHei',font_size=size,color=INK)
        def point(j,x,y):return np.array([-5.7+6.8*j+4.5*x,-1.25+2.8*y,0])
        self.add(text('段数增加，每一段都变窄了吗',32).move_to([0,3.25,0]))
        for j,title in enumerate(['全区间均匀细分','只细分左半边']):
            self.add(text(title,27).move_to([-3.45+6.8*j,2.45,0]))
            self.add(Line(point(j,0,0),point(j,1.06,0),color=INK),Line(point(j,0,0),point(j,0,1.08),color=INK))
            for x,label in [(0,'0'),(.5,'1/2'),(1,'1')]:self.add(text(label,18).move_to(point(j,x,-.1)))
        def rectangles(j,p):
            group=VGroup()
            for a,b in zip(p[:-1],p[1:]):
                group.add(Polygon(point(j,a,0),point(j,b,0),point(j,b,a*a),point(j,a,a*a),fill_color=BLUE,fill_opacity=.45,stroke_width=.35,stroke_color=BLUE))
                group.add(Polygon(point(j,a,a*a),point(j,b,a*a),point(j,b,b*b),point(j,a,b*b),fill_color=ORANGE,fill_opacity=.55,stroke_width=.35,stroke_color=ORANGE))
            return group
        def partitions(n):return [np.linspace(0,1,n+1),np.r_[np.linspace(0,.5,n+1),1]]
        def stats(j,p):
            w=np.diff(p);gap=float((p[1:]**2-p[:-1]**2)@w)
            return VGroup(text(f'共{len(w)}段，最大宽度 {max(w):.5f}',21).move_to([-3.45+6.8*j,-2.0,0]),
                          text(f'上下界差 {gap:.6f}',21).move_to([-3.45+6.8*j,-2.47,0]))
        curves=[]
        for j in range(2):
            curve=VMobject(color=INK,stroke_width=2.5);curve.set_points_as_corners([point(j,x,x*x) for x in np.linspace(0,1,101)]);curves.append(curve)
        p=partitions(4);bars=[rectangles(j,p[j]) for j in range(2)];metrics=[stats(j,p[j]) for j in range(2)]
        caption=text('蓝色记录下和，橙色记录上下矩形之间的差',25).move_to([0,-3.25,0])
        self.add(*bars,*curves,*metrics,caption);self.wait(8)
        captions=['两边都在增加分点，右半段仍保留一整块','右半段宽1/2，它单独留下的界差始终为3/8','左图所有小段一起变窄，右图最大宽度仍为1/2']
        for n,s in zip([8,16,32],captions):
            p=partitions(n)
            self.remove(*metrics,caption)
            transition=text('增加分点，比较最宽的小段',25).move_to([0,-3.25,0])
            self.add(transition)
            self.play(*[Transform(bars[j],rectangles(j,p[j])) for j in range(2)],run_time=2)
            self.remove(transition)
            metrics=[stats(j,p[j]) for j in range(2)]
            caption=text(s,25).move_to([0,-3.25,0])
            self.add(*metrics,caption);self.wait(6)
        self.remove(caption)
        self.add(text('黎曼积分控制最宽的一段，并要求任意取点都得到同一个数',24).move_to([0,-3.25,0]))
        self.wait(8)
