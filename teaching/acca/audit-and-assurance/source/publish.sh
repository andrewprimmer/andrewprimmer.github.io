#!/bin/bash
# publish.sh N : build site for lectures 1..N and copy into the repo
set -e
N=${1:-14}; AA=${AA_ROOT:-$(cd "$(dirname "$0")/.." && pwd)}; SITE=$AA/site; REPO=${SITE_REPO:-/home/user/andrewprimmer.github.io}/teaching/acca/audit-and-assurance
mkdir -p $SITE/videos $SITE/posters $SITE/slides $SITE/source
shopt -s nullglob
# copy finished microteach videos only (skip any written in the last 60 seconds)
for i in $(seq 1 $N); do for f in $AA/out/videos/$i-*.mp4; do
  if [ $(( $(date +%s) - $(stat -c %Y "$f") )) -gt 60 ]; then b=$(basename $f .mp4); cp "$f" $SITE/videos/; [ -f $AA/out/posters/$b.jpg ] && cp $AA/out/posters/$b.jpg $SITE/posters/; fi
done; done
cp $AA/src/acca-aa.css $SITE/acca-aa.css
cd $AA && PUBLISH=$N python3 src/aabuild.py $SITE $AA
# source files for reuse
cp $AA/src/{render.py,lecture_render.py,split.py,lint.py,lcheck.py,ncheck.py,deck.js,aabuild.py,course.json,ex_engine.js,acca-aa.css,publish.sh,queue_micro.sh,queue_lecture.sh} $SITE/source/
[ -f $AA/README.md ] && cp $AA/README.md $SITE/source/
mkdir -p $SITE/source/lectures $SITE/source/narration
for i in $(seq -f %02g 1 $N); do cp $AA/lectures/L$i.json $SITE/source/lectures/; cp $AA/narration/L$i.json $SITE/source/narration/; done
cp $AA/out/durations.json $SITE/source/ 2>/dev/null || true
cp $AA/BUILD_NOTES.md $SITE/source/ 2>/dev/null || true
rm -rf $REPO && mkdir -p $REPO && cp -r $SITE/. $REPO/
echo published $N
