#!/bin/bash
# render microteaches for every lecture whose videos are missing; loops until all 14 done
cd "${ACCA_ROOT:-$(dirname "$0")/..}"
while true; do
  done_all=1
  for n in $(seq 1 14); do
    nn=$(printf %02d $n)
    [ -f lectures/L$nn.json ] || { done_all=0; continue; }
    if [ ! -f out/videos/$n-6.mp4 ]; then
      done_all=0
      ${PYTHON:-python3} src/split.py > /dev/null
      ids=$(${PYTHON:-python3} -c "import json,os;print(' '.join(v['id'] for v in json.load(open('scripts/L$nn.json'))['videos'] if not os.path.exists('out/videos/'+v['id'].replace('.','-')+'.mp4')))")
      ${PYTHON:-python3} src/render.py scripts/L$nn.json out $ids >> out/render_L$nn.log 2>&1
    fi
  done
  [ $done_all = 1 ] && break
  sleep 60
done
echo ALL MICRO DONE >> out/queue.log
