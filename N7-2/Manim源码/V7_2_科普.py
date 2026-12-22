from manim import *
import numpy as np
from pathlib import Path
from hashlib import sha256
from matplotlib.mathtext import math_to_image
import xml.etree.ElementTree as ET

class BrachistochroneStory(Scene):
    """Five timed classroom segments, total duration 65 seconds."""
    def words(self,text,y=2.8,size=30):
        obj=Text(text,font="Microsoft YaHei",font_size=size,color="#e7edf2")
        if obj.width>12.6: obj.scale_to_fit_width(12.6)
        return obj.move_to([0,y,0])

    def formula(self, latex):
        # Render LaTeX math syntax to vector paths, independent of system TeX setup.
        folder=Path(config.media_dir)/"formula_svg"
        folder.mkdir(parents=True,exist_ok=True)
        path=folder/(sha256(latex.encode()).hexdigest()[:12]+".svg")
        math_to_image("$"+latex+"$",path,format="svg",dpi=220,color="white")
        # Remove the SVG figure background; keep only the equation's vector paths.
        tree=ET.parse(path)
        for parent in tree.iter():
            for child in list(parent):
                if child.attrib.get("id")=="patch_1":
                    parent.remove(child)
        tree.write(path,encoding="utf-8",xml_declaration=True)
        return SVGMobject(str(path)).scale_to_fit_height(.75)

    def construct(self):
        self.camera.background_color="#142533"
        green="#57c4a5";blue="#85aeca";gold="#f1b464"
        # 12 seconds: recall distance versus travel time.
        title=self.words("路短，未必先到")
        p0=np.array([-3,1.2,0]);p1=np.array([3,-1.2,0])
        line=Line(p0,p1,color=blue)
        curve=ParametricFunction(lambda u: p0+np.array([
            6*(u-np.sin(u))/PI, -2.4*(1-np.cos(u))/2,0]),
            t_range=[0,PI],color=green)
        labels=VGroup(self.words("同起点、同终点，静止出发",2,24),
                      self.words("A直线：约0.841秒    C旋轮线：约0.710秒",-2.1,26),
                      self.words("长度和沿途速度，都影响时间",-2.8,26))
        self.play(FadeIn(title),FadeIn(labels),Create(line),Create(curve),run_time=1)
        self.play(Indicate(line),Indicate(curve),run_time=3)
        self.wait(6);self.play(FadeOut(VGroup(title,labels,line,curve)),run_time=2)
        # 16 seconds: short segments become an integral.
        title=self.words("每段时间相加")
        short=VGroup(*[Rectangle(width=1.1,height=.45,color=green) for _ in range(5)]).arrange(RIGHT,buff=.06)
        eq=self.formula(r"\Delta t_i \approx \frac{\Delta s_i}{v_i}").shift(DOWN*.9)
        cap=self.words("小段路长 ÷ 这一段的大致速度",-2.4,26)
        self.play(FadeIn(title),FadeIn(cap),run_time=1)
        self.play(LaggedStart(*[Create(r) for r in short],lag_ratio=.3),Write(eq),run_time=4)
        integral=self.formula(r"T=\int_0^\ell \frac{1}{v(s)}\,ds").move_to(eq)
        self.play(Transform(eq,integral),run_time=3)
        self.wait(6);self.play(FadeOut(VGroup(title,short,eq,cap)),run_time=2)
        # 15 seconds: Bernoulli's strip construction.
        title=self.words("伯努利按高度分层")
        strips=VGroup(*[Rectangle(width=7,height=.6,stroke_width=1,stroke_color=blue,
                fill_color=green,fill_opacity=.06+.09*j).move_to([0,1-j*.6,0]) for j in range(4)])
        path=VMobject(color=gold).set_points_as_corners([
            [-3,1.3,0],[-2.7,.7,0],[-1.7,.1,0],[.1,-.5,0],[3,-1.1,0]])
        cap=self.words("每层先按定速：路线各段分别计时",-2.3,25)
        foot=self.words("比较快慢区域中的路程；再把层分薄",-2.9,25)
        self.play(FadeIn(title),FadeIn(strips),FadeIn(cap),FadeIn(foot),run_time=1)
        self.play(Create(path),run_time=4)
        self.wait(8);self.play(FadeOut(VGroup(title,strips,path,cap,foot)),run_time=2)
        # 13 seconds: point on a rolling circle.
        title=self.words("圆周同一点画出旋轮线")
        radius=.65;origin=np.array([-4,-.5,0])
        floor=Line([-4,-.5,0],[4,-.5,0],color=blue)
        theta=ValueTracker(0)
        wheel=always_redraw(lambda:Circle(radius=radius,color=blue).move_to(
            origin+np.array([radius*theta.get_value(),radius,0])))
        point=always_redraw(lambda:Dot(origin+np.array([
            radius*(theta.get_value()-np.sin(theta.get_value())),
            radius*(1-np.cos(theta.get_value())),0]),color=gold))
        trail=TracedPath(point.get_center,stroke_color=green,stroke_width=4)
        cap=self.words("合适的一段倒置，成为下滑轨道",-2.3,26)
        self.play(FadeIn(title),FadeIn(floor),FadeIn(wheel),FadeIn(point),FadeIn(cap),run_time=1)
        self.add(trail);self.play(theta.animate.set_value(2*PI),run_time=6,rate_func=linear)
        self.wait(4)
        self.play(FadeOut(VGroup(title,floor,wheel,point,trail,cap)),run_time=2)
        # 9 seconds: conclusion and model conditions.
        title=self.words("答案与条件一起看")
        rows=VGroup(
            self.words("均匀重力 · 无摩擦 · 无空气阻力",1.4,28),
            self.words("理想质点 · 从静止出发",.5,28),
            self.words("最速轨道：适合起终点的一段旋轮线",-.5,28),
            self.words("三轨比赛帮助理解，完整最速性证明未在本片展开",-1.6,23),
            self.words("如果加入阻力，下一步先求新的速度规律",-2.6,24))
        self.play(FadeIn(title),FadeIn(rows),run_time=1);self.wait(8)
