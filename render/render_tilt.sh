#!/bin/bash
# Render the tilt proof with the TinyTeX toolchain and CMU fonts on PATH.
set -u
mkdir -p "${LOGDIR:-/tmp/manim-logs}"
export PATH=$HOME/.TinyTeX/bin/x86_64-linux:$HOME/.local/bin:$PATH
export LIBGL_ALWAYS_SOFTWARE=1
export TEXMFHOME=$HOME/texmf
cd ${PROJECT:-.}
cat > ${PROJECT:-.}/custom_config.yml <<'YAML'
directories:
  base: "."
  subdirs:
    output: "out"
camera:
  resolution: (1920, 1080)
  fps: 60
  background_color: "#000000"
text:
  font: "CMU Serif"
YAML
QUALITY=${1:--m}
timeout 240 xvfb-run -a -s "-screen 0 1920x1080x24" manimgl scenes/tilt_proof.py TiltProof $QUALITY -w > ${LOGDIR:-/tmp/manim-logs}/tilt5.log 2>&1
echo "exit=$?"
grep -E "File ready|Traceback|Error" ${LOGDIR:-/tmp/manim-logs}/tilt5.log | tail -6
ffprobe -v error -show_entries stream=width,height,r_frame_rate,nb_frames -of default=nw=1 ${PROJECT:-.}/out/TiltProof.mp4 2>&1 | head -6
