#!/bin/bash
# Render the animated network beat at 720p60 and pull key stills.
set -u
mkdir -p "${LOGDIR:-/tmp/manim-logs}"
export PATH=$HOME/.TinyTeX/bin/x86_64-linux:$HOME/.local/bin:$PATH
export LIBGL_ALWAYS_SOFTWARE=1
export TEXMFHOME=$HOME/texmf
cd ${PROJECT:-.}
timeout 300 xvfb-run -a -s "-screen 0 1920x1080x24" manimgl scenes/network_beat_anim.py NetworkBeatAnim -m -w > ${LOGDIR:-/tmp/manim-logs}/beatanim.log 2>&1
echo "exit=$?"
grep -E "File ready|Traceback|Error" ${LOGDIR:-/tmp/manim-logs}/beatanim.log | tail -8
ffprobe -v error -show_entries stream=width,height,r_frame_rate,nb_frames -of default=nw=1 out/NetworkBeatAnim.mp4 2>&1 | head -5
