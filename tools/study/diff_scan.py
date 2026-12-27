#!/usr/bin/env python3
"""Change detection over a captured frame grid.

Frames are named by their timestamp in seconds (00000.jpg = 0 s, 00010.jpg = 10 s).
For each consecutive pair, compute the mean absolute difference of a 320x180 greyscale
frame, normalised to 0-1 so a threshold means the same thing on any machine. Big values mark the moments the visual grammar changes; small values
mean the frame kept doing the same thing.
"""
import os
import sys

import numpy as np
from PIL import Image

src = sys.argv[1]
thumbs = []
names = []
for f in sorted(os.listdir(src)):
    if not f.endswith(".jpg"):
        continue
    im = Image.open(os.path.join(src, f)).convert("L").resize((320, 180))
    thumbs.append(np.asarray(im, dtype=np.float32) / 255.0)
    names.append(int(f.split(".")[0]))

diffs = []
for i in range(1, len(thumbs)):
    d = float(np.mean(np.abs(thumbs[i] - thumbs[i - 1])))
    diffs.append((names[i], d))

arr = np.array([d for _, d in diffs])
print("frames:", len(thumbs), " span:", names[0], "-", names[-1], "s")
print("diff mean %.3f  median %.3f  p90 %.3f  max %.3f" % (
    arr.mean(), np.median(arr), np.percentile(arr, 90), arr.max()))

cut = 0.35
print("\nhard changes (>0.35), timestamp s / diff:")
for t, d in diffs:
    if d >= cut:
        print("  %5d  %.3f" % (t, d))

print("\nquiet stretches (below 25th percentile):")
q = np.percentile(arr, 25)
run_start = None
for t, d in diffs:
    if d < q and run_start is None:
        run_start = t
    elif d >= q and run_start is not None:
        if t - run_start >= 40:
            print("  %5d - %5d s" % (run_start, t))
        run_start = None
