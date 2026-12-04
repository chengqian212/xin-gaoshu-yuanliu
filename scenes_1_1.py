"""高数源流 1-1 配套动画。渲染：manim -qh scenes_1_1.py SquareWaveGrows"""
from manim import *
import numpy as np

FONT = "PingFang SC"
BG = "#14161a"
INK = "#eef0f3"
INK2 = "#9aa3ad"
BLUE_ = "#4b93ea"
ORANGE_ = "#ef7448"
GREEN_ = "#36b98a"
GRID = "#2c3138"

config.background_color = BG


def T(s, size=30, color=INK, **kw):
    return Text(s, font=FONT, font_size=size, color=color, **kw)


def caption(scene, old, s, color=INK2):
    new = T(s, 26, color).to_edge(DOWN, buff=0.45)
    if old is None:
        scene.play(FadeIn(new, shift=UP * 0.2), run_time=0.6)
    else:
        scene.play(FadeOut(old, shift=UP * 0.2), FadeIn(new, shift=UP * 0.2), run_time=0.6)
    return new


def S(x, N):
    k = np.arange(1, N + 1)
    return 4 / np.pi * np.sum(np.sin(np.outer(np.atleast_1d(x), 2 * k - 1)) / (2 * k - 1), axis=1)


class SquareWaveGrows(Scene):
    def construct(self):
        title = T("傅里叶的挑战：方波也是“一个式子”吗？", 36).to_edge(UP, buff=0.4)
        self.play(Write(title), run_time=1.2)

        ax = Axes(x_range=[-PI, PI, PI / 2], y_range=[-1.5, 1.5, 0.5], x_length=11, y_length=4.2,
                  axis_config={"color": INK2, "stroke_width": 2, "include_ticks": False}).shift(DOWN * 0.55)
        self.play(Create(ax), run_time=0.8)

        sq = VGroup(
            Line(ax.c2p(-PI, -1), ax.c2p(0, -1)), Line(ax.c2p(0, 1), ax.c2p(PI, 1))
        ).set_stroke(GRID, 14)
        self.play(FadeIn(sq))
        cap = caption(self, None, "目标：一段是 −1，一段是 +1，在 0 处跳跃。欧拉会说这是“两个式子”。")
        self.wait(1.2)

        def curve(N, color=BLUE_):
            return ax.plot(lambda x: float(S(x, N)[0]), x_range=[-PI, PI, 0.004], color=color, stroke_width=4)

        formula = MathTex(r"\frac{4}{\pi}\Big(", r"\sin x", r"+\frac{\sin 3x}{3}", r"+\frac{\sin 5x}{5}", r"+\cdots", r"\Big)",
                          color=INK, font_size=38).next_to(title, DOWN, buff=0.2)
        formula[2:5].set_opacity(0.15)
        self.play(FadeIn(formula))

        c = curve(1)
        n_label = T("1 项", 30, BLUE_).to_corner(UR, buff=0.6).shift(DOWN * 1.1)
        self.play(Create(c), FadeIn(n_label), run_time=1.2)
        cap = caption(self, cap, "傅里叶：把正弦一项一项加上去……")
        for N, show in [(2, 2), (3, 3), (5, 4), (10, 4), (25, 4), (60, 4)]:
            new_c = curve(N)
            new_label = T(f"{N} 项", 30, BLUE_).move_to(n_label)
            anims = [Transform(c, new_c), Transform(n_label, new_label)]
            if show <= 4:
                anims.append(formula[2:show + 1].animate.set_opacity(1))
            self.play(*anims, run_time=0.9)
            self.wait(0.25)
        cap = caption(self, cap, "光滑的正弦，加出了一个跳跃。“一个式子”画出来却是两段直线。", INK)
        self.wait(1.6)

        # Gibbs overshoot: zoom near the jump
        g = 1.1789797
        gl = DashedLine(ax.c2p(-0.2, g), ax.c2p(PI, g), color=ORANGE_, stroke_width=3)
        gt = T("≈ 1.179：尖角高出约 9%", 26, ORANGE_).next_to(ax.c2p(1.5, g), UP, buff=0.12)
        self.play(Create(gl), FadeIn(gt))
        cap = caption(self, cap, "可是跳跃旁边总有一个尖角。项数再多，它也只变窄、不变矮。")
        for N in [120, 300]:
            new_c = curve(N)
            self.play(Transform(c, new_c), Transform(n_label, T(f"{N} 项", 30, BLUE_).move_to(n_label)), run_time=1.0)
            self.wait(0.4)
        cap = caption(self, cap, "1898 年迈克耳孙的谐波分析仪引出讨论；1899 年吉布斯指出：尖角是数学本身的性质。")
        self.wait(2.2)

        self.play(*[FadeOut(m) for m in [c, sq, gl, gt, ax, formula, n_label]], run_time=0.8)
        end = VGroup(
            T("一条无穷级数，可以画出折线和跳跃。", 34),
            T("“函数＝式子”从此失去了区分能力。", 34, ORANGE_),
            T("狄利克雷（1837）：函数只问对应，不问式子。", 34, GREEN_),
        ).arrange(DOWN, buff=0.45)
        self.play(FadeOut(cap), LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in end], lag_ratio=0.5), run_time=2.0)
        self.wait(2.5)
