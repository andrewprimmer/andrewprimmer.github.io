#!/bin/bash
# publish.sh N : build site for lectures 1..N and copy into the repo
set -e
N=${1:-14}; PM=${LW_ROOT:-$(cd "$(dirname "$0")/.." && pwd)}; SITE=$PM/site; REPO=${SITE_REPO:-/home/user/andrewprimmer.github.io}/teaching/acca/corporate-and-business-law
mkdir -p $SITE/videos $SITE/posters $SITE/slides $SITE/source
shopt -s nullglob
# copy finished microteach videos only (skip any written in the last 60 seconds)
for i in $(seq 1 $N); do for f in $PM/out/videos/$i-*.mp4; do
  if [ $(( $(date +%s) - $(stat -c %Y "$f") )) -gt 60 ]; then b=$(basename $f .mp4); cp "$f" $SITE/videos/; [ -f $PM/out/posters/$b.jpg ] && cp $PM/out/posters/$b.jpg $SITE/posters/; fi
done; done
cp $PM/src/acca-lw.css $SITE/acca-lw.css
cd $PM && PUBLISH=$N python3 src/lwbuild.py $SITE $PM
# source files for reuse
cp $PM/src/{render.py,lecture_render.py,split.py,lint.py,deck.js,lwbuild.py,course.json,ex_engine.js,publish.sh} $SITE/source/
mkdir -p $SITE/source/lectures $SITE/source/narration
for i in $(seq -f %02g 1 $N); do cp $PM/lectures/L$i.json $SITE/source/lectures/; cp $PM/narration/L$i.json $SITE/source/narration/; done
cp $PM/out/durations.json $SITE/source/ 2>/dev/null || true
cp $PM/BUILD_NOTES.md $PM/README.md $SITE/source/ 2>/dev/null || true
mkdir -p $SITE/source/gen $SITE/source/tools && cp $PM/gen/*.py $SITE/source/gen/ && cp $PM/tools/*.py $SITE/source/tools/ && cp $PM/src/ncheck.py $SITE/source/
rm -rf $REPO && mkdir -p $REPO && cp -r $SITE/. $REPO/
echo published $N
