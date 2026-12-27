#!/usr/bin/env python3
"""Build the alpha narrator: Computer Modern alpha with eyes in its bowl.

1. Render the glyph from LaTeX (already done: alpha.pdf).
2. Rasterise on white, convert luminance to alpha so the glyph is white on transparent.
3. Find the bowl: the largest enclosed counter in the glyph, i.e. a background
   region that cannot be reached from the image border.
4. Draw two eyes inside that counter, since it is the only dark field on the glyph.
5. Emit the four states used for review: neutral, blink, look up, look sideways.

Output: /workspace/proj/alpha/alpha_<state>.png (RGBA, transparent background)
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
WHITE = (255, 255, 255, 255)


def glyph_rgba(path_pdf, dpi=600):
    png = os.path.join(HERE, "alpha_raw.png")
    if not os.path.exists(png):
        subprocess.run(["pdftoppm", "-png", "-r", str(dpi), "-singlefile", path_pdf,
                        png[:-4]], check=True)
    im = Image.open(png).convert("L")
    a = np.asarray(im, dtype=np.float32)
    alpha = np.clip(255.0 - a, 0, 255).astype(np.uint8)
    rgba = np.zeros((alpha.shape[0], alpha.shape[1], 4), dtype=np.uint8)
    rgba[..., 0:3] = 255
    rgba[..., 3] = alpha
    return Image.fromarray(rgba, "RGBA")


def bowl_of(img):
    """Largest enclosed background region = the alpha's bowl counter."""
    alpha = np.asarray(img)[..., 3]
    solid = alpha > 40
    # background reachable from the border
    bg = ~solid
    lab, n = ndimage.label(bg)
    border = set(lab[0, :]) | set(lab[-1, :]) | set(lab[:, 0]) | set(lab[:, -1])
    best = None
    for i in range(1, n + 1):
        if i in border:
            continue
        ys, xs = np.where(lab == i)
        if len(ys) < 500:
            continue
        if best is None or len(ys) > best[0]:
            best = (len(ys), xs.min(), xs.max(), ys.min(), ys.max())
    if best is None:
        return None
    _, x0, x1, y0, y1 = best
    return x0, x1, y0, y1


def draw_eyes(img, state, eye_scale=1.0):
    """Two eyes inside the bowl, sized to the bowl's inscribed circle."""
    b = bowl_of(img)
    if b is None:
        raise SystemExit("no bowl found")
    alpha = np.asarray(img)[..., 3]
    solid = alpha > 40
    bg = ~solid
    lab, n = ndimage.label(bg)
    border = set(lab[0, :]) | set(lab[-1, :]) | set(lab[:, 0]) | set(lab[:, -1])
    x0, x1, y0, y1 = b
    counter = None
    for i in range(1, n + 1):
        if i in border:
            continue
        m = lab == i
        ys, xs = np.where(m)
        if len(ys) < 500:
            continue
        if xs.min() == x0 and xs.max() == x1 and ys.min() == y0 and ys.max() == y1:
            counter = m
            break
    if counter is None:
        raise SystemExit("counter mask lost")
    dist = ndimage.distance_transform_edt(counter)
    cy, cx = np.unravel_index(np.argmax(dist), dist.shape)
    r_max = float(dist[cy, cx])

    r = r_max * 0.40 * eye_scale
    gap = r * 2.15
    eye_cy = cy + r_max * 0.06

    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)

    squash = 0.16 if state == "blink" else 1.0
    for sign in (-1, 1):
        ex = cx + sign * gap / 2
        box = [ex - r, eye_cy - r * squash, ex + r, eye_cy + r * squash]
        d.ellipse(box, fill=WHITE)
        if state != "blink":
            pr = r * 0.44
            dx, dy = 0.0, 0.0
            if state == "up":
                dy = -r * 0.40
            elif state == "side":
                dx = r * 0.40
            d.ellipse([ex + dx - pr, eye_cy + dy - pr, ex + dx + pr, eye_cy + dy + pr],
                      fill=(0, 0, 0, 255))

    return Image.alpha_composite(img, layer)


def main():
    pdf = os.path.join(HERE, "alpha.pdf")
    base = glyph_rgba(pdf)
    for state in ("neutral", "blink", "up", "side"):
        img = draw_eyes(base.copy(), state)
        out = os.path.join(HERE, "alpha_%s.png" % state)
        img.save(out)
        print(state, img.size, "bowl", bowl_of(base))


if __name__ == "__main__":
    main()
