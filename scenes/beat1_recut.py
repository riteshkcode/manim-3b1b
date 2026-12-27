"""Beat 1, re-cut to the mapping table.

Every clause gets its own move, and each breakthrough is the abstract object rather
than a picture of the thing: lines of type, a curve folding, a lattice with one stone,
noise resolving into an image. Each object compresses into a node, and the last clause
collapses the four nodes into one.

Clause boundaries measured from ml-001 (silencedetect), in seconds:
  0.20-2.72  Every AI breakthrough you have seen recently
  3.15-4.44  writing working software,
  4.81-7.54  predicting how proteins fold inside the human body,
  8.20-11.60 beating world champions at games humans spent centuries mastering,
  12.27-14.84 generating realistic video out of thin air,
  15.58-17.51 comes down to one absurd fact.
"""
import numpy as np

from manimlib import *

NODE_Y = -1.5
NODE_X = [-3.4, -1.15, 1.15, 3.4]
DIM = 0.18


class Beat1Recut(Scene):

    def construct(self):
        self.camera.frame.set_height(8.0)

        # ---- clause 1: a mosaic of everything he has seen ------------------
        mosaic = VGroup()
        for i in range(5):
            for j in range(3):
                sq = Square(side_length=0.34, stroke_width=1.0,
                            stroke_color=BLUE, stroke_opacity=0.35,
                            fill_color=BLUE, fill_opacity=0.05)
                sq.move_to(LEFT * 1.4 + RIGHT * i * 0.44 + UP * 0.2 + DOWN * j * 0.44)
                mosaic.add(sq)
        self.play(LaggedStartMap(FadeIn, mosaic, lag_ratio=0.04), run_time=1.6)
        self.wait(0.5)
        mosaic.save_state()
        self.play(mosaic.animate.set_opacity(DIM).scale(0.85), run_time=0.4)

        nodes = VGroup()

        # ---- clause 2: software = lines of type, folding into a node -------
        code = VGroup()
        for k in range(7):
            ln = Line(ORIGIN, RIGHT * np.random.uniform(0.5, 1.5), stroke_width=2.4,
                      stroke_color=WHITE)
            ln.move_to(LEFT * 1.1 + DOWN * (k * 0.16 - 0.45))
            code.add(ln)
        self.play(LaggedStartMap(GrowFromPoint, code, lambda m: m.get_left(),
                                 lag_ratio=0.08), run_time=0.55)
        node1 = Circle(radius=0.16, stroke_width=0, fill_color=WHITE, fill_opacity=0.9)
        node1.move_to([NODE_X[0], NODE_Y, 0])
        self.play(Transform(code, node1), run_time=0.5)
        nodes.add(code)

        # ---- clause 3: a curve folding in three dimensions -----------------
        pts = [np.array([np.cos(t) * 1.3, np.sin(t) * 0.55, 0]) for t in
               np.linspace(0, 3 * np.pi, 16)]
        chain = VGroup(*[Line(pts[i], pts[i + 1], stroke_width=3.2, stroke_color=GREEN)
                         for i in range(len(pts) - 1)])
        chain.move_to(UP * 0.3 + RIGHT * 0.6)
        self.play(LaggedStartMap(Create, chain, lag_ratio=0.05), run_time=0.8)
        # fold: pull the middle of the chain into a tighter coil
        folded = chain.copy()
        folded.stretch(0.45, 0, about_point=folded.get_center())
        folded.stretch(1.6, 1, about_point=folded.get_center())
        folded.rotate(0.6)
        self.play(Transform(chain, folded), run_time=0.9)
        node2 = Circle(radius=0.16, stroke_width=0, fill_color=WHITE, fill_opacity=0.9)
        node2.move_to([NODE_X[1], NODE_Y, 0])
        self.play(Transform(chain, node2), run_time=0.6)
        nodes.add(chain)
        self.play(nodes[0].animate.set_opacity(0.35), run_time=0.3)

        # ---- clause 4: a lattice, one stone landing ------------------------
        lattice = VGroup()
        for i in range(7):
            lattice.add(Line(LEFT * 0.9 + RIGHT * i * 0.3 + UP * 1.0,
                             LEFT * 0.9 + RIGHT * i * 0.3 + DOWN * 0.8,
                             stroke_width=1.4, stroke_color=BLUE, stroke_opacity=0.5))
            lattice.add(Line(LEFT * 0.9 + UP * (1.0 - i * 0.3),
                             RIGHT * 0.9 + UP * (1.0 - i * 0.3),
                             stroke_width=1.4, stroke_color=BLUE, stroke_opacity=0.5))
        lattice.move_to(RIGHT * 0.2 + UP * 0.2)
        self.play(LaggedStartMap(Create, lattice, lag_ratio=0.02), run_time=0.9)
        stone = Circle(radius=0.12, stroke_width=0, fill_color=WHITE, fill_opacity=0.95)
        stone.move_to(RIGHT * 0.2 + UP * 1.5)
        self.play(stone.animate.move_to(RIGHT * 0.2 + UP * 0.25), run_time=0.45)
        self.wait(0.5)
        node3 = Circle(radius=0.16, stroke_width=0, fill_color=WHITE, fill_opacity=0.9)
        node3.move_to([NODE_X[2], NODE_Y, 0])
        self.play(Transform(VGroup(lattice, stone), node3), run_time=0.6)
        nodes.add(node3)
        self.play(nodes[0].animate.set_opacity(0.25),
                  nodes[1].animate.set_opacity(0.35), run_time=0.3)

        # ---- clause 5: noise resolving into an image -----------------------
        rng = np.random.default_rng(3)
        noise = VGroup(*[Dot(radius=0.022, color=WHITE,
                             fill_opacity=0.55).move_to(
            RIGHT * rng.uniform(-1.0, 1.0) + UP * rng.uniform(-0.9, 0.9) + LEFT * 0.4)
            for _ in range(220)])
        self.play(FadeIn(noise), run_time=0.5)
        # the image: a small grid with a shape lit inside it
        image = VGroup()
        for i in range(9):
            for j in range(9):
                on = (i - 4) ** 2 + (j - 4) ** 2 < 9
                image.add(Square(side_length=0.075, stroke_width=0,
                                 fill_color=WHITE if on else WHITE,
                                 fill_opacity=0.9 if on else 0.08).move_to(
                    LEFT * 0.4 + RIGHT * (i - 4) * 0.085 + UP * (j - 4) * 0.085))
        self.play(Transform(noise, image), run_time=0.9)
        node4 = Circle(radius=0.16, stroke_width=0, fill_color=WHITE, fill_opacity=0.9)
        node4.move_to([NODE_X[3], NODE_Y, 0])
        self.play(Transform(noise, node4), run_time=0.55)
        nodes.add(noise)
        self.play(nodes[0].animate.set_opacity(0.20),
                  nodes[1].animate.set_opacity(0.25),
                  nodes[2].animate.set_opacity(0.35), run_time=0.3)

        # ---- clause 6: the four collapse into one --------------------------
        self.play(nodes.animate.arrange(RIGHT, buff=0.55).move_to(ORIGIN),
                  run_time=0.55)
        one = Circle(radius=0.22, stroke_width=0, fill_color=YELLOW, fill_opacity=1.0)
        one.move_to(ORIGIN)
        self.play(Transform(nodes, one), run_time=0.55)
        self.play(one.animate.scale(1.35).set_opacity(0.85), run_time=0.25)
        self.play(one.animate.scale(1 / 1.35).set_opacity(1.0), run_time=0.25)
        self.wait(0.4)
