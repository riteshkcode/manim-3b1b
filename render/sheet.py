#!/usr/bin/env python3
"""Build a numbered still sheet from a rendered clip.

Usage: sheet.py <mp4> <out.png> <t1,t2,...> [cols]
Each tile is labelled with its timestamp, numbered left to right, top to bottom.
"""
import subprocess
import sys
import os
from PIL import Image, ImageDraw, ImageFont

mp4, out = sys.argv[1], sys.argv[2]
times = [float(x) for x in sys.argv[3].split(",")]
cols = int(sys.argv[4]) if len(sys.argv) > 4 else 3

tmp = "/tmp/sheet_frames"
os.makedirs(tmp, exist_ok=True)
tiles = []
for i, t in enumerate(times):
    p = os.path.join(tmp, "f%02d.png" % i)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(t), "-i", mp4,
                    "-frames:v", "1", p], check=True)
    tiles.append((t, p))

im0 = Image.open(tiles[0][1])
tw, th = im0.size
scale = 0.5
tw, th = int(tw * scale), int(th * scale)
pad, label_h = 8, 34
rows = (len(tiles) + cols - 1) // cols
W = cols * tw + (cols + 1) * pad
H = rows * (th + label_h) + (rows + 1) * pad
sheet = Image.new("RGB", (W, H), (12, 12, 12))
draw = ImageDraw.Draw(sheet)
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
except Exception:
    font = ImageFont.load_default()

for i, (t, p) in enumerate(tiles):
    r, c = divmod(i, cols)
    x = pad + c * (tw + pad)
    y = pad + r * (th + label_h + pad)
    img = Image.open(p).convert("RGB").resize((tw, th), Image.LANCZOS)
    sheet.paste(img, (x, y))
    draw.text((x + 4, y + th + 4), "%02d   %.1fs" % (i + 1, t), fill=(240, 220, 120), font=font)

sheet.save(out)
print("sheet:", out, sheet.size)
