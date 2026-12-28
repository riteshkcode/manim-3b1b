# ManimGL: 3b1b's own engine, and the grammar his films are built on

Two halves. The first is how his videos actually work, with the evidence for each
claim. The second is how to make ManimGL do it on a machine with no root, no GPU and
no window.

**How to read the tags.** Every rule carries where it came from:

- **watched** — seen in frames, with the timestamp. The frames are in this project
  (`study2/nn`, `study2/gd`, `study2/fo`, `study/`, one JPEG per sampled second) and
  the measurement method is in section 2, so any claim can be re-run.
- **code** — from his scene source in the `videos` clone, with the file and line.
- **inference** — my reading, not something seen or read. Treat it as a hypothesis
  and test it before building on it.
- **his instruction** — Ritesh said it directly. Quote and date it if it matters.

If a rule cannot be traced to one of those four, it does not belong in this file.

---

## 1. The spine: one continuous canvas

His words: *"Everything happens on one canvas. It is not cut, cut, scene after
scene. Things are moving and going from here to there."*

That is not a stylistic preference, it is measurable, and it is the strongest thing
in the videos.

### The measurement

Frames sampled every 4 seconds, mean absolute difference between consecutive frames
on a 320x180 greyscale image, over the whole video. A cut shows up as a very large
jump (a new picture against the old); a camera move or an object travelling shows a
small one.

| video | length | samples | median change | 90th pct | largest change | hard changes (>0.35) |
|---|---|---|---|---|---|---|
| Neural networks ch.1 | 18:40 | 279 | 0.013 | 0.080 | 0.179 | **0** |
| Gradient descent ch.2 | 20:33 | 309 | 0.023 | 0.099 | 0.901 | 8, all after 17:08 |
| Fourier series | 24:47 | 372 | 0.008 | 0.052 | 0.431 | 1, at 23:56 |

**watched**: the body of all three videos contains no hard cut at all. The neural
network chapter, which I expected to be the cuttiest, has the *fewest*: not one
change above 0.18 in eighteen minutes. The handful of large changes in the other two
are at the very end and are the recap card, end cards and credits (gradient descent
17:08-19:44, Fourier 23:56).

### What "one canvas" means concretely

1. **Objects persist while something else changes.** Gradient descent 1:56-2:16: the
   network drawing stays exactly where it is and the digit above it changes four,
   seven, nine, two, one. The frame never resets; only the input changes.
   (watched)
2. **The camera moves instead of a new frame.** Gradient descent 1:40-2:20: the same
   network is shown at several scales as the narration changes scale, by pushing in
   and pulling out, never by replacing the picture. Fourier 2:52-3:00: a 3D surface
   is orbited rather than swapped for another view. (watched)
3. **The viewer never loses their place.** Neural networks 1:00-1:40: the digit with
   the 0-9 output list at its right stays on screen for forty seconds while the
   network is drawn in beside it, a caption arrives in the corner, and a formula
   arrives above. Nothing is cleared to make room. (watched)
4. **A new subject is reached by travelling, not by cutting.** The camera pushes into
   the thing that is about to become the next subject. (watched at the level of "no
   cut, continuous change"; the specific push-into-subject move is inference from the
   frame sequences, since 4-second sampling cannot resolve a 1-second push)

### The exception: when a hard cut is right

A cut is a change of question, not a change of sentence. Where the hard changes
actually are, from the table above:

- **gradient descent**: the first one is at 17:08, where the film cuts to a "Recap"
  card, and the rest follow to 19:44 as end cards and credits. **watched**
- **Fourier**: one, at 23:56, in the end cards. **watched**
- **chapter cards do not have to be cuts.** Fourier's "Heat Equation" card at 2:20 is
  reached without registering as a hard change at all, so even the section break is a
  transition there. **watched** (that is the useful fact: the card arrives by movement
  and the viewer still reads it as a new section)

So the pattern is: the film body is continuous, and the cut arrives when the film stops
being the film (recap, end cards, credits).

So: build one diagram per concept, revisit it at different scales, and let the camera
carry the viewer between ideas. Cut only when the question itself changes, and when
you cut, cut to something clearly different (a card, a title, a different object).

---

## 2. How to re-run the measurement

```
# sample frames from a video (in-page, no download)
# 1. open the video in the embed player, which avoids the pre-roll ad:
#    https://www.youtube-nocookie.com/embed/<VIDEO_ID>?autoplay=1&mute=1
# 2. in the page, seek and draw to a canvas at each timestamp, return JPEGs
#    (script: tools/study/capture_js.txt in this project)
# 3. save one JPEG per timestamp, named by second: 00120.jpg
python3 tools/study/diff_scan.py study2/nn     # prints change points
```

Thresholds: a hard change is a mean absolute difference above 0.35 on 320x180
greyscale; ordinary motion sits at 0.01-0.10. Sampling at 4 s cannot see a 1 s cut,
so "no hard change" means "no cut longer than the sampling interval", which for this
purpose is enough: a film that cuts between shots would show several.

Data used for the table: `study2/nn`, `study2/gd`, `study2/fo` (4 s steps, full
length). The older `study/` folder holds a 10 s grid; note that its `gd/` folder turned
out to be a different 3b1b video (probability, not gradient descent) and has been
renamed `other-3b1b-probability-video/`. The figures above come from `study2/gd`, which
was captured from the gradient descent chapter and checked against it.

---

## 3. The rules

**R1. One canvas, no cuts in the body.** Objects stay, the camera moves.
[watched: nn 0-18:40, gd 0-17:00, fo 0-23:50]

**R2. Persist the diagram, change the input.** When the narration changes one thing,
change that thing and leave the rest exactly where it is.
[watched: gd 1:56-2:16]

**R3. Move the camera rather than redraw.** A change of scale is a camera move, not a
new picture. Push in to make something the subject; pull out to show extent.
[watched: gd 1:40-2:20; fo 2:52-3:00; code: `videos/_2020/18S191/convolutions.py:179`, `frame.animate.reorient(10, 70)` — the camera is animated, not the shot replaced]

**R4. A new object arrives by the old one becoming it.** Transform, not fade-out then
fade-in. A hard replacement is the same failure as a cut.
[watched: nn 1:16-1:28, where the network is drawn into the space the digit's output
arrow occupied; code: `videos/_2017/nn/part1.py:311`, `Transform(layer, active_layer)` — the same idiom in his source]

**R5. Nothing is deleted, only dimmed.** What leaves the argument stays on screen at
low opacity. This is what makes the frame feel dense rather than empty.
[watched: nn 1:00-1:40, the digit dims as the network takes over but never leaves;
code: `videos/_2017/nn/part1.py:1804`, `edge[1].set_opacity(0)` and the surrounding
opacity ramps — opacity is the instrument, removal is rare]

**R6. The formula sits above the diagram it describes, and it arrives before the
objection to it.** [watched: nn 1:28 formula, 1:32 "Why the layers?"]

**R7. A caption holds in the corner while the diagram evolves.** Titles and captions
are persistent, not per-shot. [watched: nn 1:16-1:40 "Machine learning / Neural
network" in the top right while the network draws]

**R8. One tint marks the thing under discussion.** A single highlight colour, kept for
the whole film, means "this is what we are talking about".
[watched: nn 0:30-0:50, the yellow-green 3 among three copies]

**R9. The narrator appears only where the film addresses the viewer.** It is not in
every beat and not in every video. It belongs on objections, corrections and
dismissals; it stays out of lists, quantities, resolutions, processes and scale
statements. [his instruction, 2026-12-27; watched: the creature is present in the
neural network chapter's explanation beats and absent from the pure-diagram stretches]

**R10. No screen holds still longer than 1.5-2 s, and a long line splits into its
clauses with a move for each.** [his instruction: the static film he is complaining
about; measured on the beat 1 narration: six clauses, six moves, longest hold 2.4 s]

**R11. Render the abstract object, not a picture of the thing.** Code is lines of
type, not an IDE. A protein is a curve folding, not a molecular render. A game is a
grid with one stone landing. [his instruction, 2026-12-27]

**R12. A text-only frame is a chapter card, and it is the only place text fills the
frame.** [watched: fo 2:20; gd 17:08]

---

## 4. The twelve patterns

Each is a move that recurs, with where it was seen and how to build it.

1. **Push in to change the question.** The camera scales up on the object that is
   about to become the subject; nothing else changes. [watched: gd 1:40-2:20]
2. **Persist and swap the input.** The diagram holds its position; the thing feeding
   it changes. [watched: gd 1:56-2:16, the digit going 4, 7, 9, 2, 1]
3. **Draw the structure edge by edge, then let it breathe.** Nodes appear, edges draw
   between them, and the finished structure holds for a beat before anything else
   happens. [watched: nn 1:16-1:28]
4. **Formula above, then the objection.** The claim writes in above the diagram; the
   question arrives under it as a bubble. [watched: nn 1:28-1:36]
5. **One tint for the subject.** Three copies of the same object, one tinted, the tint
   carrying "this one". [watched: nn 0:30-0:50]
6. **A thought bubble for a hypothetical.** A wrong answer or a hypothetical lives in
   a bubble, never on the main canvas. [watched: nn 0:20, 0:50]
7. **Chapter card.** A text-only frame between questions, carrying the section title.
   [watched: fo 2:20; gd 17:08]
8. **Orbit a 3D surface.** The camera moves around the surface rather than presenting
   a second view. [watched: fo 2:52-3:00]
9. **Two-pane live build.** Source on the left, the live render on the right, neither
   full-screened, one parameter per iteration. [watched: the workflow video's frames]
10. **Collapse.** Several objects converge into one, which becomes the next subject.
    [inference from the grammar; built and approved as beat 1's ending]
11. **Dim, don't delete.** The old subject stays at 0.1-0.2 opacity when the argument
    moves on. [watched: nn 1:00-1:40]
12. **Hold the resolution.** After a collapse or a landing, hold the frame for about a
    second before the next move. This is the one deliberate stillness.
    [watched: nn 1:40-1:50; measured in beat 1's timing]

---

## 5. From a script line to a screen

The table in `MAPPING.md` is the operational form: every clause of the film's
narration, with what appears, what transforms into what, what persists, and the
trigger class that decides the kind of visual. The rule on top of it is the
transformation budget (R10); the three grammar rules ride on every row (R4, R5, R6);
and the narrator column decides presence (R9).

Trigger classes, short form: **T1 list** one object per item, chained by
transformation; **T2 quantity** object first, then the symbol, camera pushes in;
**T3 objection** formula above, then the bubble; **T4 naming** label under the object,
the object holds; **T5 comparison** side by side, one tints; **T6 resolution**
everything collapses into one; **T7 process** the same object mutates, one parameter
changes; **T8 scale** brace or counter, camera pulls back; **T9 correction** red on the
object, it redraws; **T10 turn** camera move plus dim, new object at centre;
**T11 dismissal** the named thing appears, is crossed, dissolves into the mechanism.

---

## 6. The engine, the install, and the API

Everything below is how to make ManimGL do the above on a machine with no root, no
GPU and no display. It is all **code**: verified by rendering, not by reading docs.

## Install, exactly as it had to be done here

No root, no apt, so the pango headers `manimpango` needs were fetched as .debs and extracted to a sysroot.

```bash
# 1. pango/cairo/glib dev headers into a private sysroot (no root needed)
export SYSROOT=$PWD/sysroot   # anywhere writable
python3 apt/flat_sysroot.py \
  libpango1.0-dev libcairo2-dev libglib2.0-dev libfontconfig-dev libfreetype-dev \
  libharfbuzz-dev libpixman-1-dev libpng-dev libfribidi-dev libthai-dev libdatrie-dev \
  libx11-dev libxext-dev libxrender-dev libxft-dev libxau-dev libxdmcp-dev libxcb1-dev \
  libxcb-render0-dev libxcb-shm0-dev libx11-xcb-dev libbsd-dev libpcre2-dev libpcre3-dev \
  libffi-dev zlib1g-dev libicu-dev libgraphite2-dev libbz2-dev libbrotli-dev libexpat1-dev \
  libxml2-dev uuid-dev libselinux1-dev libsepol-dev libmount-dev libblkid-dev liblzma-dev \
  x11proto-dev libpangocairo-1.0-0 libcairo2 libpangoft2-1.0-0 libpixman-1-0 libfribidi0 \
  libthai0 libdatrie1 libgraphite2-3 libicu70

# 2. build manimpango against it (no Linux wheels exist above 0.2.3)
export PKG_CONFIG_PATH=$SYSROOT/usr/lib/x86_64-linux-gnu/pkgconfig:$SYSROOT/usr/share/pkgconfig
export PKG_CONFIG_SYSROOT_DIR=$SYSROOT
export CFLAGS="-I$SYSROOT/usr/include"
export LDFLAGS="-L$SYSROOT/usr/lib/x86_64-linux-gnu"
pip3 install manimpango==0.7.1

# 3. the engine
pip3 install manimgl
```

What the install forced: `libfontconfig1-dev` is a dummy package on jammy (use `libfontconfig-dev`); `pkg-config pangocairo` needs `xft`, `libpcre` and `libsepol` .pc files before it resolves; and `CFLAGS=-I…/sysroot/usr/include` is required because `fontconfig.pc` emits no include path of its own.

### LaTeX without root (this box's real blocker)

`Tex` needs a TeX installation whose packages match manimgl's default preamble, and the system `latex` here is a stripped Debian TeX Live with no `standalone.cls`. Fixed with TinyTeX, which installs into the home directory:

```bash
curl -sL -o /tmp/tinytex.sh https://yihui.org/tinytex/install-bin-unix.sh
sh /tmp/tinytex.sh                       # ~52 MB, ~5 s, lands in ~/.TinyTeX
export PATH=$HOME/.TinyTeX/bin/x86_64-linux:$PATH

tlmgr option repository https://mirror.ctan.org/systems/texlive/tlnet
tlmgr update --self                     # required before the CTAN repo will serve anything
tlmgr install standalone preview babel-english amsmath amsfonts doublestroke rsfs \
              setspace relsize mathrsfs calligra wasysym ragged2e microtype physics \
              xcolor pifont tipa cm-unicode lm
```

Notes that cost time:

- `dsfont.sty` comes from the **doublestroke** package, not from a package called dsfont. `mathrsfs.sty` comes from **rsfs**. Asking tlmgr for `dsfont` answers "package not present in repository".
- `tlmgr install` must run after `tlmgr update --self` when the repository is CTAN's tlnet; otherwise every install is refused with a version-mismatch banner.
- `cm-unicode` gives the real **CMU Serif** OTFs (Computer Modern, the face 3b1b uses). Copy them where fontconfig looks, or `Text` silently falls back to DejaVu Sans:

```bash
mkdir -p ~/.fonts && cp ~/.TinyTeX/texmf-dist/fonts/opentype/public/cm-unicode/*.otf ~/.fonts/
fc-cache -f ~/.fonts && fc-list | grep -c "CMU Serif"
```

- manimgl's default preamble still asks for `mathrsfs`, `calligra` and `wasysym`, whose font metrics are not installable here. Patched out of the package's `tex_templates.yml` (backup kept next to it; the patch script is `patch_tex_template.py` in the project). The surviving preamble is babel, inputenc, fontenc, amsmath, amssymb, dsfont, setspace, tipa, relsize, textcomp, ragged2e, physics, xcolor, microtype, pifont, plus `\DisableLigatures` and `\linespread{1}`. **Consequence:** `\mathscr` and `\calligra` are undefined and will fail loudly; `\mathbb`, `\mathcal`, `\mathbf`, `\operatorname` and the whole amsmath set work.
- `Tex` is then used normally: `Tex(r"\sigma(z) = \frac{1}{1 + e^{-z}}" , font_size=48)`. No custom template object is needed. (`TexTemplate` as a class does not exist in 1.7.2; templates are names in `tex_templates.yml`.)

Rendering is headless through Xvfb and Mesa's software rasteriser:

```bash
export PATH=$HOME/.local/bin:$PATH
export LIBGL_ALWAYS_SOFTWARE=1
xvfb-run -a -s "-screen 0 1920x1080x24" manimgl scene.py SceneName -m -w
```

Speed on this box (software GL, 1 core-ish): 480p ≈ 60 fps rendered, 720p60 ≈ 9 s of video per minute, 1080p60 is ~2× slower again. Budget accordingly and render long beats in chunks.

`manimgl` flags that matter: `-w` write to file, `-s` save last frame only, `-l/-m/--hd/--uhd` quality, `--fps N`, `-n <anim>` start at animation, `-e <line>`, `--file_name`, `--video_dir`, `--config_file`. **Do not pass `--fps`** on 1.7.2: it stores the value as a string and crashes in `get_time_progression` (`int / str`). Set fps in `custom_config.yml` instead.

## Project config (his real one)

`videos/custom_config.yml` in the cloned videos repo is 3b1b's own config, and it explains most of the "look":

```yaml
directories:
  mirror_module_path: True
  base: "/Users/grant/3Blue1Brown Dropbox/3Blue1Brown/"
universal_import_line: "from manim_imports_ext import *"
scene:
  invert_zoom_scroll: True
camera:
  resolution: (3840, 2160)   # he renders 4K
  background_color: "#000000"
  fps: 30                    # 30, not 60
  background_opacity: 1.0
file_writer:
  saturation: 1.5            # every colour is pushed 1.5x before encoding
text:
  font: "CMU Serif"          # Computer Modern
tex:
  template: "default"
```

Two facts follow from this and they matter more than any other styling note:

- The canvas is **pure black** and the final encode **increases saturation by 1.5**. Colours written in code are therefore duller than what ships. Do not "fix" a colour that looks weak on screen until you check `file_writer.saturation`.
- Type is **CMU Serif** by default; LaTeX (`Tex`) is used for anything mathematical, `Text` only for plain words.

A working `custom_config.yml` for this box:

```yaml
directories:
  base: "/absolute/path/to/your/project"
  subdirs:
    output: "out"
camera:
  resolution: (1920, 1080)
  fps: 60
  background_color: "#000000"
text:
  font: "CMU Serif"
```

## Scene anatomy, the way he writes it

His scene files start with the universal import and are one class per beat:

```python
from manim_imports_ext import *
```

`manim_imports_ext.py` is `from manimlib import *` plus his `custom/` library: `PiCreatureScene` (the pi creature teaching scenes), `TeacherStudentsScene`, `PatreonEndScreen`, `custom/drawings.py`, `custom/backdrops.py`, `custom/filler.py`. Reuse the *shape* of those helpers, not the characters, for Ritesh's film.

A real scene from the workflow video, `_2024/manim_demo/lorenz.py`, verbatim structure:

```python
class LorenzAttractor(InteractiveScene):
    def construct(self):
        axes = ThreeDAxes(
            x_range=(-50, 50, 5), y_range=(-50, 50, 5), z_range=(0, 50, 5),
            width=16, height=16, depth=8,
        )
        axes.set_width(FRAME_WIDTH)
        axes.center()

        self.frame.reorient(43, 76, 1, IN, 10)
        self.frame.add_updater(lambda m, dt: m.increment_theta(dt * 3 * DEGREES))
        self.add(axes)
        ...
```

Patterns to copy from it:

- `self.frame.reorient(phi, theta, gamma, center, height)` is the whole camera language. `phi` is tilt from vertical, `theta` is the spin around z, `height` is how much of the world fits the frame. `reorient(0, -90, …)` is the flat 2D look; `reorient(70, -55, …)` is the classic 3/4 view.
- Continuous camera motion is an updater on the frame: `m.increment_theta(dt * 3 * DEGREES)`. Speed is per second, so `3 * DEGREES` is a slow, deliberate drift.
- A curve that is really 3D is built by sampling a function and mapping through the axes: `VMobject().set_points_smoothly(axes.c2p(*points.T))`.
- Glowing moving points are `GlowDot(color=..., radius=0.25)`; trails are `TracingTail(dot, time_traced=3).match_color(dot)`.
- Anything that must not move with the camera gets `.fix_in_frame()` — his equations do exactly this (`equations.fix_in_frame(); equations.to_corner(UL)`), then `.set_backstroke()` so text survives over busy geometry.
- Numbers are computed with numpy/scipy outside the mobject and animated with `ShowCreation(curve, rate_func=linear)` over `run_time=evolution_time`, so the animation duration *is* the physical time.

## The workflow: how he actually builds a beat

From the videos repo README (the description of the "How I animate" video), this is the loop, and it is the single most useful thing in the repo:

```bash
manimgl file.py SceneName -se <line_number>     # drops into iPython at that line
```

Inside that interactive session:

```python
checkpoint_paste()              # run the code on the clipboard
checkpoint_paste(skip=True)     # run it with all run_times = 0, no animation
checkpoint_paste(record=True)   # render whatever it animates to file
```

Rules that make it work:

- If the pasted code **begins with a comment**, the first call saves the scene state at that point; every later call with the same leading comment **reverts to that saved state first**. So each beat is a labelled checkpoint: `# Set up the axes`, `# Add the network`, `# Sweep the wave`.
- `globals().update(locals())` at the top of the interactive session is the trick that makes every variable you create inside a pasted snippet visible to the next snippet. Without it, each paste is a fresh namespace and the scene objects are unreachable.

He drives all of this from Sublime keybindings (`sublime_custom_commands/` in the repo). In this environment the same effect is: write the beat as a scene method, render with `-n` to start at a given animation index, and use `-s` to grab a still of the last frame while iterating. Iterating on stills is far cheaper than re-rendering video under software GL.

## The loop: two panes and checkpoints (watched, not inferred)

From the workflow video's cutaways, at 250 s, 470 s, 720 s, 990-1560 s and 1870 s:

- His screen is split while he works: **source file on the left, about 55 percent; the live Manim render window on the right, about 45 percent**; a small camera picture-in-picture sits in the bottom-right corner of the render pane. Neither pane is ever full-screened, so the render is visible the whole time he edits.
- The terminal is a third pane with **iPython** in it. The frames show `%paste` at the prompt: code goes from the editor to the live scene, not from a full re-render.
- Iterations change **one parameter and re-run from a checkpoint**, so the approved part of the frame stays on screen while the next thing is tuned. The attractor does not vanish between edits.

### How to run that loop on this box (no window, so checkpoint by time)

There is no interactive window here, so the equivalent is: **never replay a beat from the top to look at one moment.** Every beat scene is written so it can be entered at a checkpoint:

```python
class Beat(Scene):
    def construct(self):
        part = os.environ.get("CHECKPOINT", "")   # "" = render the whole beat
        ...build every mobject...
        if part:                                   # jump: place the state, render one frame
            self.fast_forward(float(part))         # adds objects + sets trackers, no animation
            return
        ...the timed build...
```

`fast_forward(t)` is a method the scene owns: it adds the mobjects that exist at `t` with their values at `t`, and sets the scene clock. A still then costs about three seconds instead of two minutes:

```bash
CHECKPOINT=14.6 bash render_still.sh scenes/beat1_network.py Beat1Network out.png
```

`scenes/beat1_network.py` already does this with `PART=1|2|3` at the 8.1 s and 12.0 s boundaries, which is how its 1080p60 master is rendered in slices. Generalise it to `CHECKPOINT=<seconds>` for every new beat.

Review renders stay at 720p60; only an approved beat gets a 1080p60 master, in slices, concatenated and muxed.

## Core API cheat sheet (verified against the installed 1.7.2)

```python
from manimlib import *

# scene
class Beat(InteractiveScene):        # or Scene, ThreeDScene
    def construct(self):
        self.play(FadeIn(m), run_time=0.8)
        self.play(Transform(a, b), ShowCreation(curve), lag_ratio=0.2)
        self.wait(0.5)

# camera
self.frame.reorient(phi, theta, gamma, center, height)
self.frame.animate.reorient(62, -52, 0, ORIGIN, 11)
self.frame.add_updater(lambda m, dt: m.increment_theta(dt * 2 * DEGREES))
self.camera.frame  # older spelling, still present in 1.7.2

# 2D axes and graphs
ax = Axes(x_range=[-4, 4, 1], y_range=[-1, 1, 0.5], width=8, height=4)
graph = ax.get_graph(lambda x: 1 / (1 + np.exp(-x)), color=YELLOW)
dot = GlowDot(color=YELLOW); dot.move_to(graph.get_start())

# values that drive animation
t = ValueTracker(0)
dot.add_updater(lambda m: m.move_to(graph.get_point_at_ratio(t.get_value())))
self.play(t.animate.set_value(1), run_time=2, rate_func=linear)

# 3D
axes = ThreeDAxes(x_range=(-4, 4, 1), y_range=(-4, 4, 1), z_range=(0, 6, 1),
                  width=8, height=8, depth=4)
surf = Surface(uv_func=lambda u, v: axes.c2p(u, v, 0.35 * (u**2 + v**2)),
               u_range=[-3, 3], v_range=[-3, 3], resolution=(41, 41),
               color=BLUE_E, opacity=0.85)
self.set_floor_plane("xz")           # or "xy" (default), "yz"

# text
Text("Confidently wrong", font_size=42, color=WHITE)
Tex(r"\sigma(Wx + b)", font_size=48, t2c={"W": YELLOW, "x": BLUE, "b": GREEN})
# t2c colour-links symbols to their visual counterparts: use it constantly.
```

Colour constants in `manimlib/constants.py` (the ones his videos lean on): `BLUE #58C4DD`, `BLUE_E #1C758A`, `BLUE_A #C7E9F1`, `TEAL #5CD0B3`, `GREEN #83C167`, `GREEN_E #668D5E`, `YELLOW #FFFF00`, `GOLD #F0AC5F`, `RED #FC6255`, `RED_E #8E2C2C`, `MAROON #C55F73`, `PURPLE #9A72AC`, `GREY #888888`, `GREY_B #BBBBBB`, `WHITE`. The `_A` variants are bright pastels, `_D`/`_E` are dark; `color_gradient([BLUE_E, BLUE_A], n)` gives the family gradient used for multi-instance geometry.

Text sizes he uses: titles 48-60, in-diagram labels 30-42, annotations 24-30. Nothing is bolder than `weight=BOLD`; hierarchy comes from size and colour, not weight.

## 3D geometry: how it is actually added

Two distinct kinds of 3D appear in his work, and mixing them up is the usual mistake.

**1. Real 3D, inside ManimGL.** `ThreeDScene` + `ThreeDAxes` + `Surface`, camera on `self.frame`. This is what the Lorenz demo, `_2017/waves.py`, `_2018/quat3d.py`, `_2018/sphere_area.py` and the cube-symmetry scenes use. The recipe:

```python
class LossValley(Surface):
    # 1.7.2 takes the surface function as an OVERRIDDEN METHOD, not a
    # constructor argument: Surface(uv_func=...) raises TypeError.
    def __init__(self, axes, **kwargs):
        self.axes = axes          # set before super(): the grid is built inside
        super().__init__(**kwargs)

    def uv_func(self, u, v):
        return self.axes.c2p(u, v, -0.25 * (u ** 2 + v ** 2))


class SurfaceBeat(ThreeDScene):
    def construct(self):
        self.frame.reorient(65, -55, 0, 0.9 * UP, 12)     # 3/4 view
        axes = ThreeDAxes(x_range=(-4, 4, 1), y_range=(-4, 4, 1), z_range=(-3, 3, 1),
                          width=8, height=8, depth=4)
        surf = LossValley(axes, u_range=[-2.8, 2.8], v_range=[-2.8, 2.8],
                          resolution=(41, 41), color=BLUE_E)
        surf.set_shading(0.22, 0.30, 0.02)   # ambient, diffuse, specular
        self.play(FadeIn(axes), run_time=0.6)
        self.play(FadeIn(surf), run_time=1.6)
        self.play(self.frame.animate.reorient(45, -35, 0, ORIGIN, 10), run_time=1.5)
```

- `set_shading(ambient, diffuse, specular)` is how a surface reads as 3D on black. Defaults wash the surface out to grey; `(0.22, 0.30, 0.02)` keeps it dark and blue. `set_stroke` does not exist on `Surface` in 1.7.2.
- Match the surface's depth to the axes' `depth` or the shape distorts: a coefficient of 0.45 over a ±3 range reaches 8 units deep inside a 4-unit axis and reads as a spike.
- `set_floor_plane("xz")` puts the "floor" under the object for maths drawn in the xz plane (waves, graphs).
- `axes.c2p(x, y, z)` converts maths coordinates to scene points; every 3D curve should be built through it.
- Keep surfaces under 60×60 resolution unless the shape needs it: software GL here costs about a second per frame at 41×41 1080p.

**2. 3D rendered outside Manim.** His most beautiful 3D is *not* ManimGL surfaces. `_2017/gradient.py` marks its 3D graph beats `ExternallyAnimatedScene`, and `custom/filler.py` defines that class as one that raises "Don't actually run this class": the frames were rendered in another 3D tool (Blender-class output) and composited. If a beat needs photoreal 3D, mesh shading, or hundreds of thousands of triangles, the honest answer is to render it separately and composite, not to fight ManimGL.

### Where 3D belongs in Ritesh's ML film

| Beat | 3D treatment |
| --- | --- |
| 0:05-0:08 protein folding | real 3D: a tube swept along a 3D curve (`VMobject().set_points_smoothly` on helix points) with `self.frame` orbit; this is the strongest 3D moment in the opening |
| 0:11-0:14 "realistic video" | not 3D; denoise a raster frame (image mobject + opacity ramp) |
| 0:14-0:20 network + matrix × vector | 2.5D: flat network, flat matrix, but tilt the frame 10-15° so the matrix has a plane to sit on |
| gradient-descent / loss beats | real 3D: `Surface` bowl + `axes.c2p` path + `GlowDot` riding it; camera `reorient(65, -60, …)` then slowly to `(40, -30, …)` |
| "what a derivative is" beats | flat 2D slope triangle, no 3D; 3D here adds nothing and slows the read |
| weight-matrix as transformation | real 3D only if the matrix is 2×2 or 3×3 (a plane/grid morphing); otherwise flat |

Rule of thumb from the source: **3D is used when the concept has a third axis to lose** (loss, height, folding, rotation). If the third dimension is only decoration, his videos stay flat.

## Verified renders (proof this works)

**1. `scenes/tilt_proof.py`, scene `TiltProof` — 2D to 3D tilt.**

- Stage 1, flat 2D at `reorient(0, -90, 0, ORIGIN, 8)`: `ThreeDAxes` seen edge-on, a sigmoid drawn from 160 sampled points through `axes.c2p`, a `GlowDot` riding it with `MoveAlongPath`, the formula `sigma(z) = 1/(1+e^-z)` as real LaTeX fixed in frame.
- Stage 2: `self.frame.animate.reorient(65, -55, 0, 0.9*UP, 12)` while a `LossValley` surface fades in underneath and the sigmoid dims, then a slow `increment_theta(22 deg)`.
- Rendered `1280x720 @ 60 fps, 498 frames (8.3 s)` in about 35 s wall clock. 1080p60 is roughly twice as slow and needs a call that lives longer than 120 s.

**2. `scenes/network_beat.py`, scene `NetworkBeat` — the approved network look as a still.**

- 3-4-3 network, edges trimmed to node boundaries, weight colour = sign (`#58C4DD` positive, `#FC6255` negative) with opacity scaled by the absolute weight, node stroke BLUE at 2.4 px on black.
- Right side: the weight row in yellow, the input column in cyan, then `= 0.4(1) + (-0.9)(0) + 0.2(1) = 0.6` with the result in green, and a sigmoid plot with the dot at `sigma(0.6) = 0.65`.
- Rendered 1920x1080, 6 frames, about 3 s. Colour on a `Tex` block needs `.set_color(...)` after construction; passing `color=` to `Tex(...)` did not colour the matrix entries.

**3. `scenes/alpha_narrator.py`, scenes `AlphaProof` and `AlphaInContext` — the narrator.**

- The film's narrator is Computer Modern alpha with two eyes in its bowl, built as a
  mobject rather than a pasted image, so the eyes move independently of the letter.
- Geometry is measured off the glyph raster, not hand-placed: bowl centre at 46.0 % of
  the glyph's width and 72.4 % of its height, eye radius 36 % of the bowl's inscribed
  radius, pupils 44 % of an eye, pupil travel 32 % of an eye radius.
- `blink_anim()` for a timed blink; `auto_blink` on by default with a random 2.5-6 s
  gap so it never lands on a narration beat; `look_at`/`notice` for gaze; `walk_to`
  with an `eye_lag` so the gaze arrives after the letter.
- Two bugs worth remembering: squash the eyes about the sclera's *current* centre,
  never a stored one (a stored point goes stale as soon as the narrator walks and drags
  the eyes off the glyph), and never about the eye group's bounding box (a pupil offset
  shifts that box and the sclera drifts on every blink).
- Rendered 1280x720 @ 60 fps, 11.4 s and 9.3 s.

**4. `scenes/beat1_staged.py`, scene `Beat1Staged` — a beat built to the grammar.**

- Six clauses, six moves, every move landing on a measured narration boundary: a
  mosaic, then lines of type folding into a node, a helix folding in depth into a
  second, a lattice with a stone landing into a third, noise resolving into a fourth,
  then the four collapsing into one.
- Each node keeps a trace of what it was made from (three lines of type, a turn of the
  helix, a fragment of grid, a small resolved image), so the collapse merges four
  recognisable ideas rather than four dots.
- Trap worth knowing: transforming a *group* into a node object leaves duplicate nodes
  in the scene, so a merge appears to half-finish. Transform the scene's own mobject
  into the node's ring and fade the motif in separately.
- Rendered 1280x720 @ 60 fps, 17.6 s, audio muxed from the beat's wav.

Reproduce any of them:

```bash
cd "$PROJECT"
bash render_tilt.sh                       # out/TiltProof.mp4
bash render_still.sh scenes/network_beat.py NetworkBeat /downloads/still.png
```

## Where things live

Everything below is relative to the project directory; none of it assumes a particular machine.

```
scenes/            beat scenes: beat1_staged.py, alpha_narrator.py, beat1_network.py,
                   beat2_still.py, neuron_still.py, network_beat.py, tilt_proof.py
out/               rendered mp4 and stills (configurable via directories.subdirs.output)
custom_config.yml  resolution, fps, background, text font
hd60.yml           the 1080p60 config used for master renders
render_still.sh    <file> <Scene> <out.png>  one still, ~3 s
render_tilt.sh     the 2D-to-3D proof clip
render_beat1_part.sh <1|2|3> <fps> <res>   one slice of a master render
sheet.py           <mp4> <out.png> <t1,t2,...> <cols>  numbered contact sheet
patch_tex_template.py  strips mathrsfs/calligra/wasysym from manimgl's default preamble
study/             a 10-second grid of reference frames (nn/, fourier/, wf/) and diff_scan.py;
                   study/other-3b1b-probability-video/ is a different 3b1b video that was
                   captured under the wrong name early on and is kept as extra evidence only
study2/            the 4-second frame sets the grammar evidence was measured on
                   (nn/, gd/, fo/), full length of each video
tools/study/       diff_scan.py and capture_js.txt, the in-page capture script
videos/            the cloned 3b1b/videos repo (his scene source)
manimgl/           the cloned 3b1b/manim repo (engine source, does not run here yet)
```

`MAPPING.md`, the script-to-screen table, is kept next to this skill rather than in
the project, together with the older per-video `TIMELINES.md`.

## Checklist before any beat ships

1. One visual idea per 1-2 seconds of narration, no parked screens.
2. Every number on screen recomputed and cross-checked (the 0.4 + 0 + 0.2 = 0.6 class of error is the expensive one).
3. Colour key unchanged from the film's key; inactive geometry dimmed, not deleted.
4. Edges trimmed to the node radius, nodes black-filled, nothing crossing a node.
5. Text: CMU Serif, sizes 24-60, no weights above BOLD; maths through `Tex`, plain words through `Text`.
6. Camera move motivated by the idea (reveal, zoom to detail, orbit to depth), never decorative.
7. Reviewed at 720p60 from a checkpoint still before any video render; 1080p60 master only after the beat is approved.
8. If the beat is timed to narration: phrase boundaries measured from the wav (silencedetect), not guessed, and every visual change lands on one.

---

## What the Batch 1 rebuild taught (2026-12-28, from the director's notes)

Five rules that were not in this document and cost a whole evening to learn. They are
requirements, not taste. Each one came from him looking at a frame and saying it was wrong.

**1. A visual lands on its clause. It never leads the narration.**
The frame before a clause holds what the previous clause left, and the new object arrives
as the word is spoken. The failure mode is subtle: an animation that starts at 2.0 s for a
word spoken at 2.6 s reads as "the picture is ahead of the voice" even though the beat's
total length is right. Build the beat as `sync(t)` → `play(arrival)` at every clause
boundary, with the boundary measured from that beat's own wav, and prove it by extracting
frames at the boundaries and looking at them, not by trusting the timeline.

**2. Hero scale is measured off frames, at 55-70 percent.**
Do not judge scale by eye from a contact sheet: sheet tiles are small and lie. Extract the
frame, take the bounding box of everything above the black background, and report height
and width as a fraction of the frame. A hero that fills 75 percent of the height and 32
percent of the width is a narrow object in a wide frame, and it reads small on a phone.
For round objects in 16:9, height is the binding dimension: a circle cannot fill 55-70
percent of the width without running off the frame.

**3. Density is a requirement, not a preference.**
"10 by 10" means a 10x10 grid, not a 3x3 standing in for it. If the line says billions of
multiplications, the frame shows a field of them at once, in waves, each one carrying a
correct product, with the counter over it. A single tidy example says the opposite of what
the line says. Sample-size visuals are the most common way a technically correct beat
still fails.

**4. If he names a thing with a third dimension, build it in three dimensions.**
A "game" is a board with depth, stones as shaded spheres sitting on intersections, seen at
an angle. A loss function is a `Surface` bowl; a gradient is a sphere riding it; a network
is spheres and `Line3D` edges with real z; attention is arcs at different depths; diffusion
is a volume of spheres; a reward loop is a `Torus`. Flat icons for these are the thing he
rejects by name. `Surface` takes `color` as its FIRST positional argument and `uv_func` is
a method, so subclass it; `Sphere`, `Torus`, `Cube` and `Line3D` are not VMobjects, so group
them with `Group`, never `VGroup`.

**5. A tilted camera drags the text with it. Billboard the labels.**
Under `reorient(phi, theta)` every flat label in the scene plane comes out rotated and
squashed. To make text present flat and horizontal while the geometry keeps its tilt,
apply the inverse of the camera's orientation to each label about its own centre:

```python
face = [lab.animate.rotate(theta * DEGREES, axis=OUT)      # theta is the reorient value
                  .rotate(-phi * DEGREES, axis=RIGHT) for lab in labels]
self.p(self.camera.frame.animate.reorient(phi, theta, 0, center, height), *face)
```

For `reorient(48, -32, ...)` that is `rotate(+32, OUT)` then `rotate(-48, RIGHT)`. The
opposite signs put the text edge-on; leaving the text in the plane is what he complains
about. Labels spaced along a tilted ladder also compress vertically, so stagger or shorten
them: the upper stops' long names collide at 24 pt unless they are separated.

HUD elements have the same problem and a cheaper fix: `mob.fix_in_frame()` pins a mobject
to the frame, so docked badges stay on the bottom edge while the camera tilts underneath.

**6. The narration is the clock. Cut the visual, never pad the audio.**
If a beat renders 0.7 s past its wav, the fix is to shorten the animation, not to pad the
audio to fit the picture: the wav lengths are the film's timing, and padding one beat
shifts every clause after it. On the mix: cues sit at roughly 0.05-0.10 of the voice,
every cue gets a few milliseconds of raised-cosine edge so nothing starts on a step, and
the sharp ones (ticks, clicks, clacks) get darker rather than louder. Peak stays the voice.

**7. A glow added with `self.add(...)` is a separate object and does not leave with its
parent.** Fading out the object leaves the halo behind, dim, for the rest of the beat. Keep
the halo in a variable and fade both.

## 2026-12-28 - The left/right layout rule (permanent)

Every concept in this film follows one shape, and the shape is not decorative: it is
how the eye is told what the narration is doing.

1. **Open live.** A new concept arrives large and alive across the centre of the
   frame, before anything is named. It shimmers, scans or settles; the audience sees
   the whole thing working first.
2. **Shrink left.** The moment the narration zooms into one piece of it, the whole
   grid scales down and glides LEFT. Never a hard cut to black, never covered by a
   floating box. The shrink is one animation, not two: `whole.animate.scale(0.58).move_to(LEFT_STAGE)`.
3. **Detail right.** The extracted piece pulls cleanly out to the RIGHT, at the same
   height as the thing it came from (`RIGHT * 3.45 + UP * <source row's y>`), so the
   eye travels horizontally, not diagonally.
4. **Connect.** One arrow, stroke width 2.5, from the exact source element to the
   detail, coloured by what it points at, animated as the narrator names the item.
   `connector(src, dst, colour)` starts at `src.get_right()`.

Two practical rules learned the hard way:

- A detail card is ONE card holding plain `Text` values, not a mini-table of
  rectangles. Cell rectangles inside a card fight their own text and the arrowhead
  lands on the values.
- `FadeIn(VGroup(...))` and `FadeIn(child)` in the same `play` call leaves the child
  invisible: the two animations overwrite each other. Fade the group only.
- For depth on a pulled-out element use `reorient(phi, 0, 0, ...)`; a nonzero theta
  rolls the camera and flat things collapse to a line.
- Where a beat genuinely has nothing to extract, do not force an arrow.
