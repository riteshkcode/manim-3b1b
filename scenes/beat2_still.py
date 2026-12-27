"""Beat2Still: matrix times vector, term by term, then sigma(0.6).

The multiplication belongs to beat 2 ("just multiplying numbers together"), not
to beat 1. This is the still that waits for beat 2's narration: a 3x3 weight
matrix against a 3-vector, the first row live and every other row quiet, the
arithmetic for that row spelled out, and the sigmoid carrying the result.

Render: bash /workspace/proj/render_still.sh scenes/beat2_still.py Beat2Still /downloads/beat2-still.png
"""
from manimlib import *

YELLOW_W = "#F4D345"
BLUE_POS = "#58C4DD"
CORAL_NEG = "#FC6255"


def sigmoid(x):
    return 1.0 / (1.0 + np.exp(-x))


class Beat2Still(Scene):
    def construct(self):
        title = Tex(r"\sigma(Wx + b)", font_size=38)
        title.to_edge(UP, buff=0.55)

        # ---------------- matrix, vector, output ------------------------------
        matrix = Tex(
            r"\begin{bmatrix}"
            r"0.4 & -0.9 & 0.2 \\"
            r"0.1 & 0.7 & -0.3 \\"
            r"-0.5 & 0.2 & 0.6"
            r"\end{bmatrix}",
            font_size=44,
        )
        vector = Tex(r"\begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix}", font_size=44)
        vector.set_color(BLUE_POS)
        equals = Tex(r"=", font_size=44)
        output = Tex(r"\begin{bmatrix} 0.6 \\ -0.2 \\ 0.1 \end{bmatrix}", font_size=44)

        product = VGroup(matrix, vector, equals, output)
        product.arrange(RIGHT, buff=0.34)
        product.move_to(LEFT * 3.15 + UP * 0.55)

        # the first row is the live one; every other row stays quiet
        matrix.set_opacity(0.34)
        for s in ("0.4", "-0.9", "0.2"):
            matrix.get_part_by_tex(s).set_opacity(1.0)
            matrix.get_part_by_tex(s).set_color(YELLOW_W)
        output.set_opacity(0.34)
        output.get_part_by_tex("0.6").set_opacity(1.0)
        output.get_part_by_tex("0.6").set_color(GREEN)

        # ---------------- the arithmetic for that row -------------------------
        term1 = Tex(r"0.4(1)", font_size=32)
        term1.set_color(YELLOW_W)
        plus1 = Tex(r"+", font_size=32)
        term2 = Tex(r"(-0.9)(0)", font_size=32)
        term2.set_color(YELLOW_W)
        plus2 = Tex(r"+", font_size=32)
        term3 = Tex(r"0.2(1)", font_size=32)
        term3.set_color(YELLOW_W)
        eq = Tex(r"=", font_size=32)
        result = Tex(r"0.6", font_size=34)
        result.set_color(GREEN)

        row = VGroup(term1, plus1, term2, plus2, term3, eq, result)
        row.arrange(RIGHT, buff=0.2)
        row.next_to(product, DOWN, buff=0.75)
        row.align_to(matrix, LEFT)

        # ---------------- sigmoid ---------------------------------------------
        ax = Axes(
            x_range=[-4, 4, 1],
            y_range=[0, 1, 0.5],
            width=3.9,
            height=1.9,
            axis_config={"stroke_color": GREY_B, "stroke_width": 1.4},
        )
        graph = ax.get_graph(sigmoid, color=YELLOW_W)
        graph.set_stroke(width=2.4)
        ax.add(graph)
        plot = Group(ax)
        plot.move_to(RIGHT * 3.85 + DOWN * 0.55)

        tip = GlowDot(color=GREEN, radius=0.11)
        tip.move_to(ax.c2p(0.6, sigmoid(0.6)))
        tip_label = Tex(r"\sigma(0.6) \approx 0.65", font_size=25, color=GREEN)
        tip_label.next_to(ax.c2p(0.6, sigmoid(0.6)), RIGHT, buff=0.16)

        self.add(title, product, row, plot, tip, tip_label)
        self.wait(0.1)
