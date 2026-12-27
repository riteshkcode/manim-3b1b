# ManimGL: the grammar of 3Blue1Brown's films, measured

**The claim this whole document rests on: the body of his films has no cuts.**

Not "few cuts", not "smooth transitions" - none. Frames were sampled every 4 seconds
through the full length of three chapters and the change between consecutive frames was
measured (mean absolute difference on a 320x180 greyscale frame). A cut is a very large
jump; a camera move or an object travelling is a small one.

| video | length | samples | median change | 90th pct | largest change | hard changes (>0.35) |
|---|---|---|---|---|---|---|
| Neural networks ch.1 | 18:40 | 279 | 0.013 | 0.080 | 0.179 | **0** |
| Gradient descent ch.2 | 20:33 | 309 | 0.023 | 0.099 | 0.901 | 8, all after 17:08 |
| Fourier series | 24:47 | 372 | 0.008 | 0.052 | 0.431 | 1, at 23:56 |

The neural network chapter, the one that should be the cuttiest, has the fewest: not one
change above 0.18 in eighteen minutes. Every hard change in the other two sits at the very
end, in the recap card, end cards and credits. Even a chapter card can arrive without a
cut: Fourier's "Heat Equation" card at 2:20 does not register as a hard change at all.

That is the spine of the skill. Everything else in `SKILL.md` - the persistence rules, the
camera rules, the phrase-to-visual mapping, the engine notes - follows from it and carries
a tag saying where it came from: **watched** (a timestamp), **code** (a file and line in
his scene source), **inference** (a hypothesis, not evidence), or **his instruction**
(Ritesh said it).

## What this is

A skill document for building 3Blue1Brown-style explainer animation with ManimGL, the
engine 3b1b actually uses (not Community Edition), plus the evidence the rules were
measured on, the scene code that proves the engine works here, and the notes needed to
install the engine on a machine with no root, no GPU and no window.

Read `SKILL.md`. That is the skill. The rest of this repository is the evidence and the
working code behind it.

## What is inside

```
SKILL.md            the skill document: grammar, rules, install, API, checklist
MAPPING.md          script-to-screen table: every clause of an 11-beat script, in order,
                    with what appears, what transforms into what, what stays on screen
TIMELINES.md        the older per-video evidence tables
scenes/             the scene code that was actually rendered here:
                      tilt_proof.py      2D to 3D tilt (ThreeDAxes, sigmoid, surface, orbit)
                      network_beat.py    3-4-3 network still, weight colour, sigmoid dot
                      network_beat_anim.py / network_beat_sync.py   the same, animated
                      neuron_still.py    dense neuron still
                      beat1_network.py   the master beat, split into render parts
                      beat1_recut.py     the retimed cut
                      beat1_staged.py    a six-clause beat built to the grammar
                      beat2_still.py     matrix x vector still
                      smoke.py           install check
                    (there is no narrator: the director removed it from the film; where the
                     film addresses the viewer the screen uses type on the beat plus a
                     visual already in motion, see MAPPING.md section 16)
render/             the render scripts: still, tilt proof, beats, parts, audio mux,
                    numbered contact sheet, and the TeX-template patch
tools/study/        capture_js.txt  - the in-page frame capture script
                    diff_scan.py    - the change detector the table above came from
custom_config.yml   1280x720 @ 60, CMU Serif, black
hd60.yml            1920x1080 @ 60 for master renders
sync_config.yml     the retimed beat's config
install/            the no-root pango/cairo sysroot builder used to compile manimpango
evidence/grammar/   the measured frame grids: nn-0-110s, wf-twopane, grammar-seq
evidence/narrator/  historical: the removed narrator's glyph states and behaviour proofs
evidence/renders/   the rendered proofs: tilt proof clip, network still, neuron still,
                    beat 2 still, beat 1 sheet + clip, narrator clips, network beat + audio
study2/             the 4-second frame sets the measurement ran on (nn/, gd/, fo/),
                    961 JPEGs named by timestamp
```

## Install it as a skill

The document is the skill; the directory is shaped the way a skill directory is expected
to be - `SKILL.md` at the root, with everything it references beside it.

```bash
git clone https://github.com/riteshkcode/manim-3b1b.git   # the address of this repository
cp -r manim-3b1b /path/to/your/skills/manim-3b1b
```

`/path/to/your/skills` is wherever the agent you use reads skills from - it differs by
tool and by machine, so the repository does not assume one. What matters is that
`SKILL.md` ends up at the root of a directory called `manim-3b1b`.

Any installer that reads a `SKILL.md` with a directory around it works unchanged: the
front matter is at the top of `SKILL.md`, and every path it mentions is relative to the
repository root.

## Quick start, in the order it has to happen

1. **Install ManimGL first.** Nothing in `render/` or `scenes/` runs without it, and on a
   machine with no root it is the long part. Follow `SKILL.md` section "The engine, the
   install, and the API" - pango/cairo headers into a sysroot (`install/`), compile
   manimpango, then `pip install manimgl`. Skip this and `bash render/render_still.sh`
   fails immediately with `manimgl: command not found`, which is the expected failure, not
   a broken script.
2. **Render a still.** `bash render/render_still.sh scenes/network_beat.py NetworkBeat out/still.png`
   (needs Xvfb and `LIBGL_ALWAYS_SOFTWARE=1`; the script sets the second).
3. **Only if you want the measurement:** `pip install numpy pillow` and follow the next
   section. That path needs no engine and no video download.

**What has not been verified:** the scripts and configs here are the ones that ran on the
machine that produced `evidence/renders/`, with their absolute paths made relative. They
have not been re-run from a clean clone since - the machine was rebuilt after the study.
So treat a first render as a real test, and expect to fix a path if one is left over; the
clips in `evidence/renders/` are the output of the original run, not of a fresh clone.

## Re-run the measurement

This is the part that makes the rest checkable. No video download is needed: the frames
are captured from the embed player in a browser.

1. Open `https://www.youtube-nocookie.com/embed/<VIDEO_ID>?autoplay=1&mute=1`. The embed
   player skips the pre-roll ad that blocks the main watch page. `yt-dlp` is refused by
   YouTube from a datacentre host ("sign in to confirm you're not a bot"); the browser is
   the way in.
2. Run the script in `tools/study/capture_js.txt` in the page with `START`, `END` and
   `STEP` replaced (4-second steps for the table above, 10 for the coarse grid). It seeks,
   draws each frame to a 320x180 canvas and returns one JPEG per timestamp.
3. Save the frames as `study2/<name>/<seconds padded to 5>.jpg`, then:

```bash
pip install numpy pillow
python3 tools/study/diff_scan.py study2/nn      # prints change points and quiet stretches
```

A hard change is a mean absolute difference above 0.35 on the 320x180 greyscale frame;
ordinary motion sits at 0.01-0.10. The videos the table uses are `aircAruvnKk` (neural
networks ch.1), `j2OwxOGwadU` (gradient descent ch.2) and `r6sGWTCMz2k` (Fourier series).

## Install the engine

`SKILL.md` section "The engine, the install, and the API" is the full recipe, including
the parts that bite: no root means the pango/cairo/glib dev headers have to be unpacked
into a private sysroot (`install/`), manimpango has no Linux wheel above 0.2.3 so it has to
compile, and manimgl's default TeX preamble references three packages that a minimal TeX
install does not have (`render/patch_tex_template.py` drops them). Rendering headless
needs Xvfb and `LIBGL_ALWAYS_SOFTWARE=1`.

## What is inference rather than evidence

The document tags every claim, and these are the ones to be suspicious of:

- **The push-into-subject move** ("a new subject is reached by travelling"). The absence of
  cuts is measured; the *specific* push move is read off 4-second frames, which cannot
  resolve a one-second push. It is labelled inference in `SKILL.md`.
- **Everything tagged inference in `SKILL.md`** - the reading of why a move works, the
  taste calls, the "rule of thumb" lines - is a hypothesis with a test attached, not
  something seen in a frame.
- **The 4-second sampling itself.** "No hard change" means "no cut longer than the
  sampling interval". A film that cut between shots would still show several hard changes,
  so the conclusion holds, but a 1-second cut could hide between samples.
- **The rule set was measured on three chapters** - neural networks, gradient descent and
  Fourier series. It is a claim about those films, not about every video 3b1b has made.

## What is and is not in the repository

- **The 4-second frame sets are in `study2/`** - 961 frames, one JPEG per sample, 320x180,
  named by their timestamp in seconds (`study2/gd/01040.jpg` = 17:20). They were re-captured
  after the study machine was rebuilt, and re-running `tools/study/diff_scan.py` over them
  reproduces the table at the top of this README: `nn` matches on every figure, `gd` matches
  on the 90th percentile, the largest change and its 8 hard changes, `fo` matches on the
  median, the largest change and the single hard change at 23:56. The medians on `gd` differ
  slightly (0.019 against 0.023) because a re-captured frame lands a fraction of a second
  off; the numbers that carry the claim are reproduced.
- **The 10-second grid (`study/`) is not included.** It was the first, coarser pass; the
  4-second sets superseded it for every claim in the document, and its `gd/` folder turned
  out to be a different 3b1b video (probability, not gradient descent). It is not needed to
  check anything here.
- **`videos/` and `manimgl/`** - the clones of 3b1b's scene source and engine source that
  the document cites by file and line - are not vendored here. Clone them:

```bash
git clone --depth 1 https://github.com/3b1b/videos.git
git clone --depth 1 https://github.com/3b1b/manim.git manimgl
```

- **The scene code here is the code that ran, restored from the build log of the machine
  that rendered it** after that machine was rebuilt. It is the same text that produced the
  clips in `evidence/renders/`, not a rewrite; but it has not been re-run against a fresh
  engine install since the restore, so treat a fresh render as the first real test of it.
- **One-off diagnostic scripts** (the install probes and the dozen LaTeX-repair attempts
  from the session that built this) are not included. The conclusions they reached are in
  `SKILL.md`'s install section, which is what a reader needs.
