#!/bin/bash
# Render beat 1 in two parts at 1080p60, concatenate, mux the wav, build a sheet.
set -u
mkdir -p "${LOGDIR:-/tmp/manim-logs}"
export PATH=$HOME/.TinyTeX/bin/x86_64-linux:$HOME/.local/bin:$PATH
export LIBGL_ALWAYS_SOFTWARE=1
export TEXMFHOME=$HOME/texmf
cd ${PROJECT:-.}
cat > ${PROJECT:-.}/hd60.yml <<'YAML'
directories:
  base: "."
  subdirs:
    output: "out_hd"
camera:
  resolution: (1920, 1080)
  fps: 60
  background_color: "#000000"
text:
  font: "CMU Serif"
YAML
run_part () {
  P=$1
  PART=$P timeout 105 xvfb-run -a -s "-screen 0 1920x1080x24" \
    manimgl scenes/beat1_network.py Beat1Network --config_file ${PROJECT:-.}/hd60.yml \
    --file_name "beat1_p$P" -w > "${LOGDIR:-/tmp/manim-logs}/beat1_p$P.log" 2>&1
  echo "part $P exit=$?"
  grep -E "File ready|Traceback|Error" "${LOGDIR:-/tmp/manim-logs}/beat1_p$P.log" | tail -3
  ls -la "${PROJECT:-.}/out_hd/beat1_p$P.mp4" 2>/dev/null
}
run_part 1
run_part 2
