# Timelines: 3b1b reference videos

Frames captured at a 10 s grid from the user's signed-in session, video canvas only.
Frame files: `/workspace/study/<video>/<seconds>.jpg`, e.g. `nn/00060.jpg` = 0:60.
Change points computed with `proj/study/diff_scan.py` (96x54 grey thumbnails, mean
absolute difference between consecutive frames).

Status: **partial**. The neural network opening (0-110 s) and the workflow video's
two-pane frames are read. The full tables for gradient descent, Fourier and the rest
of the neural network video are pending; the change-point scans are below so the
reading pass can start at the busy stretches.

---

## Neural network (aircAruvnKk), 18:40, 113 frames

Change-heavy stretches from the diff scan (top quartile): 60-160, 230-350, 380-530,
780-800, 920-1040 s. Quiet: 660-700 s.

| t | on screen | what moved | what persisted |
| --- | --- | --- | --- |
| 0 | black | nothing | black |
| 10 | 28x28 grid frames a handwritten 3; pi creature bottom left | grid draws in, then the 3 | creature |
| 20 | thought bubble "3 -> 3" + small brain drawing, "How?!" beside it | bubble puffs out, brain appears | creature, bubble |
| 30 | three copies of the 3 stacked; one tinted yellow-green | the three 3s stack up, one tints | creature |
| 40 | "=" and two 3s; creature musing | equals sign writes, 3s settle | creature |
| 50 | thought bubble holding a crossed-out 3 and 5 | bubble, then the cross | creature |
| 60 | 784-pixel grid with the 3 resolved inside; arrow into the network; digits 0-9 listed right | grid fills, arrow grows, output list appears | the 3 |
| 70 | four creatures; caption "Machine learning" top right; network faint behind | caption fades in, network appears | creatures |
| 80 | green node-link network upper left; four creatures; caption "Machine learning / Neural network" | network draws | creatures, caption |
| 90 | formula a_{i+1} = sigma(W a_i + b_i) at the top of the frame; "Why the layers?" in a bubble below | formula writes above the diagram, bubble answers | network |
| 100 | "Structure" in yellow with a cluster boxed; "learning" joins it | words arrive as a pair, box draws | creatures |
| 110 | a 7 on a grid; 784 brace on the left of a full network; 0-9 outputs on the right | new digit, brace, full network | the network |

Rules visible here (watched):
- The pi creature narrates and never occupies the frame centre with the concept.
- Hypotheticals and wrong answers live in thought bubbles, not captions.
- The formula appears above the diagram it describes, before the objection to it.
- One tint colour (yellow-green) marks "this is the thing under discussion" and is reused.
- Layer sizes are numbers on braces, not prose.

---

## How I animate (rbu7Zu5X1zI), 53:00, 319 frames

Mostly talking head; the value is in the cutaways. Two-pane frames identified by
low mean luminance with high local contrast (code text on dark), then read.

| t | on screen | what moved | what persisted |
| --- | --- | --- | --- |
| 10-240 | talking head, Ben Sparks intro | none | backdrop |
| 250 | code `SquareToCircle` left; render window right with a red square and circle; camera PiP bottom right | scene draws in the render pane | the two panes |
| 470 | `Text("Hello World")` + square; render window titled "Hello World" | new object appears in the same loop | two panes |
| 720 | three copies of square/circle at three stages in the render window | checkpoint states side by side | two panes |
| 990 | `lorenz.py` with `ode_solution_points`, `axes`, `self.frame.reorient`; render window nearly empty except an axis cross | code written before anything is drawn | two panes |
| 1180-1560 | attractor appears and fills in; code shows epsilon, n_points, colour gradient being tuned | curve accumulates while parameters change | the curve stays on screen between edits |
| 1870 | terminal pane: "Python 3.9.7 -- an enhanced Interactive Python", `%paste` at the prompt | paste from editor into the live scene | the loop |
| 2060 | 3D yellow-green surface in the render window | surface appears, code unchanged | two panes |
| 2300-2490 | the same attractor in cyan | colour retuned | two panes |

Rules visible here (watched):
- Source left (~55%), live render right (~45%), camera PiP in the render pane's corner; neither pane full-screened.
- iPython in a terminal pane, code pasted from the editor.
- One parameter changed per iteration, re-run from a checkpoint, approved content stays on screen.

---

## Pending

- Neural network 120-1120 s full table.
- Gradient descent (104 frames), Fourier (149 frames): change scans and tables.
- 1-2 second refinements inside the change-heavy stretches listed above.
- Then: tag every rule in `skills/manim-3b1b/SKILL.md` as watched or code, and list the
  twelve patterns with timestamps.
