#!/usr/bin/env python3
"""Drop mathrsfs / calligra / wasysym from manimgl's default TeX template.

Those three need font metrics that are not installed on this box (no root), so
every Tex() call fails at dvisvgm time. Removing them from the default preamble
keeps every other package and makes Tex() work; \\mathscr and \\calligra simply
become undefined, which fails loudly rather than silently rendering the wrong
glyph.
"""
import os
import shutil
import time

import importlib.util
_spec = importlib.util.find_spec("manimlib")
PATH = os.path.join(os.path.dirname(_spec.origin), "tex_templates.yml")
DROP = [r"\usepackage{mathrsfs}", r"\usepackage{calligra}", r"\usepackage{wasysym}"]

src = open(PATH, encoding="utf-8").read()
backup = PATH + ".bak-" + time.strftime("%Y%m%d%H%M%S")
shutil.copy(PATH, backup)

head, sep, tail = src.partition("\nctex:")
removed = []
for line in DROP:
    if line in head:
        head = head.replace("    " + line + "\n", "")
        removed.append(line)

open(PATH, "w", encoding="utf-8").write(head + sep + tail)
print("backup:", backup)
print("removed:", removed)
print("--- default block now ---")
print(head.split("default:", 1)[1][:900])
