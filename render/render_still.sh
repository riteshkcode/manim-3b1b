#!/bin/bash
# Render a scene to a very short mp4 and grab a still from it.
# (-s keeps manimgl in interactive mode here, so write video and extract.)
set -u
mkdir -p "${LOGDIR:-/tmp/manim-logs}"
export PATH=$HOME/.TinyTeX/bin/x86_64-linux:$HOME/.local/bin:$PATH
export LIBGL_ALWAYS_SOFTWARE=1
export TEXMFHOME=$HOME/texmf
cd ${PROJECT:-.}
FILE=${1:-scenes/network_beat.py}
SCENE=${2:-NetworkBeat}
OUT=${3:-${OUTDIR:-./out}/network-beat-still.png}
timeout 100 xvfb-run -a -s "-screen 0 1920x1080x24" manimgl "$FILE" "$SCENE" --hd -w > ${LOGDIR:-/tmp/manim-logs}/still.log 2>&1
echo "exit=$?"
grep -E "File ready|Traceback|Error" ${LOGDIR:-/tmp/manim-logs}/still.log | tail -6
MP4="${PROJECT:-.}/out/$SCENE.mp4"
if [ -f "$MP4" ]; then
  ffmpeg -y -v error -sseof -0.1 -i "$MP4" -frames:v 1 "$OUT"
  echo "still: $OUT"
  ffprobe -v error -show_entries stream=width,height,nb_frames -of default=nw=1 "$MP4" | head -4
else
  echo "no mp4 produced"
fi
