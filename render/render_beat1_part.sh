#!/bin/bash
# Render one part of beat 1. Usage: render_beat1_part.sh <1|2|3> <fps>
set -u
mkdir -p "${LOGDIR:-/tmp/manim-logs}"
export PATH=$HOME/.TinyTeX/bin/x86_64-linux:$HOME/.local/bin:$PATH
export LIBGL_ALWAYS_SOFTWARE=1
export TEXMFHOME=$HOME/texmf
cd ${PROJECT:-.}
P=$1
FPS=${2:-60}
RES=${3:-"(1280, 720)"}
cat > ${PROJECT:-.}/hd60.yml <<YAML
directories:
  base: "."
  subdirs:
    output: "out_hd"
camera:
  resolution: ${RES}
  fps: ${FPS}
  background_color: "#000000"
text:
  font: "CMU Serif"
YAML
PART=$P timeout 100 xvfb-run -a -s "-screen 0 1920x1080x24" \
  manimgl scenes/beat1_network.py Beat1Network --config_file ${PROJECT:-.}/hd60.yml \
  --file_name "beat1_p$P" -w > "${LOGDIR:-/tmp/manim-logs}/beat1_p$P.log" 2>&1
echo "part $P exit=$?"
grep -c "Traceback" "${LOGDIR:-/tmp/manim-logs}/beat1_p$P.log" || true
ls -la "${PROJECT:-.}/out_hd/beat1_p$P.mp4" 2>/dev/null || echo "no file"
