"""NetworkBeat: one still of the approved "network + matrix x vector + sigmoid"
look, rebuilt denser and glowing for the film.

Left: a six-layer network (4-7-8-7-5-3) that runs most of the frame height.
Edges are trimmed to node radii, dim by default, coloured by the sign of the
weight (#58C4DD positive, #FC6255 negative). One signal path through the stack
is lit and glows, so the network reads as alive rather than as a diagram.

Right: the arithmetic for one output row with the values the film must show,
0.4(1) + (-0.9)(0) + 0.2(1) = 0.6, then sigma(0.6) on a sigmoid plot.

Render a still:  bash /workspace/proj/render_still.sh
"""
from manimlib import *

BLUE_POS = "#58C4DD"
CORAL_NEG = "#FC6255"
YELLOW_W = "#F4D345"

LAYER_SIZES = [4, 7, 8, 7, 5, 3]
# One path through the stack that carries signal in this frame.
ACTIVE_PATH = [1, 3, 4, 3, 2, 0]


class NetworkBeat(Scene):
    def construct(self):
        # ---------------- geometry of the network ---------------------------
        radius = 0.10
        h_gap = 1.15          # centre-to-centre between layers
        v_gap = 0.62          # centre-to-centre between nodes in a layer

        layers = VGroup()
        for size in LAYER_SIZES:
            col = VGroup()
            for _ in range(size):
                col.add(Circle(radius=radius, stroke_color=BLUE, stroke_width=2.0))
            col.arrange(DOWN, buff=v_gap - 2 * radius)
            layers.add(col)
        layers.arrange(RIGHT, buff=h_gap - 2 * radius)

        active_nodes = [layers[i][idx] for i, idx in enumerate(ACTIVE_PATH)]

        # ---------------- edges ---------------------------------------------
        rng = np.random.default_rng(11)
        quiet, lit = VGroup(), VGroup()
        for li, (l1, l2) in enumerate(zip(layers[:-1], layers[1:])):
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
                    (lit if on_path else quiet).add(line)

        # ---------------- glow ----------------------------------------------
        # Every node gets a faint halo; nodes on the signal path get a bright
        # one, the same treatment the sigmoid tip uses.
        # GlowDot is an ImageMobject in 1.7.2, not a VMobject: Group, not VGroup.
        halos = Group(*[
            GlowDot(color=BLUE, radius=0.085).move_to(n.get_center())
            for layer in layers for n in layer
        ])
        active_halos = Group(*[
            GlowDot(color=BLUE_A, radius=0.30).move_to(n.get_center())
            for n in active_nodes
        ])

        network = Group(quiet, lit, halos, layers, active_halos)
        # fit inside the left half without clipping the first or last layer
        f = min(5.6 / network.get_height(), 5.8 / network.get_width())
        network.scale(f)
        network.move_to(LEFT * 4.05 + DOWN * 0.25)

        net_label = Text("the network", font_size=26, font="CMU Serif", color=GREY_B)
        net_label.next_to(network, UP, buff=0.32)

        # ---------------- arithmetic ----------------------------------------
        title = Tex(r"\sigma(Wx + b)", font_size=40)
        title.to_edge(UP, buff=0.6)

        weights = Tex(r"\begin{bmatrix} 0.4 & -0.9 & 0.2 \end{bmatrix}", font_size=40)
        weights.set_color(YELLOW_W)
        inputs = Tex(r"\begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix}", font_size=40)
        inputs.set_color(BLUE_POS)
        dot = Tex(r"\cdot", font_size=40)
        row = VGroup(weights, dot, inputs)
        row.arrange(RIGHT, buff=0.3)

        arithmetic = Tex(r"= 0.4(1) + (-0.9)(0) + 0.2(1) = 0.6", font_size=32)
        arithmetic.set_color_by_tex("0.6", GREEN)

        block = VGroup(row, arithmetic)
        block.arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        block.move_to(RIGHT * 3.6 + UP * 1.9)

        # ---------------- sigmoid plot ---------------------------------------
        ax = Axes(
            x_range=[-4, 4, 1],
            y_range=[0, 1, 0.5],
            width=4.2,
            height=2.0,
            axis_config={"stroke_color": GREY_B, "stroke_width": 1.5},
        )
        graph = ax.get_graph(lambda x: 1 / (1 + np.exp(-x)), color=YELLOW_W)
        graph.set_stroke(width=2.6)
        ax.add(graph)

        tip = GlowDot(color=GREEN, radius=0.11)
        tip.move_to(ax.c2p(0.6, 1 / (1 + np.exp(-0.6))))
        point_label = Tex(r"\sigma(0.6) \approx 0.65", font_size=26, color=GREEN)
        point_label.next_to(tip, RIGHT, buff=0.18)

        plot = Group(ax, tip, point_label)
        plot.move_to(RIGHT * 3.6 + DOWN * 1.85)

        # ---------------- assemble the still ---------------------------------
        self.add(title)
        self.add(quiet)
        self.add(halos)
        self.add(lit)
        self.add(layers)
        self.add(active_halos)
        self.add(net_label)
        self.add(block)
        self.add(plot)
        self.wait(0.1)
