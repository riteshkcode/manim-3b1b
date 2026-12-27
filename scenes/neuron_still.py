"""NeuronStill: a biological neuron in the approved grammar.

Dendritic trees grow outward from the soma (that is the direction they actually
grow), a thick axon sweeps right into a fan of terminals, and one signal path is
lit from a single dendrite tip through the soma and down the axon. Everything
else is dim structure at 0.20 opacity. No labels: the narration carries the
words at this moment.

Render:  bash /workspace/proj/render_still.sh scenes/neuron_still.py NeuronStill /downloads/neuron-still.png
"""
from manimlib import *

DIM = 0.20
LIT = 1.0
BLUE_N = "#58C4DD"
GLOW = "#9FE8FF"

SOMA = LEFT * 1.5
SOMA_R = 0.72


def curve(points, color, width, opacity):
    m = VMobject().set_points_smoothly(points)
    m.set_stroke(color, width=width, opacity=opacity)
    return m


def grow(rng, start, angle, length, depth, widths, out, opacity):
    """One dendritic segment, then two shorter ones, recursively."""
    end = start + length * np.array([np.cos(angle), np.sin(angle), 0.0])
    mid = (start + end) / 2 + rng.normal(0, length * 0.07, 3)
    seg = curve([start, mid, end], BLUE_N, widths[depth], opacity)
    out.add(seg)
    if depth == 0:
        return [end]
    tips = []
    for sign in (-1, 1):
        tips += grow(rng, end, angle + sign * rng.uniform(0.30, 0.48),
                     length * rng.uniform(0.62, 0.78), depth - 1,
                     widths, out, opacity)
    return tips


class NeuronStill(Scene):
    def construct(self):
        rng = np.random.default_rng(12)
        widths = [1.5, 2.2, 3.0]        # index by depth: thin tips, thick roots

        # ---------------- soma ----------------------------------------------
        soma_fill = Circle(radius=SOMA_R, stroke_width=0)
        soma_fill.set_fill("#0A1A20", 1.0)
        soma_fill.move_to(SOMA)
        soma = Circle(radius=SOMA_R, stroke_color=BLUE_N, stroke_width=3.0)
        soma.move_to(SOMA)
        nucleus = Circle(radius=SOMA_R * 0.38, stroke_color=BLUE_N, stroke_width=2.0)
        nucleus.move_to(SOMA)

        # ---------------- dendritic trees -----------------------------------
        trees = VGroup()
        all_tips = []
        # five trees on the left half, from lower-left round to upper-left
        for base_angle in np.linspace(np.pi - 1.05, np.pi + 1.05, 9):
            start = SOMA + SOMA_R * np.array(
                [np.cos(base_angle), np.sin(base_angle), 0.0]
            )
            all_tips += grow(rng, start, base_angle, 1.35, 2, widths, trees, DIM)

        # one short tree on the upper right of the soma, for balance
        for base_angle in (0.75, 1.15):
            start = SOMA + SOMA_R * np.array(
                [np.cos(base_angle), np.sin(base_angle), 0.0]
            )
            all_tips += grow(rng, start, base_angle, 0.95, 1, widths, trees, DIM)

        # ---------------- axon ----------------------------------------------
        axon_start = SOMA + RIGHT * SOMA_R
        axon_pts = [
            axon_start,
            RIGHT * 0.1 + UP * 0.42,
            RIGHT * 1.7 + DOWN * 0.35,
            RIGHT * 3.1 + UP * 0.10,
            RIGHT * 4.3 + DOWN * 0.30,
        ]
        axon = curve(axon_pts, BLUE_N, 3.4, DIM)

        # a collateral branch off the axon, so the cell reads denser without clutter
        collateral = curve([
            RIGHT * 1.7 + DOWN * 0.35,
            RIGHT * 2.05 + UP * 0.55,
            RIGHT * 2.55 + UP * 1.05,
        ], BLUE_N, 2.0, DIM)
        collateral_twigs = VGroup()
        c_tip = RIGHT * 2.55 + UP * 1.05
        for ang in (1.05, 1.45, 1.85):
            d = np.array([np.cos(ang), np.sin(ang), 0.0]) * 0.6
            collateral_twigs.add(curve([c_tip, c_tip + d * 0.6, c_tip + d], BLUE_N, 1.2, DIM))

        terminals = VGroup()
        tip = axon_pts[-1]
        for ang in (-0.75, -0.25, 0.20, 0.65):
            d = np.array([np.cos(ang), np.sin(ang), 0.0]) * 0.95
            terminals.add(curve(
                [tip, tip + d * 0.5 + UP * 0.08, tip + d], BLUE_N, 2.2, DIM
            ))
            for ang2 in (ang - 0.35, ang + 0.35):
                d2 = np.array([np.cos(ang2), np.sin(ang2), 0.0]) * 0.5
                terminals.add(curve(
                    [tip + d, tip + d + d2 * 0.6, tip + d + d2], BLUE_N, 1.3, DIM
                ))

        # ---------------- assemble the dim world ------------------------------
        self.add(trees, axon, collateral, collateral_twigs, terminals, soma_fill, soma, nucleus)

        # ---------------- the live path ---------------------------------------
        live_tree_index = 2                       # middle tree, lit whole
        live_trees = VGroup(*trees[0:0])          # placeholder
        # rebuild the lit tree in bright stroke on top of the dim one
        lit_rng = np.random.default_rng(12)
        lit_tree = VGroup()
        for i, base_angle in enumerate(np.linspace(np.pi - 1.05, np.pi + 1.05, 9)):
            start = SOMA + SOMA_R * np.array(
                [np.cos(base_angle), np.sin(base_angle), 0.0]
            )
            collected = VGroup()
            grow(lit_rng, start, base_angle, 1.35, 2, widths, collected, LIT)
            if i == live_tree_index:
                lit_tree = collected
        lit_widths = [3.8, 3.0, 2.2]
        for i, m in enumerate(lit_tree):
            m.set_stroke(BLUE_N, width=lit_widths[i % 3], opacity=LIT)

        live_axon = curve(axon_pts, BLUE_N, 4.2, LIT)
        live_terminal = curve(
            [tip, tip + np.array([0.9, 0.30, 0]) * 0.5 + UP * 0.08,
             tip + np.array([0.9, 0.30, 0])], BLUE_N, 3.0, LIT
        )

        self.add(lit_tree, live_axon, live_terminal)
        soma.set_stroke(BLUE_N, width=3.6, opacity=1.0)
        nucleus.set_stroke(BLUE_N, width=2.4, opacity=1.0)

        # ---------------- glow -------------------------------------------------
        self.add(GlowDot(color=GLOW, radius=0.85).move_to(SOMA).set_opacity(0.35))
        self.add(GlowDot(color=BLUE, radius=0.16).move_to(SOMA))
        self.add(GlowDot(color=GLOW, radius=0.30).move_to(tip + np.array([0.9, 0.30, 0])))
        for t in (all_tips[3], all_tips[9], all_tips[15]):
            self.add(GlowDot(color=BLUE, radius=0.11).move_to(t))
        # one last pass: scale the whole cell up so it fills the frame without
        # crowding the edges, and keep it optically centred
        world = Group(*self.mobjects)
        self.clear()
        world.scale(1.18)
        world.move_to(RIGHT * 0.15)
        self.add(world)
        # one last pass: scale the whole cell up so it fills the frame without
        # crowding the edges, and keep it optically centred
        world = Group(*self.mobjects)
        self.clear()
        world.scale(1.18)
        world.move_to(RIGHT * 0.15)
        self.add(world)
        self.wait(0.1)
