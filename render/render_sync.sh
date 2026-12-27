#!/bin/bash
# Render the retimed beat, then mux ml-001.wav onto it.
set -u
mkdir -p "${LOGDIR:-/tmp/manim-logs}"
export PATH=$HOME/.TinyTeX/bin/x86_64-linux:$HOME/.local/bin:$PATH
export LIBGL_ALWAYS_SOFTWARE=1
export TEXMFHOME=$HOME/texmf
cd ${PROJECT:-.}
FPS=${1:-30}
RES=${2:-"(1280, 720)"}
cat > ${PROJECT:-.}/sync_config.yml <<YAML
directories:
  base: "."
  subdirs:
    output: "out"
camera:
  resolution: ${RES}
  fps: ${FPS}
  background_color: "#000000"
text:
  font: "CMU Serif"
YAML
timeout 200 xvfb-run -a -s "-screen 0 1920x1080x24" manimgl scenes/network_beat_sync.py NetworkBeatSync --config_file ${PROJECT:-.}/sync_config.yml -w > ${LOGDIR:-/tmp/manim-logs}/sync.log 2>&1
echo "render exit=$?"
grep -E "File ready|Traceback|Error" ${LOGDIR:-/tmp/manim-logs}/sync.log | tail -5
ffprobe -v error -show_entries stream=width,height,r_frame_rate,nb_frames -show_entries format=duration -of default=nw=1 ${PROJECT:-.}/out/NetworkBeatSync.mp4 2>&1 | head -6
