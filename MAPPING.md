# Script to screen: the beats 1-11 mapping table

Every clause of the narration, in order, with what appears, what transforms into
what, what stays on screen, and what kind of sentence triggered that kind of visual.

Read the rules first; every row obeys them.

**Status.** Clause text is verbatim from the beat files (beats 2-11) and from the
beat 1 wav, with beat 1's timings measured by silencedetect. Beat 1's visuals are
built and rendered; beat 2's opening still is built. The rest are plans written to
his grammar, not yet rendered. Nothing here is a picture of a thing: each row is the
abstract object that carries the idea.

---

## 1. The rule that kills static: a transformation budget

**No screen holds still longer than 1.5-2 seconds. A long line splits into its
clauses, and every clause gets its own visual move.**

That is the failure he has already lived through: audio playing, nothing moving, no
idea what to show. A row per beat reproduces it. A row per clause does not.

How it is checked: clause boundaries come from the audio, not from feel; then each
clause interval must contain one transformation that starts inside it. Two clauses
sharing one move is a static cut by definition.

**Beat 1 is the proof.** One sentence, six clauses, six moves, longest hold 2.4 s.

| # | clause | in | out |
|---|--------|----|-----|
| 1 | Every AI breakthrough you have seen recently | 0.20 | 2.72 |
| 2 | writing working software, | 3.15 | 4.44 |
| 3 | predicting how proteins fold inside the human body, | 4.81 | 7.54 |
| 4 | beating world champions at games humans spent centuries mastering, | 8.20 | 11.60 |
| 5 | generating realistic video out of thin air, | 12.27 | 14.84 |
| 6 | comes down to one absurd fact. | 15.58 | 17.51 |

---

## 2. Three grammar rules, on every row

1. **A new object arrives by the old one becoming it.** `Transform`, never
   `FadeOut` then `FadeIn`. A hard cut only at a paragraph boundary.
2. **Nothing is deleted, only dimmed.** What leaves the argument stays at 0.10-0.22
   opacity. This is what makes the frame dense instead of empty.
3. **The formula sits above the diagram it describes, before the objection to it.**

And the content rule: **the phrase is rendered as the abstract object, not a picture
of the thing.** Code is lines of type, not an IDE. A protein is a curve folding, not
a molecular render. A game is a grid with one stone landing. Video resolving is
noise collapsing into an image. If an illustrator could draw the row, it is wrong.

---

## 3. Trigger classes: given a line of this kind, do this

| class | the line sounds like | what to build |
|-------|----------------------|---------------|
| **T1 list** | names several things in a row | one object per item, each arriving by transforming the previous, all held so they can collapse |
| **T2 quantity** | a number or a symbol ("784 numbers", "a matrix W") | object first, then the symbol or brace under it, camera pushes in |
| **T3 objection** | a question, a "but", a "why" | formula above the diagram, then a bubble or a red tint on the object questioned |
| **T4 naming** | gives the thing its name | label writes under the object; the object holds, and this is the only place holding is right |
| **T5 comparison** | two things set against each other | side by side, one tints, the other dims |
| **T6 resolution** | "comes down to", "which is just" | everything collapses into one object, which becomes the next subject |
| **T7 process** | "then", "now", "next iteration" | the same object mutates, one parameter changes, everything else holds position |
| **T8 scale** | a size or count stated to impress | brace or counter on the object, camera pulls back |
| **T9 correction** | the line says the last thing was wrong | red on the object, it redraws correctly, the old version dims |
| **T10 turn** | a new question starts | camera move plus dim of everything, new object at centre |
| **T11 dismissal** | "no magic", "not this" | the named thing appears as a shape, is crossed or dissolves into the real mechanism |

---

## 4. Beat 1 — the four breakthroughs

| clause | appears | transforms into | persists | trigger |
|--------|---------|-----------------|----------|---------|
| Every AI breakthrough you have seen recently | the title, on black | the title dims to 0.15 and becomes the backdrop for the first object | nothing | T10 |
| writing working software, | lines of monospace type, writing left to right | the lines fold and compress into one node at the left | the title, dim | T1 |
| predicting how proteins fold inside the human body, | a single curve, a chain of segments, entering in 3D | the chain folds on itself and settles into a second node | node 1, dim | T1 |
| beating world champions at games humans spent centuries mastering, | a 9x9 lattice with one stone dropping | the lattice compresses into a third node | nodes 1-2, dim | T1 |
| generating realistic video out of thin air, | a field of random dots | the dots resolve into a stable image, which folds into a fourth node | nodes 1-3, dim | T1 |
| comes down to one absurd fact. | the four nodes in a row | the four collapse into one node at centre; it pulses once and holds | the four, dimming as they merge | T6 |

Note on the delivered cut: the rendered beat 1 gives clause 2 the network, clause 3
the signal path, clause 4 the weight row, clause 5 the sigmoid. That is a network
being introduced, which is beat 2's job. Under this table clauses 2-5 are four
objects that exist to collapse in clause 6, and the network waits for beat 2. The
re-cut is a change, not a rebuild.

---

## 5. Beat 2 — it is only arithmetic

| clause | appears | transforms into | persists | trigger |
|--------|---------|-----------------|----------|---------|
| A computer is just multiplying numbers together billions of times a second. | a 3x3 matrix and an input column, one row multiplying | the single multiplication replicates into a grid of copies, all multiplying at once | nothing | T2 |
| No magic. | a sparkle of particles above the grid | the particles fall into the grid and become more multiply cells | the grid | T11 |
| No hidden consciousness. | a ghostly homunculus outline over the grid | the outline dissolves into the same cells, leaving no trace | the grid | T11 |
| Just arithmetic at ridiculous scale. | the grid, now visibly enormous | camera pulls back until the grid is a field of light; a counter runs up past a billion | the whole grid, dim | T8 |

---

## 6. Beat 3 — the two traps

| clause | appears | transforms into | persists | trigger |
|--------|---------|-----------------|----------|---------|
| If you have ever tried to learn Machine Learning before, you have probably fallen into one of two traps. | one door, splitting into two | the two doors stand side by side, both closed | nothing | T10 |
| Either someone gives you a fluffy analogy about how computers learn like the human brain, which sounds nice and teaches you nothing, | a soft cloud shaped like a brain, drifting and glowing | the cloud pops into a few loose particles that fall and fade to nothing | the left door | T5 (first of two) |
| or someone drops a wall of multivariable calculus on your screen | a wall of symbols descending from above | the symbols fill the frame and press the diagram flat | the cloud's particles, dim | T5 (second of two) |
| and you close the tab in thirty seconds. | the frame narrowing to a browser-tab shape | the tab closes to a line and the frame returns to black | nothing | T9 |

Four moves on one sentence. This is the beat that would park if it got one screen.

---

## 7. Beat 4 — the map of the course

| clause | appears | transforms into | persists | trigger |
|--------|---------|-----------------|----------|---------|
| Over the next twenty-five minutes, we are fixing that. | the closed tab from beat 3 | the tab reopens as a vertical axis, a road from bottom to top | nothing | T10 |
| We are going to build the entire map of modern Machine Learning from zero | the axis, empty | a faint dotted path runs the full height | the axis | T7 |
| starting from a straight line you learned in middle school, | a straight line, drawn at the bottom of the axis | the line tilts, becoming the first node on the path | the axis | T1 (item 1) |
| all the way up to Transformers, Large Language Models, Diffusion, Reinforcement Learning, and AI agents. | five nodes, one per item, climbing the axis | each node lights as it is named, the last one at the top; the path now runs unbroken | the line at the bottom | T1 (items 2-6) |

Five named things in one clause is a list inside a list: five arrivals, each
transforming the previous, and the whole ladder holds at the end.

---

## 8. Beat 5 — who this is for, and what breaks

| clause | appears | transforms into | persists | trigger |
|--------|---------|-----------------|----------|---------|
| And if you are already an engineer, a data scientist, or someone leading a technical team, | three small labels on the left, one per role | the three labels stack into a single column | the map from beat 4, dim | T1 |
| this is not just a beginner recap. | a "beginner" bar under the map | the bar is crossed out and the map expands to full height | the map | T11 |
| Because once the intuition clicks, | a network output, correct and green | the green output holds, then one weight in it turns red | the map, dim | T7 |
| we are also going to talk about why models actually break in the real world. | the red weight | the red spreads and the correct output flips to a wrong one, which stays on screen | the broken output | T9 |

---

## 9. Beat 6 — four things that go wrong

Four why-questions, four subjects, four moves. One screen for all four is the
static failure.

| clause | appears | transforms into | persists | trigger |
|--------|---------|-----------------|----------|---------|
| Why a fraud detector that is ninety-nine point nine percent accurate can be completely useless. | a field of green dots, one red cluster, and a large "99.9 %" above it | the red cluster is hidden behind the number, then the number slides aside and the cluster is all that is left | nothing | T3 |
| Why old-school decision trees still beat deep learning on messy business tables. | a table of ragged columns, and a smooth curve trying to fit it | the curve fails and dims; a tree's straight cuts drop onto the table and separate it cleanly | the table | T5 |
| Why Transformers hit a brutal quadratic compute wall when you double the context window. | one square, one unit of work | the square doubles to four; the work counter goes 1, 4, 16, 64 and the curve steepens to vertical | the square, dim | T8 |
| And why Large Language Models confidently lie straight to your face. | a sentence typing itself, with a confidence bar at the top at full height | one token in the sentence turns red; the confidence bar does not move | the sentence | T9 |

---

## 10. Beat 7 — the mental shift

| clause | appears | transforms into | persists | trigger |
|--------|---------|-----------------|----------|---------|
| Here is the only mental shift you need before we start. | the four broken things from beats 5-6, all dim | they clear to a single horizontal pipeline of three boxes | nothing | T10 |
| In traditional programming, you write the rules, feed in data, and get an answer out. | three boxes: rules, data, answer, joined left to right | each box lights in turn as it is named; the arrow from rules to data to answer draws | nothing | T7 |
| That works beautifully for compilers, spreadsheets, and banking ledgers. | three small objects under the pipeline: a bracket pair, a grid, a column of rows | each one snaps into place as its name is spoken, and all three stay lit | the pipeline | T1 |

---

## 11. Beat 8 — why rules break

The three wrong answers are the visual. Each one is dismissed by its counterexample,
and the code grows a branch each time.

| clause | appears | transforms into | persists | trigger |
|--------|---------|-----------------|----------|---------|
| Now try writing if-else rules to recognize a cat in a photograph. | the pipeline from beat 7 | the rules box grows into a branching if-else tree, one branch: "ears?" | nothing | T7 |
| Pointy ears? A fox has those too. | a fox silhouette beside the branch | the branch turns red and a new branch sprouts beneath it | the tree | T9 |
| Four legs? So does your dog. | a dog silhouette | that branch reddens, another branch sprouts | the tree, wider | T9 |
| Whiskers? A seal has whiskers. | a seal silhouette | that branch reddens; the tree is now visibly crowded | the tree | T9 |
| Every edge case breaks your code, and you would be writing rules for the rest of your life. | the tree | the tree doubles, then doubles again, filling the frame, and keeps growing as the camera pulls back | the silhouettes, dim | T8 |

---

## 12. Beat 9 — the flip

| clause | appears | transforms into | persists | trigger |
|--------|---------|-----------------|----------|---------|
| Machine Learning flips the pipeline upside down. | the tree from beat 8 | the tree flips vertically: examples at the top, rules at the bottom | nothing | T7 |
| Instead of giving the computer rules, you give it lots of examples and let it work out the rules itself. | the pipeline, now examples to rules to answer | the rules box empties, then refills from the examples; the arrow reverses direction | the flipped pipeline | T7 |
| You might hear people throw around the terms Artificial Intelligence, Machine Learning, and Deep Learning as if they are the same thing. | three words in a row | the three words overlap into a single blurred blob | the pipeline, dim | T10 |

---

## 13. Beat 10 — the nested circles

The transformation is one circle becoming three concentric ones, not three circles
appearing.

| clause | appears | transforms into | persists | trigger |
|--------|---------|-----------------|----------|---------|
| Picture three nested circles. | the blurred blob from beat 9 | the blob resolves into one circle | nothing | T7 |
| Artificial Intelligence is the biggest circle—any computer doing something that looks smart, even an old chatbot following handwritten scripts. | the circle, labelled | the circle's interior shows a small grid of script lines; the circle stays the outer ring | the outer circle | T4 |
| Inside that sits Machine Learning, the part of AI that actually learns patterns from data instead of hardcoded logic. | a second circle inside the first | the script lines inside are replaced by points that separate into two clusters, and the ring tightens around them | the outer ring | T7 |

---

## 14. Beat 11 — the innermost ring

| clause | appears | transforms into | persists | trigger |
|--------|---------|-----------------|----------|---------|
| And inside Machine Learning sits Deep Learning, which uses huge layered neural networks, the exact engine behind tools like ChatGPT. | a third circle inside the second | the third circle fills with layers of nodes, edges drawing in, and the camera pushes into it | the two outer rings | T6 |

The three rings hold at the end. That frame is the film's home position: everything
later can be reached by pushing into the innermost circle.

---

## 15. What this table is not yet

- Beats 2-11 have no measured timings: their wavs have not arrived. Once a beat's
  wav is in, its clause boundaries are measured with silencedetect and each row gets
  an in/out time, the way beat 1 has.
- The rows are plans. Only beat 1 (rendered) and beat 2's opening still exist as
  pixels.
- The trigger classes are my reading of his grammar from the neural network video
  and the workflow frames. Where a row is a judgment rather than something watched,
  it is a plan, and he should be told so if he asks how firm a row is.

---

## 16. The narrator column (rule, added after his correction)

The creature is not in every video and not in every beat. It appears only where the
film has to address the viewer: when something is being explained to them, or when
the film is telling them they have been fooled. Where the visual carries the idea by
itself, the narrator stays out, because a figure in the frame dilutes the thing it
stands beside.

| trigger class | narrator | why |
|---------------|----------|-----|
| T1 list | no | the objects are the content; a narrator competes with them |
| T2 quantity | no | the number is the subject; it needs the frame |
| T3 objection | **yes** | the film is answering the viewer's question, so someone has to be asking it |
| T4 naming | no | naming is the object's job; a label does it better than a figure |
| T5 comparison | no | two objects side by side need no commentator |
| T6 resolution | no | the collapse is the argument; a narrator would soften it |
| T7 process | no | a step changing is self-evident; a figure watching it adds nothing |
| T8 scale | no | the pull-back is the point, and a figure would need to be tiny to survive it |
| T9 correction | **yes** | the film is telling the viewer they were wrong, which is address |
| T10 turn | rarely | only if the new question is put to the viewer in words |
| T11 dismissal | **yes** | "no magic, no hidden consciousness" is the film speaking to a belief the viewer holds |

Per beat, with the yes rows justified:

| beat | narrator | why |
|------|----------|-----|
| 1 the four breakthroughs | no | four objects arriving and collapsing; the visual is the whole sentence |
| 2 only arithmetic | no | T2 and T8; the grid and the counter are the argument |
| 3 the two traps | **yes, first appearance** | T3 and T9: the film tells the viewer they have been fooled before, which is address, and this is the first place it earns being on screen |
| 4 the map | no | T1 and T7; the ladder climbing is the content |
| 5 who this is for | **yes** | the line turns to the viewer directly ("if you are already an engineer") |
| 6 four things that break | no | four subjects, four moves; a narrator would sit in front of the evidence |
| 7 the mental shift | no | T7; the pipeline is doing the talking |
| 8 why rules break | **yes** | T9 three times over: each counterexample corrects the viewer's guess |
| 9 the flip | no | T7; the pipeline inverting is the idea |
| 10 nested circles | no | T4 and T7; the rings and their labels carry it |
| 11 the innermost ring | no | T6; the push into the third circle ends the section, and the narrator returns when the film next addresses the viewer |

Consequence for what is built: the alpha comes out of beat 1. Its first appearance
is beat 3, on the first trap, where the film says the viewer has fallen for a fluffy
analogy before. The mobject and its behaviours stay as they are; only the placement
changes.
