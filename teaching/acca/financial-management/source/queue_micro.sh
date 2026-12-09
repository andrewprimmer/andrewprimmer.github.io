#!/bin/bash
# Render every microteach that has no video yet, for all 14 lectures. Safe to stop and re-run.
cd "${FM_ROOT:-$(dirname "$0")/..}"
mkdir -p out
${PYTHON:-python3} src/split.py > /dev/null
for f in scripts/L*.json; do
  ids=$(${PYTHON:-python3} -c "import json,sys,os;print(' '.join(v['id'] for v in json.load(open(sys.argv[1]))['videos'] if not os.path.exists('out/videos/'+v['id'].replace('.','-')+'.mp4')))" $f)
  [ -n "$ids" ] && ${PYTHON:-python3} src/render.py $f out $ids
done
echo ALL MICRO DONE >> out/queue.log
