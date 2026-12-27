"""NetworkBeatAnim: the approved still, animated.

Order of events, timed so the whole beat is about 11 seconds:
  0.0  title sigma(Wx + b)
  0.6  the quiet network settles in, structure dim, nothing lit
  1.2  signal runs the lit path, node by node, left to right
  3.2  the weight row and input column resolve
  4.4  the arithmetic builds term by term to 0.6
  6.8  the sigmoid axis appears, the curve traces, the dot rides to 0.6
 10.4  hold on the finished frame

Render:  bash /workspace/proj/render_beat.sh
"""
from manimlib import *

BLUE_POS = "#58C4DD"
CORAL_NEG = "#FC6255"
YELLOW_W = "#F4D345"

LAYER_SIZES = [4, 7, 8, 7, 5, 3]
ACTIVE_PATH = [1, 3, 4, 3, 2, 0]


def sigmoid(x):
    return 1.0 / (1.0 + np.exp(-x))


class NetworkBeatAnim(Scene):
    def construct(self):
        # ---------------- build the network --------------------------------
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
        quiet, lit = VGroup(), VGroup()
        hop_edges = []          # edges of the lit path, one group per hop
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

        # ---------------- maths side ---------------------------------------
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

        term1 = Tex(r"= 0.4(1)", font_size=32)
        term2 = Tex(r"+ (-0.9)(0)", font_size=32)
        term3 = Tex(r"+ 0.2(1)", font_size=32)
        term4 = Tex(r"= 0.6", font_size=32)
        term4.set_color(GREEN)
        terms = VGroup(term1, term2, term3, term4)
        terms.arrange(RIGHT, buff=0.18)
        terms.next_to(row, DOWN, buff=0.5)
        terms.align_to(row, LEFT)

        # ---------------- sigmoid plot --------------------------------------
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

        # ---------------- 1. title ------------------------------------------
        self.play(Write(title), run_time=0.9)

        # ---------------- 2. quiet structure --------------------------------
        self.play(
            FadeIn(quiet), FadeIn(halos), FadeIn(layers), FadeIn(net_label),
            run_time=1.0,
        )

        # ---------------- 3. the signal path lights, hop by hop -------------
        self.play(Flash(active_nodes[0], color=BLUE_A, flash_radius=0.34), run_time=0.4)
        for i, hop in enumerate(hop_edges):
            self.play(
                *[e.animate.set_stroke(width=2.4, opacity=1.0) for e in hop],
                ShowPassingFlash(
                    hop.copy().set_stroke(width=7, color=WHITE), time_width=0.6
                ),
                FadeIn(active_halos[i + 1]),
                run_time=0.34,
            )
        self.wait(0.2)

        # ---------------- 4. weights and inputs ------------------------------
        self.play(Write(weights), run_time=0.7)
        self.play(Write(dot), Write(inputs), run_time=0.6)

        # ---------------- 5. arithmetic --------------------------------------
        for term in (term1, term2, term3):
            self.play(FadeIn(term, shift=0.15 * RIGHT), run_time=0.45)
        self.play(FadeIn(term4, shift=0.15 * RIGHT), run_time=0.4)
        self.play(Flash(term4, color=GREEN, flash_radius=0.5), run_time=0.5)

        # ---------------- 6. sigmoid ------------------------------------------
        self.play(FadeIn(ax.get_axes()), run_time=0.5)
        self.play(ShowCreation(graph), run_time=1.4)
        self.add(tip)
        self.play(
            tracker.animate.set_value(0.6),
            run_time=1.8,
            rate_func=smooth,
        )
        self.play(FadeIn(point_label, shift=0.1 * RIGHT), run_time=0.5)
        self.wait(0.6)
