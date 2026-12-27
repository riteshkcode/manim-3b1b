from manimlib import *


class Smoke(Scene):
    def construct(self):
        title = Text("ManimGL smoke test", font_size=60)
        circle = Circle(radius=1.2, color=BLUE, stroke_width=4)
        self.play(Write(title), run_time=1)
        self.play(ShowCreation(circle), run_time=1)
        self.play(FadeOut(title), circle.animate.shift(UP), run_time=0.5)
        self.wait(0.5)
