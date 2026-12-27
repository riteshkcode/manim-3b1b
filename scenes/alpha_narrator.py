"""The film's narrator: Computer Modern alpha with two eyes in its bowl.

Built as a mobject rather than a pasted image, so the eyes are independent of the
letter: they can blink, they can look at whatever just appeared, and they can arrive
a beat after the letter has walked somewhere.

Geometry comes from the glyph itself, measured once from the 600 dpi raster of
$\\alpha$ (see alpha/make_alpha.py): the bowl's inscribed-circle centre sits at
46.0 % of the glyph width and 72.4 % of its height from the bottom, its inscribed
radius is 22.0 % of the glyph height, each eye is 40 % of that radius, the two eye
centres are 2.15 eye radii apart, and a pupil is 44 % of an eye and travels 40 % of
an eye radius.

Behaviours that matter on screen:
  * it looks at whatever just appeared, before the next line
  * it blinks on its own timer, never on the narration
  * when it walks, the eyes arrive a beat later and then re-aim

Run:  ./render_alpha_proof.sh   (or see the bottom of this file)
"""
import numpy as np

from manimlib import *

# measured from the glyph raster, all as fractions of the glyph's own size
BOWL_X = 0.4601     # of glyph width, from the left edge
BOWL_Y = 0.7238     # of glyph height, from the bottom edge
BOWL_R = 0.2203     # of glyph height
EYE_R = 0.40 * BOWL_R
EYE_GAP = 2.15 * EYE_R
PUPIL_R = 0.44 * EYE_R
GAZE = 0.40 * EYE_R


class AlphaNarrator(VGroup):
    """The narrator. One glyph, two eyes, independent motion."""

    def __init__(self, height=1.8, glyph_color=WHITE, sclera=WHITE, pupil=BLACK,
                 auto_blink=True, **kwargs):
        super().__init__(**kwargs)
        self.glyph = Tex(r"$\alpha$", height=height).set_color(glyph_color)
        gh = self.glyph.get_height()
        gw = self.glyph.get_width()
        self.eye_r = EYE_R * gh
        bowl = self.glyph.get_corner(DL) + RIGHT * (BOWL_X * gw) + UP * (BOWL_Y * gh)

        self.eyes = VGroup()
        self.eye_centres = []
        self.pupils = VGroup()
        for sign in (-1, 1):
            centre = bowl + RIGHT * sign * (EYE_GAP * gh / 2)
            white = Circle(radius=self.eye_r, fill_color=sclera, fill_opacity=1,
                           stroke_width=0)
            black = Circle(radius=PUPIL_R * gh, fill_color=pupil, fill_opacity=1,
                           stroke_width=0)
            black.move_to(centre)
            eye = VGroup(white, black).move_to(centre)
            self.eyes.add(eye)
            self.eye_centres.append(centre)
            self.pupils.add(black)

        self.add(self.glyph, self.eyes)
        self.gaze_target = None
        self._squash = 1.0
        self._blink_clock = np.random.uniform(2.0, 5.0)
        self._blink_phase = None
        if auto_blink:
            self.add_updater(self._auto_blink)

    # -- eyes ---------------------------------------------------------------

    def set_squash(self, s):
        """Squash both eyes vertically about their own centres; 1 = open."""
        if abs(s - self._squash) < 1e-3:
            return
        self._squash = s
        for eye, centre in zip(self.eyes, self.eye_centres):
            eye.set_height(2 * self.eye_r * s, about_point=centre)

    def _auto_blink(self, mob, dt):
        """Blink on its own clock, unrelated to the narration."""
        if self._blink_phase is None:
            self._blink_clock -= dt
            if self._blink_clock <= 0:
                self._blink_phase = 0.0
        else:
            self._blink_phase += dt
            p = self._blink_phase / 0.20
            if p >= 1:
                self._blink_phase = None
                self._blink_clock = np.random.uniform(2.5, 6.0)
                self.set_squash(1.0)
            else:
                self.set_squash(1.0 - 0.88 * np.sin(np.pi * p))

    def blink_anim(self, run_time=0.22):
        """A blink as a real animation, for when you want to time it yourself."""
        up = AnimationGroup(*[
            eye.animate(run_time=run_time / 2).set_height(2 * self.eye_r * 0.12,
                                                          about_point=c)
            for eye, c in zip(self.eyes, self.eye_centres)])
        down = AnimationGroup(*[
            eye.animate(run_time=run_time / 2).set_height(2 * self.eye_r,
                                                          about_point=c)
            for eye, c in zip(self.eyes, self.eye_centres)])
        return Succession(up, down)

    def gaze_offset(self, target):
        """Pupil offset for looking at a point or mobject."""
        if target is None:
            return np.zeros(3)
        point = target.get_center() if isinstance(target, Mobject) else np.array(target)
        bowl = self.get_bowl_centre()
        d = point - bowl
        d[2] = 0
        n = np.linalg.norm(d)
        if n < 1e-6:
            return np.zeros(3)
        return (d / n) * GAZE * self.glyph.get_height()

    def get_bowl_centre(self):
        gh = self.glyph.get_height()
        gw = self.glyph.get_width()
        return self.glyph.get_corner(DL) + RIGHT * (BOWL_X * gw) + UP * (BOWL_Y * gh)

    def look_at_anim(self, target, run_time=0.35):
        """Turn the gaze to a point or mobject. Also what `notice` means."""
        self.gaze_target = target
        off = self.gaze_offset(target)
        anims = []
        for pupil, centre in zip(self.pupils, self.eye_centres):
            anims.append(pupil.animate(run_time=run_time).move_to(centre + off))
        return AnimationGroup(*anims)

    def look_at(self, scene, target, run_time=0.35, **kw):
        scene.play(self.look_at_anim(target, run_time=run_time), **kw)

    # -- walking ------------------------------------------------------------

    def walk_to_anim(self, point, run_time=1.2, eye_lag=0.18, look_after=None):
        """Move the letter; the gaze arrives a beat later, then re-aims.

        `look_after` is what the eyes should end up on: a mobject, a point, or
        None to hold the current gaze direction.
        """
        target = self.get_center() + (np.array(point) - self.get_center())
        move = self.animate(run_time=run_time).move_to(target)
        settle = self.look_at_anim(look_after if look_after is not None else self.gaze_target,
                                   run_time=0.30)
        return Succession(move, Wait(eye_lag), settle)

    def walk_to(self, scene, point, **kw):
        scene.play(self.walk_to_anim(point, **kw))

    # -- a narrator beat ----------------------------------------------------

    def notice(self, scene, mobject, run_time=0.35):
        """The eyes go to what just appeared, before the next line."""
        scene.play(self.look_at_anim(mobject, run_time=run_time))


class AlphaProof(Scene):
    """Proof clip: look, self-blink, walk with the eyes lagging, look up at a formula."""

    def construct(self):
        self.camera.frame.set_height(8.0)
        narrator = AlphaNarrator(height=1.8)
        narrator.move_to(LEFT * 4.6 + DOWN * 1.6)

        self.play(FadeIn(narrator, shift=UP * 0.2), run_time=0.8)

        # something appears; the eyes go to it before anything is said
        square = Square(side_length=1.4, color=BLUE).move_to(LEFT * 0.2 + UP * 0.9)
        self.play(GrowFromCenter(square), run_time=0.6)
        narrator.notice(self, square)
        self.wait(1.6)          # long enough for the self-timer to blink

        # it walks; the eyes arrive a beat later and re-aim at the square
        narrator.walk_to(self, square.get_center() + DOWN * 2.4 + LEFT * 1.2,
                         run_time=1.4, eye_lag=0.20, look_after=square)
        self.wait(1.2)

        # a formula appears above the thing it describes; the eyes go up to it
        formula = Tex(r"a^{(1)} = \sigma(W a^{(0)} + b)").scale(0.8)
        formula.move_to(UP * 2.6)
        self.play(Write(formula), run_time=1.2)
        narrator.notice(self, formula)
        self.wait(1.8)

        # the object changes colour, and the eyes stay on it
        self.play(square.animate.set_color(YELLOW), run_time=0.8)
        self.wait(1.2)
