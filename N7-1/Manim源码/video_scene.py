"""独立可渲染的120秒悬链线推导。"""
from manim import *
import numpy as np
from pathlib import Path
import hashlib
import re
from matplotlib.mathtext import math_to_image


class Formula(SVGMobject):
    """以mathtext排版LaTeX数学SVG，不要求本机TeX发行版。"""
    def __init__(self, expression, font_size=36, color=BLACK):
        folder = Path(config.media_dir) / 'formula_svg'
        folder.mkdir(parents=True, exist_ok=True)
        target = folder / (hashlib.sha256(expression.encode()).hexdigest()[:16] + '.svg')
        if not target.exists():
            math_to_image('$' + expression + '$', target, format='svg', dpi=200)
            svg = target.read_text(encoding='utf-8')
            svg = re.sub(r'<g id="patch_1">.*?</g>', '', svg, flags=re.S)
            target.write_text(svg, encoding='utf-8')
        super().__init__(target, color=color)
        self.set(height=font_size / 65)
        if self.width > 5.7:
            self.scale_to_fit_width(5.7)


class CatenaryBalance(Scene):
    def construct(self):
        self.camera.background_color = '#f8fafb'
        ink, blue, orange = '#233e49', '#176c83', '#b96b25'
        def text(s, size=25):
            obj = Text(s, font='Microsoft YaHei', font_size=size, color=ink, line_spacing=1.2)
            if obj.width > 12.4:
                obj.scale_to_fit_width(12.4)
            return obj
        def formula(s, y=0, size=36):
            return Formula(s, font_size=size, color=ink).move_to([3,y,0])
        def hold_until(t):
            assert self.time <= t+.1, (self.time,t)
            if t > self.time:
                self.wait(t-self.time)
        title=text('链段平衡，怎样变成曲线方程',32).to_edge(UP)
        caption=text('固定同一条静止的链，从最低点O截到右侧P点',24).to_edge(DOWN)
        self.add(title,caption)
        def change_caption(s):
            nonlocal caption
            nxt=text(s,24).to_edge(DOWN)
            self.play(ReplacementTransform(caption,nxt),run_time=1)
            caption=nxt

        # 0—12：截取对象、链长与每米重量。
        axes=Axes(x_range=[-.6,1.8,.6],y_range=[-.6,1.8,.6],x_length=4.4,y_length=4.4,
                  axis_config={'color':GRAY,'include_tip':False}).shift(LEFT*3+DOWN*.1)
        f=lambda x:np.cosh(x)-1
        p0,p1=axes.c2p(0,0),axes.c2p(1,f(1))
        chain=axes.plot(f,x_range=[0,1],color=blue,stroke_width=5)
        labels=VGroup(text('O',22).next_to(p0,DOWN),text('P',22).next_to(p1,LEFT),
                      text('沿链量出的长度 s',21).move_to(axes.c2p(.3,1.3)))
        dots=VGroup(Dot(p0,color=ink),Dot(p1,color=ink))
        condition=text('柔软、均匀、不可伸长\n静止，只受重力',24).move_to([3,1.65,0])
        meaning=text('w：每米重量\ns：从O到P的链长\nws：这一段的重量',24).move_to([3,-.1,0])
        self.play(Create(axes),Create(chain),FadeIn(dots),FadeIn(labels),FadeIn(condition),FadeIn(meaning),run_time=3)
        hold_until(12)

        # 12—30：力、分量、两个方向的平衡式。
        self.play(FadeOut(meaning),run_time=1)
        force_h=Arrow(p0,axes.c2p(-.4,0),buff=0,color=orange)
        tip=axes.c2p(1.4,f(1)+.4*np.sinh(1))
        corner=np.array([tip[0],p1[1],0])
        force_t=Arrow(p1,tip,buff=0,color=orange)
        cx=1-(np.cosh(1)-1)/np.sinh(1)
        cy=(.5+.25*np.sinh(2)-np.sinh(1))/np.sinh(1)
        weight=Arrow(axes.c2p(cx,cy),axes.c2p(cx,cy-.4*np.sinh(1)),buff=0,color=orange)
        force_labels=VGroup(Formula('H',color=ink,font_size=28).next_to(force_h,UP),
                           Formula('T',color=ink,font_size=28).next_to(tip,UP),
                           Formula('ws',color=ink,font_size=28).next_to(weight,RIGHT))
        for arrow in [force_h,force_t,weight]:
            self.play(GrowArrow(arrow),run_time=1)
        self.play(FadeIn(force_labels),run_time=1)
        components=VGroup(DashedLine(p1,corner,color=blue),DashedLine(corner,tip,color=blue))
        component_labels=VGroup(Formula('H',color=blue,font_size=24).next_to(components[0],DOWN),
                               Formula('ws',color=blue,font_size=24).next_to(components[1],RIGHT))
        angle=Angle(Line(p1,p1+RIGHT),Line(p1,tip),radius=.34,color=ink)
        theta=Formula(r'\theta',font_size=24,color=ink).move_to(p1+RIGHT*.5+UP*.15)
        self.play(Create(components),FadeIn(component_labels),Create(angle),FadeIn(theta),run_time=2)
        eqh=formula(r'T\cos\theta=H',.25)
        eqv=formula(r'T\sin\theta=ws',-.9)
        self.play(Write(eqh),run_time=2)
        self.play(Write(eqv),run_time=2)
        change_caption('水平方向相抵；竖直方向，向上的分量托住这段链')
        hold_until(30)

        # 30—48：两式相除，连接切线斜率，说明a为常数。
        ratio=formula(r'\tan\theta=\frac{ws}{H}',.35)
        self.play(FadeOut(eqh),ReplacementTransform(eqv,ratio),run_time=2)
        slope=formula(r'y^\prime=\tan\theta',-.85)
        self.play(Write(slope),run_time=2)
        change_caption('两式相除消去T；切线斜率就是这个角的正切')
        self.wait(3)
        param=formula(r'a=\frac{H}{w}>0,\qquad y^\prime=\frac{s}{a}',-2,32)
        self.play(Write(param),run_time=2)
        change_caption('P沿同一条链移动，O处的H不变；w固定，所以a也是常数')
        hold_until(48)

        # 48—64：邻近两点、短弦与短弧。
        old=VGroup(axes,chain,labels,dots,condition,force_h,force_t,weight,force_labels,
                   components,component_labels,angle,theta,ratio,slope,param)
        self.play(FadeOut(old),run_time=1)
        self.add(title)
        change_caption('现在看邻近两点P、Q：短弦用勾股定理计算，近似短弧')
        a=Axes(x_range=[0,1.5,.5],y_range=[0,1.5,.5],x_length=4.3,y_length=4.3,
               axis_config={'color':GRAY,'include_tip':False}).shift(LEFT*3+DOWN*.1)
        c=a.plot(f,x_range=[0,1.4],color=blue)
        def chord_group(hi):
            u,v=a.c2p(.4,f(.4)),a.c2p(hi,f(hi))
            k=a.c2p(hi,f(.4))
            return VGroup(Line(u,v,color=orange,stroke_width=5),
                          DashedLine(u,k,color=ink),DashedLine(k,v,color=ink),
                          Formula(r'\Delta x',font_size=26,color=ink).next_to(Line(u,k),DOWN),
                          Formula(r'\Delta y',font_size=26,color=ink).next_to(Line(k,v),RIGHT),
                          text('P',20).next_to(u,LEFT),text('Q',20).next_to(v,UP))
        chord=chord_group(1.1)
        length=formula(r'\Delta s\ \approx\ \sqrt{(\Delta x)^2+(\Delta y)^2}',1.3,32)
        self.play(Create(a),Create(c),FadeIn(chord),run_time=3)
        self.play(Write(length),run_time=3)
        hold_until(64)

        # 64—80：明确除以Δx，保留变化比中间式。
        ratio_length=formula(r'\frac{\Delta s}{\Delta x}\ \approx\ \sqrt{1+\left(\frac{\Delta y}{\Delta x}\right)^2}',-.25,55)
        change_caption('右半边取Δx大于0；勾股式两边除以Δx，得到两个变化比')
        self.play(Write(ratio_length),run_time=3)
        hold_until(80)

        # 80—96：让Q靠近P，再用导数取代变化比。
        change_caption('让Q靠近P：短弦逼近短弧，两个变化比分别趋向导数')
        for hi in [.9,.7,.55]:
            nxt=chord_group(hi)
            self.play(ReplacementTransform(chord,nxt),run_time=1.5)
            chord=nxt
        rate=formula(r'\frac{ds}{dx}=\sqrt{1+(y^\prime)^2}',-1.9,37)
        self.play(Write(rate),run_time=3)
        hold_until(96)

        # 96—110：对同一个x求导，a是常数。
        self.play(FadeOut(length),FadeOut(ratio_length),run_time=1)
        relation=formula(r'y^\prime=\frac{s}{a}',1.35)
        differentiated=formula(r'y^{\prime\prime}=\frac{1}{a}\frac{ds}{dx}',-.1,37)
        self.play(Write(relation),run_time=2)
        change_caption('回到斜率关系；两边对x求导，常数1/a保留在外面')
        self.play(Write(differentiated),run_time=3)
        hold_until(110)

        # 110—120：代入刚得到的弧长变化率。
        final=formula(r'y^{\prime\prime}=\frac{1}{a}\sqrt{1+(y^\prime)^2}',-1.9,38)
        change_caption('把刚得到的弧长变化率代入：这就是每段链都须满足的方程')
        self.play(ReplacementTransform(rate,final),run_time=3)
        self.play(Circumscribe(final,color=orange),run_time=2)
        hold_until(120)
