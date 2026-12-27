"""Beat 1, staging pass: the four objects, the four nodes, the collapse.

Changes from the first re-cut, from his notes on the sheet:
  * the nodes are the payoff, so they are objects: radius 0.42, across the frame's
    centre line, and each one arrives a little heavier than the last
  * the protein folds in depth: the chain is built in three dimensions and projected
    with foreshortening, so it turns away from the viewer instead of coiling flat
  * scaffolding dims to its floor as each node is made, so the collapse happens in a
    frame holding four nodes and nothing else
  * the opening mosaic has presence before anything else happens
  * the narrator enters here, because this is where the viewer meets it

Clause boundaries from ml-001 (silencedetect): 0.20, 2.72, 3.15, 4.44, 4.81, 7.54,
8.20, 11.60, 12.27, 14.84, 15.58, 17.51.
"""
import numpy as np

from manimlib import *

FLOOR = 0.06
NODE_Y = 0.0
NODE_X = [-3.9, -1.3, 1.3, 3.9]


def project(p, tilt=0.22, persp=0.16):
    """Cheap 3D: a point (x, y, z) to the screen, with real foreshortening."""
    s = 1.0 / (1.0 + persp * p[2])
    return np.array([p[0] * s, p[1] * s + tilt * p[2], 0.0])


class Beat1Staged(Scene):

    _t = 0.0

    def p(self, *args, **kwargs):
        self.play(*args, **kwargs)
        self._t += kwargs.get("run_time", 1.0)

    def w(self, d=1.0):
        self.wait(d)
        self._t += d

    def sync(self, t):
        if t > self._t + 0.01:
            self.w(t - self._t)

    def construct(self):
        self.camera.frame.set_height(8.0)

        # ---- clause 1: many things at once, with enough presence to register --
        mosaic = VGroup()
        for i in range(6):
            for j in range(4):
                sq = Square(side_length=0.44, stroke_width=1.4,
                            stroke_color=BLUE, stroke_opacity=0.55,
                            fill_color=BLUE, fill_opacity=0.10)
                sq.move_to(LEFT * 1.1 + RIGHT * i * 0.56 + UP * 0.9 + DOWN * j * 0.56)
                mosaic.add(sq)
        self.w(0.20)
        self.p(LaggedStartMap(FadeIn, mosaic, lag_ratio=0.03), run_time=1.7)
        self.p(mosaic.animate.set_opacity(0.30).scale(1.15), run_time=0.35)

        # the narrator arrives here: this is where the viewer meets it
        narrator = AlphaNarrator(height=1.4)
        narrator.move_to(LEFT * 5.3 + DOWN * 1.7)
        self.p(FadeIn(narrator, shift=UP * 0.15), run_time=0.5)
        self.sync(3.15)

        nodes = VGroup()
        sizes = [0.40, 0.44, 0.48, 0.52]

        def make_node(radius, motif):
            """A node keeps a trace of the thing it was made from."""
            ring = Circle(radius=radius, stroke_width=3.0, stroke_color=WHITE,
                          fill_color=WHITE, fill_opacity=0.10)
            m = motif.copy()
            m.set_stroke(WHITE, 2.0)
            m.move_to(ring.get_center())
            return VGroup(ring, m)

        def code_motif(r):
            g = VGroup()
            for k, frac in enumerate((0.95, 0.7, 0.85)):
                ln = Line(LEFT * r * frac * 0.55, RIGHT * r * frac * 0.55,
                          stroke_width=2.0, stroke_color=WHITE)
                ln.move_to(UP * (0.22 - k * 0.22) * r)
                g.add(ln)
            return g

        def helix_motif(r):
            pts = [np.array([r * 0.5 * np.cos(t), r * 0.55 * np.sin(t), 0.0])
                   for t in np.linspace(0, 2.2 * np.pi, 12)]
            return VGroup(*[Line(pts[i], pts[i + 1], stroke_width=2.0, stroke_color=WHITE)
                            for i in range(len(pts) - 1)])

        def grid_motif(r):
            g = VGroup()
            for i in (-1, 0, 1):
                g.add(Line(RIGHT * i * r * 0.42 + UP * r * 0.42,
                           RIGHT * i * r * 0.42 + DOWN * r * 0.42,
                           stroke_width=1.6, stroke_color=WHITE))
                g.add(Line(LEFT * r * 0.42 + UP * i * r * 0.42,
                           RIGHT * r * 0.42 + UP * i * r * 0.42,
                           stroke_width=1.6, stroke_color=WHITE))
            return g

        def image_motif(r):
            g = VGroup()
            for i in range(3):
                for j in range(3):
                    on = (i, j) in ((0, 1), (1, 0), (1, 1), (1, 2), (2, 1))
                    sq = Square(side_length=r * 0.26, stroke_width=0,
                                fill_color=WHITE, fill_opacity=0.95 if on else 0.15)
                    sq.move_to(RIGHT * (i - 1) * r * 0.28 + UP * (j - 1) * r * 0.28)
                    g.add(sq)
            return g

        # ---- clause 2: software is lines of type, folded into node one ------
        code = VGroup()
        for k in range(10):
            ln = Line(ORIGIN, RIGHT * np.random.uniform(1.2, 3.4), stroke_width=3.4,
                      stroke_color=WHITE)
            ln.move_to(LEFT * 1.5 + DOWN * (k * 0.26 - 1.15))
            code.add(ln)
        self.p(LaggedStartMap(ShowCreation, code, lag_ratio=0.06), run_time=0.6)
        node1 = make_node(sizes[0], code_motif(sizes[0]))
        node1.move_to([NODE_X[0], NODE_Y, 0])
        self.p(Transform(code, node1), run_time=0.55)
        nodes.add(code)
        self.p(narrator.look_at_anim(code, run_time=0.3), run_time=0.3)
        self.sync(4.81)

        # ---- clause 3: a protein folding in depth ---------------------------
        def helix(fold):
            pts = []
            for t in np.linspace(0, 6 * np.pi, 40):
                rad = 1.35 * (1 - fold * 0.55)
                zamp = 1.25 * (1 + fold * 0.35)
                pts.append(project(np.array([rad * np.cos(t),
                                             -1.9 + t * 0.30 * (1 - fold * 0.55),
                                             zamp * np.sin(t)])))
            return pts

        ext = helix(0.0)
        chain = VGroup(*[Line(ext[i], ext[i + 1], stroke_width=4.2, stroke_color=GREEN)
                         for i in range(len(ext) - 1)])
        chain.move_to(UP * 0.2)
        self.p(LaggedStartMap(ShowCreation, chain, lag_ratio=0.025), run_time=0.9)
        folded_pts = helix(1.0)
        folded = VGroup(*[Line(folded_pts[i], folded_pts[i + 1], stroke_width=4.2,
                               stroke_color=GREEN) for i in range(len(folded_pts) - 1)])
        folded.move_to(UP * 0.2)
        self.p(Transform(chain, folded), run_time=0.9)
        self.p(chain.animate.set_opacity(FLOOR), run_time=0.3)
        node2 = Circle(radius=sizes[1], stroke_width=0, fill_color=WHITE,
                       fill_opacity=1.0).move_to([NODE_X[1], NODE_Y, 0])
        self.p(FadeIn(node2, scale=1.6), run_time=0.4)
        nodes.add(node2)
        self.p(narrator.look_at_anim(node2, run_time=0.3), run_time=0.3)
        self.sync(8.20)

        # ---- clause 4: a lattice, one stone landing -------------------------
        lattice = VGroup()
        for i in range(11):
            lattice.add(Line(LEFT * 1.8 + RIGHT * i * 0.36 + UP * 1.8,
                             LEFT * 1.8 + RIGHT * i * 0.36 + DOWN * 1.8,
                             stroke_width=2.0, stroke_color=BLUE, stroke_opacity=0.6))
            lattice.add(Line(LEFT * 1.8 + UP * (1.8 - i * 0.36),
                             RIGHT * 1.8 + UP * (1.8 - i * 0.36),
                             stroke_width=2.0, stroke_color=BLUE, stroke_opacity=0.6))
        lattice.move_to(UP * 0.1)
        self.p(LaggedStartMap(ShowCreation, lattice, lag_ratio=0.015), run_time=0.9)
        stone = Circle(radius=0.22, stroke_width=0, fill_color=WHITE, fill_opacity=1.0)
        stone.move_to(UP * 2.9)
        self.p(stone.animate.move_to(UP * 0.35), run_time=0.4)
        self.w(0.4)
        self.p(VGroup(lattice, stone).animate.set_opacity(FLOOR), run_time=0.3)
        node3 = Circle(radius=sizes[2], stroke_width=0, fill_color=WHITE,
                       fill_opacity=1.0).move_to([NODE_X[2], NODE_Y, 0])
        self.p(FadeIn(node3, scale=1.6), run_time=0.4)
        nodes.add(node3)
        self.p(narrator.look_at_anim(node3, run_time=0.3), run_time=0.3)
        self.sync(12.27)

        # ---- clause 5: noise resolving into an image ------------------------
        rng = np.random.default_rng(3)
        noise = VGroup(*[Dot(radius=0.028, color=WHITE, fill_opacity=0.6).move_to(
            RIGHT * rng.uniform(-2.2, 2.2) + UP * rng.uniform(-1.8, 1.8))
            for _ in range(420)])
        self.p(FadeIn(noise), run_time=0.4)
        image = VGroup()
        for i in range(17):
            for j in range(17):
                on = (i - 8) ** 2 + (j - 8) ** 2 < 30
                image.add(Square(side_length=0.24, stroke_width=0,
                                 fill_color=WHITE,
                                 fill_opacity=0.95 if on else 0.05).move_to(
                    RIGHT * (i - 8) * 0.255 + UP * (j - 8) * 0.255))
        self.p(Transform(noise, image), run_time=0.9)
        self.p(noise.animate.set_opacity(FLOOR), run_time=0.3)
        node4 = Circle(radius=sizes[3], stroke_width=0, fill_color=WHITE,
                       fill_opacity=1.0).move_to([NODE_X[3], NODE_Y, 0])
        self.p(FadeIn(node4, scale=1.6), run_time=0.4)
        nodes.add(node4)
        self.p(narrator.look_at_anim(node4, run_time=0.3), run_time=0.3)
        self.sync(15.58)

        # ---- clause 6: the four collapse into one ---------------------------
        # the scaffolding is already at its floor; the frame holds four nodes
        self.p(nodes.animate.arrange(RIGHT, buff=0.9).move_to(UP * 0.1), run_time=0.5)
        one = Circle(radius=0.75, stroke_width=0, fill_color=YELLOW, fill_opacity=1.0)
        one.move_to(UP * 0.1)
        self.p(Transform(nodes, one), run_time=0.6)
        self.p(one.animate.scale(1.18), run_time=0.25)
        self.p(one.animate.scale(1 / 1.18), run_time=0.25)
        self.p(narrator.look_at_anim(one, run_time=0.35), run_time=0.35)
        self.sync(17.55)
