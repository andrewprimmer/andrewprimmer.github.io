#!/bin/bash
# publish.sh N : build site for lectures 1..N and copy into the repo
set -e
N=$1; TX=/home/claude/tx; SITE=$TX/site; REPO=${REPO:-/home/user/site/teaching/acca/taxation}
mkdir -p $SITE/videos $SITE/posters $SITE/slides $SITE/source
shopt -s nullglob
# copy finished microteach videos only (skip any written in the last 60 seconds)
for i in $(seq 1 $N); do for f in $TX/out/videos/$i-*.mp4; do
  if [ $(( $(date +%s) - $(stat -c %Y "$f") )) -gt 60 ]; then b=$(basename $f .mp4); cp "$f" $SITE/videos/; [ -f $TX/out/posters/$b.jpg ] && cp $TX/out/posters/$b.jpg $SITE/posters/; fi
done; done
cp $TX/src/acca-tx.css $SITE/acca-tx.css
cd $TX && PUBLISH=$N python3 src/txbuild.py $SITE $TX
# source files for reuse
cp $TX/src/{render.py,lecture_render.py,split.py,lint.py,check.py,deck.js,txbuild.py,course.json,ex_engine.js,publish.sh,queue_micro.sh,queue_lecture.sh} $SITE/source/
cp $TX/RENDER.md $SITE/source/ 2>/dev/null || true
mkdir -p $SITE/source/lectures $SITE/source/narration
for i in $(seq -f %02g 1 $N); do cp $TX/lectures/L$i.json $SITE/source/lectures/; cp $TX/narration/L$i.json $SITE/source/narration/; done
cp $TX/out/durations.json $SITE/source/ 2>/dev/null || true
cp $TX/BUILD_NOTES.md $SITE/source/ 2>/dev/null || true
rm -rf $REPO && mkdir -p $REPO && cp -r $SITE/. $REPO/
echo published $N
