#!/usr/bin/env python3
"""Build the review strip: alpha in four states, on black, at matching scale."""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
STATES = [("neutral", "neutral"), ("blink", "blink"), ("up", "looking up"), ("side", "looking sideways")]
TILE_H = 420
PAD = 28
LABEL_H = 44

tiles = []
for key, label in STATES:
    im = Image.open(os.path.join(HERE, "alpha_%s.png" % key)).convert("RGBA")
    w, h = im.size
    scale = TILE_H / h
    im = im.resize((int(w * scale), TILE_H), Image.LANCZOS)
    tiles.append((im, label))

W = sum(t[0].size[0] for t in tiles) + PAD * (len(tiles) + 1)
H = TILE_H + LABEL_H + PAD * 2
strip = Image.new("RGB", (W, H), (0, 0, 0))
d = ImageDraw.Draw(strip)
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 26)
except Exception:
    font = ImageFont.load_default()

x = PAD
for im, label in tiles:
    strip.paste(im, (x, PAD), im)
    d.text((x + 6, PAD + TILE_H + 8), label, fill=(200, 200, 200), font=font)
    x += im.size[0] + PAD

out = os.path.join(HERE, "alpha_states.png")
strip.save(out)
print(out, strip.size)
