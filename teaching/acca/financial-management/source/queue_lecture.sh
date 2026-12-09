#!/bin/bash
# Render the 14 full lecture videos (1920x1080) into lecture_out/. Skips finished ones; safe to re-run.
cd "${FM_ROOT:-$(dirname "$0")/..}"
mkdir -p lecture_out
for n in $(seq 1 14); do
  nn=$(printf %02d $n)
  [ -f lecture_out/ACCA-FM-Lecture-$nn.mp4 ] && continue
  echo "Lecture $n..."
  ${PYTHON:-python3} src/lecture_render.py lectures/L$nn.json lecture_out > lecture_out/L$nn.log 2>&1 || echo "Lecture $n failed: see lecture_out/L$nn.log"
done
echo ALL LECTURES DONE >> lecture_out/queue.log
