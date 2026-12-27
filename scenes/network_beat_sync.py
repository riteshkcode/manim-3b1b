"""NetworkBeatSync: the approved network beat, retimed to ml-001.wav (18.0 s).

Phrase boundaries measured from the wav with silencedetect, matched to the
narration transcript:

   0.20- 2.72  "Every AI breakthrough you have seen recently"
   3.15- 4.44  "writing working software"
   4.81- 7.54  "predicting how proteins fold inside the human body"
   8.20-11.60  "beating world champions at games humans spent centuries mastering"
  12.27-14.84  "generating realistic video out of thin air"
  15.58-17.51  "comes down to one absurd fact"

The visual beats are placed on those boundaries:
  0.20  title sigma(Wx + b) writes
  3.15  the quiet network settles
  4.81  the signal runs the path, one hop per 0.5 s
  8.20  the weight row resolves
  9.60  the input column resolves
 12.27  the sigmoid axis appears and the curve traces
 13.40  the dot rides to 0.6
 15.58  the arithmetic builds term by term
 17.00  "= 0.6" lands, just before "one absurd fact" finishes
 18.00  end

Render:  bash /workspace/proj/render_sync.sh
"""
import os

from manimlib import *

BLUE_POS = "#58C4DD"
CORAL_NEG = "#FC6255"
YELLOW_W = "#F4D345"

LAYER_SIZES = [4, 7, 8, 7, 5, 3]
ACTIVE_PATH = [1, 3, 4, 3, 2, 0]


def sigmoid(x):
    return 1.0 / (1.0 + np.exp(-x))


class NetworkBeatSync(Scene):
    def construct(self):
        self.clock = 0.0

        def wait_until(t):
            d = t - self.clock
            if d > 0.01:
                self.wait(d)
                self.clock = t

        def play_until(t, *anims, **kwargs):
            d = max(t - self.clock, 0.1)
            self.play(*anims, run_time=d, **kwargs)
            self.clock = t

        # ---------------- build ---------------------------------------------
        radius, h_gap, v_gap = 0.10, 1.15, 0.62
        layers = VGroup()
        for size in LAYER_SIZES:
            col = VGroup(*[
                Circle(radius=radius, stroke_color=BLUE, stroke_width=2.0)
                for _ in range(size)
            ])
            col.arrange(DOWN, buff=v_gap - 2 * radius)
            layers.add(col)
        layers.arrange(RIGHT, buff=h_gap - 2 * radius)

        active_nodes = [layers[i][idx] for i, idx in enumerate(ACTIVE_PATH)]

        rng = np.random.default_rng(11)
        quiet, lit, hop_edges = VGroup(), VGroup(), []
        for li, (l1, l2) in enumerate(zip(layers[:-1], layers[1:])):
            hop = VGroup()
            for i1, n1 in enumerate(l1):
                for i2, n2 in enumerate(l2):
                    c1, c2 = n1.get_center(), n2.get_center()
                    u = (c2 - c1) / np.linalg.norm(c2 - c1)
                    w = rng.uniform(-1, 1)
                    on_path = (i1 == ACTIVE_PATH[li] and i2 == ACTIVE_PATH[li + 1])
                    line = Line(
                        c1 + u * radius, c2 - u * radius,
                        stroke_color=BLUE_POS if w >= 0 else CORAL_NEG,
                        stroke_width=2.0 if on_path else 1.0,
                        stroke_opacity=0.95 if on_path else 0.10 + 0.12 * abs(w),
                    )
                    if on_path:
                        hop.add(line)
                        lit.add(line)
                    else:
                        quiet.add(line)
            hop_edges.append(hop)

        halos = Group(*[
            GlowDot(color=BLUE, radius=0.085).move_to(n.get_center())
            for layer in layers for n in layer
        ])
        active_halos = Group(*[
            GlowDot(color=BLUE_A, radius=0.30).move_to(n.get_center())
            for n in active_nodes
        ])

        network = Group(quiet, lit, halos, layers, active_halos)
        f = min(5.6 / network.get_height(), 5.8 / network.get_width())
        network.scale(f)
        network.move_to(LEFT * 4.05 + DOWN * 0.25)

        net_label = Text("the network", font_size=26, font="CMU Serif", color=GREY_B)
        net_label.next_to(network, UP, buff=0.32)

        title = Tex(r"\sigma(Wx + b)", font_size=40)
        title.to_edge(UP, buff=0.6)

        weights = Tex(r"\begin{bmatrix} 0.4 & -0.9 & 0.2 \end{bmatrix}", font_size=40)
        weights.set_color(YELLOW_W)
        inputs = Tex(r"\begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix}", font_size=40)
        inputs.set_color(BLUE_POS)
        dot = Tex(r"\cdot", font_size=40)
        row = VGroup(weights, dot, inputs)
        row.arrange(RIGHT, buff=0.3)
        row.move_to(RIGHT * 3.6 + UP * 2.5)

        ax = Axes(
            x_range=[-4, 4, 1],
            y_range=[0, 1, 0.5],
            width=4.2,
            height=2.0,
            axis_config={"stroke_color": GREY_B, "stroke_width": 1.5},
        )
        graph = ax.get_graph(sigmoid, color=YELLOW_W)
        graph.set_stroke(width=2.6)
        ax.add(graph)
        plot = Group(ax)
        plot.move_to(RIGHT * 3.6 + DOWN * 1.85)

        tracker = ValueTracker(-4.0)
        tip = GlowDot(color=GREEN, radius=0.11)
        tip.add_updater(lambda m: m.move_to(
            ax.c2p(tracker.get_value(), sigmoid(tracker.get_value()))
        ))
        tip.update()
        point_label = Tex(r"\sigma(0.6) \approx 0.65", font_size=26, color=GREEN)
        point_label.next_to(ax.c2p(0.6, sigmoid(0.6)), RIGHT, buff=0.18)

        # ---------------- timed build ----------------------------------------
        play_until(1.45, Write(title))
        wait_until(3.15)
        play_until(4.25, FadeIn(quiet), FadeIn(halos), FadeIn(layers), FadeIn(net_label))

        wait_until(4.85)
        self.play(Flash(active_nodes[0], color=BLUE_A, flash_radius=0.34), run_time=0.35)
        self.clock += 0.35
        for i, hop in enumerate(hop_edges):
            play_until(5.20 + 0.50 * (i + 1),
                       *[e.animate.set_stroke(width=2.4, opacity=1.0) for e in hop],
                       ShowPassingFlash(hop.copy().set_stroke(width=7, color=WHITE),
                                        time_width=0.6),
                       FadeIn(active_halos[i + 1]))

        wait_until(8.20)
        play_until(9.50, Write(weights))
        play_until(10.80, Write(dot), Write(inputs))

        wait_until(12.27)
        play_until(13.10, FadeIn(ax.get_axes()))
        play_until(14.80, ShowCreation(graph))

        # Phrase 6, "comes down to one absurd fact": the stack blooms once and
        # holds. Nothing new enters the frame; the reveal is the network itself.
        wait_until(15.58)
        bloom = Group(*[
            GlowDot(color=BLUE_A, radius=0.22).move_to(n.get_center())
            for layer in layers for n in layer
        ])
        bloom.set_opacity(0)
        self.add(bloom)
        self.play(
            bloom.animate.set_opacity(0.9),
            *[n.animate.set_stroke(width=3.2) for layer in layers for n in layer],
            run_time=0.7,
        )
        self.clock += 0.7
        self.play(
            bloom.animate.set_opacity(0.35),
            *[n.animate.set_stroke(width=2.2) for layer in layers for n in layer],
            run_time=0.8,
        )
        self.clock += 0.8
        wait_until(18.0)
