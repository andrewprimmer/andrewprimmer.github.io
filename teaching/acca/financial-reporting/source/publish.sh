#!/bin/bash
# publish.sh N : build site for lectures 1..N and copy into the repo
set -e
N=${1:-14}; FR=${ACCA_ROOT:-$(cd "$(dirname "$0")/.." && pwd)}; SITE=$FR/site
REPO=${SITE_REPO:-/home/user/andrewprimmer.github.io}/teaching/acca/financial-reporting
mkdir -p $SITE/videos $SITE/posters $SITE/slides $SITE/source
shopt -s nullglob
# copy finished microteach videos only (skip any written in the last 60 seconds)
for i in $(seq 1 $N); do for f in $(find "$FR/out/videos" -name "$i-*.mp4" -mmin +1 2>/dev/null); do
  b=$(basename $f .mp4); cp "$f" $SITE/videos/; [ -f $FR/out/posters/$b.jpg ] && cp $FR/out/posters/$b.jpg $SITE/posters/ || true
done; done
cp $FR/src/acca-fr.css $SITE/acca-fr.css
cd $FR && PUBLISH=$N ${PYTHON:-python3} src/frbuild.py $SITE $FR
# source files for reuse
cp $FR/src/{render.py,lecture_render.py,split.py,lint.py,ncheck.py,deck.js,frbuild.py,course.json,ex_engine.js,publish.sh,queue_micro.sh,queue_lecture.sh} $SITE/source/
cp $FR/RENDER.md $SITE/source/ 2>/dev/null || true
cp $FR/lecture_out/lecture-durations.json $SITE/source/ 2>/dev/null || true
mkdir -p $SITE/source/lectures $SITE/source/narration
for i in $(seq -f %02g 1 $N); do cp $FR/lectures/L$i.json $SITE/source/lectures/; cp $FR/narration/L$i.json $SITE/source/narration/; done
cp $FR/out/durations.json $SITE/source/ 2>/dev/null || true
cp $FR/BUILD_NOTES.md $SITE/source/ 2>/dev/null || true
rm -rf $REPO && mkdir -p $REPO && cp -r $SITE/. $REPO/
echo published $N
