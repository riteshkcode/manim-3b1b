#!/usr/bin/env python3
"""Put the alpha narrator into the captured 3b1b panels, in place of the pi creature.

The creature is a saturated blue figure on black, so it is found by colour:
blue-dominant pixels, connected components in the lower part of the frame,
largest first. Each component is hole-filled (that catches the white eyes),
dilated by two pixels and painted black; the alpha is then scaled to the
component's height and pasted so its feet sit where the creature's feet were.

Panel states are chosen from what the alpha should be attending to in that panel.
"""
import os
import sys

import numpy as np
from PIL import Image
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = "/workspace/study/nn"

# frame second -> (eye state, caption)
PANELS = [
    (0, "neutral"),
    (10, "up"),
    (20, "up"),
    (30, "up"),
    (40, "up"),
    (50, "up"),
    (60, "up"),
    (70, "side"),
    (80, "side"),
    (90, "up"),
    (100, "up"),
    (110, "side"),
]


def creature_boxes(arr):
    """Bounding boxes of the blue pi-creature bodies, largest first."""
    r = arr[..., 0].astype(np.int16)
    g = arr[..., 1].astype(np.int16)
    b = arr[..., 2].astype(np.int16)
    blue = (b > 110) & (b - r > 40) & (g > 70) & (g < 210)
    # his grey/brown creatures are the same shape in a different paint
    grey = (r > 90) & (r < 190) & (abs(r - g) < 45) & (b < g + 20) & (b > 40)
    h = arr.shape[0]
    blue[: int(h * 0.30), :] = False
    lab, n = ndimage.label(blue | grey)
    boxes = []
    for i in range(1, n + 1):
        m = lab == i
        size = int(m.sum())
        if size < 3000:
            continue
        ys, xs = np.where(m)
        hgt = ys.max() - ys.min()
        wid = xs.max() - xs.min()
        if hgt < 80 or wid < 40:
            continue
        # a narrator stands on the floor of the frame; anything mid-frame is
        # scene geometry (network nodes are the same blue) and must be left alone
        if ys.max() < h * 0.75:
            continue
        if hgt > h * 0.45:
            continue
        boxes.append((hgt, xs.min(), xs.max(), ys.min(), ys.max()))
    boxes.sort(reverse=True)
    return boxes


def main():
    for sec, state in PANELS:
        path = os.path.join(SRC, "%05d.jpg" % sec)
        im = Image.open(path).convert("RGB")
        arr = np.asarray(im).copy()
        boxes = creature_boxes(arr)
        if not boxes:
            # no narrator in this panel: keep the frame exactly as captured and
            # drop any stale composite from an earlier run
            out = os.path.join(HERE, "panel_%03d.png" % sec)
            if os.path.exists(out):
                os.remove(out)
            print("no creature at", sec)
            continue
        # clear every creature: the body plus the white eyes sitting on top of it
        for hgt, x0, x1, y0, y1 in boxes:
            pad_y = int(hgt * 0.16)
            arr[max(0, y0 - pad_y): y1 + 4, max(0, x0 - 4): x1 + 5] = 0

        canvas = Image.fromarray(arr)
        for hgt, x0, x1, y0, y1 in boxes:
            alpha = Image.open(os.path.join(HERE, "alpha_%s.png" % state)).convert("RGBA")
            aw, ah = alpha.size
            scale = min(hgt * 0.80 / ah, (x1 - x0) * 1.12 / aw)
            alpha = alpha.resize((max(1, int(aw * scale)), max(1, int(ah * scale))),
                                 Image.LANCZOS)
            px = int((x0 + x1) / 2 - alpha.size[0] / 2)
            py = int(y1 - alpha.size[1] * 0.99)
            canvas.paste(alpha, (px, py), alpha)

        out = os.path.join(HERE, "panel_%03d.png" % sec)
        canvas.save(out)
        print("panel", sec, state, "creatures", len(boxes), "heights", [b[0] for b in boxes])


if __name__ == "__main__":
    main()
