#!/bin/bash
# render full lecture videos in order once narration exists
cd "${AA_ROOT:-$(dirname "$0")/..}"
mkdir -p lecture_out
while true; do
  done_all=1
  for n in $(seq 1 14); do
    nn=$(printf %02d $n)
    if [ ! -f lecture_out/ACCA-AA-Lecture-$nn.mp4 ]; then
      done_all=0
      if [ -f narration/L$nn.json ] && [ -f lectures/L$nn.json ] && ! pgrep -f "lecture_render.py lectures/L$nn" > /dev/null; then
        python3 src/lecture_render.py lectures/L$nn.json lecture_out > lecture_out/L$nn.log 2>&1
      fi
    fi
  done
  [ $done_all = 1 ] && break
  sleep 60
done
echo ALL LECTURES DONE >> lecture_out/queue.log
