"""TiltProof: the skill's canonical 2D -> 3D test scene.

Stage 1: a flat 2D sigmoid plot, camera looking straight down the z axis.
Stage 2: the camera tilts and the loss valley underneath is revealed, so the
flat plot is understood to have been living on a plane in 3D all along.

Notes for this box:
- Maths goes through the normal `Tex`, whose default template was trimmed of
  mathrsfs / calligra / wasysym (no font metrics installed here).
- Plain text is CMU Serif, installed from the TeX cm-unicode fonts.
- The surface needs explicit shading: the default reads as flat grey.

Run (720p60):  bash /workspace/proj/render_tilt.sh
"""
from manimlib import *


class LossValley(Surface):
    """ManimGL 1.7.2 takes the surface function as an overridden method, not a
    constructor argument. Subclass it; set the axes before super().__init__
    because the point grid is built during construction."""

    def __init__(self, axes, **kwargs):
        self.axes = axes
        super().__init__(**kwargs)

    def uv_func(self, u, v):
        return self.axes.c2p(u, v, -0.25 * (u ** 2 + v ** 2))


class TiltProof(ThreeDScene):
    def construct(self):
        # ---- Stage 1: flat 2D, camera looking straight down the z axis -------
        self.frame.reorient(0, -90, 0, ORIGIN, 8)

        axes = ThreeDAxes(
            x_range=(-4, 4, 1),
            y_range=(-4, 4, 1),
            z_range=(-3, 3, 1),
            width=8,
            height=8,
            depth=4,
        )
        axes.set_stroke(opacity=0.3)

        def sigmoid(x):
            return 1.0 / (1.0 + np.exp(-2.0 * x))

        sig_points = [
            axes.c2p(x, sigmoid(x) * 2 - 1, 0)
            for x in np.linspace(-4, 4, 160)
        ]
        sig_curve = VMobject().set_points_smoothly(sig_points)
        sig_curve.set_stroke(YELLOW, 4)

        formula = Tex(r"\sigma(z) = \frac{1}{1 + e^{-z}}", font_size=48)
        formula.fix_in_frame()
        formula.to_corner(UL, buff=0.6)

        dot = GlowDot(color=YELLOW, radius=0.13)
        dot.move_to(sig_curve.get_start())

        self.play(FadeIn(formula), run_time=0.6)
        self.play(ShowCreation(sig_curve), run_time=1.5)
        self.play(MoveAlongPath(dot, sig_curve), run_time=1.5, rate_func=linear)
        self.wait(0.3)

        # ---- Stage 2: tilt into 3D ------------------------------------------
        surface = LossValley(
            axes,
            u_range=[-2.8, 2.8],
            v_range=[-2.8, 2.8],
            resolution=(41, 41),
            color=BLUE_E,
        )
        surface.set_shading(0.22, 0.30, 0.02)   # ambient, diffuse, specular

        minimum = GlowDot(color=RED, radius=0.15)
        minimum.move_to(axes.c2p(0, 0, 0))
        loss_label = Text("loss", font_size=36, color=RED, font="CMU Serif")
        loss_label.fix_in_frame()
        loss_label.to_corner(UR, buff=0.6)

        self.play(
            self.frame.animate.reorient(65, -55, 0, 0.9 * UP, 12),
            FadeIn(surface),
            FadeIn(minimum),
            FadeIn(loss_label),
            sig_curve.animate.set_stroke(width=2.2, opacity=0.55),
            run_time=2.2,
        )
        self.play(self.frame.animate.increment_theta(22 * DEGREES), run_time=1.8)
        self.wait(0.4)
