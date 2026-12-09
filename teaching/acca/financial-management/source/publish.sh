#!/bin/bash
# publish.sh [N] : build the site for lectures 1..N (default 14) and copy it into the website repo
set -e
N=${1:-14}; FM=${FM_ROOT:-$(cd "$(dirname "$0")/.." && pwd)}; SITE=$FM/site
REPO=${SITE_REPO:-/home/user/andrewprimmer.github.io}/teaching/acca/financial-management
rm -rf $SITE && mkdir -p $SITE/videos $SITE/posters $SITE/slides $SITE/source
shopt -s nullglob
# finished microteach videos only (skip any written in the last minute)
for i in $(seq 1 $N); do for f in $(find "$FM/out/videos" -name "$i-*.mp4" -mmin +1 2>/dev/null); do
  b=$(basename $f .mp4); cp "$f" $SITE/videos/; [ -f $FM/out/posters/$b.jpg ] && cp $FM/out/posters/$b.jpg $SITE/posters/ || true
done; done
cp $FM/src/acca-fm.css $SITE/acca-fm.css
# slide decks (needs Node and pptxgenjs: npm install pptxgenjs in $FM)
if [ -d $FM/node_modules/pptxgenjs ]; then NODE_PATH=$FM/node_modules node $FM/src/deck.js $SITE/slides $(seq 1 $N); else echo "pptxgenjs not installed: slides not rebuilt"; [ -d $REPO/slides ] && cp $REPO/slides/*.pptx $SITE/slides/ || true; fi
cd $FM && PUBLISH=$N ${PYTHON:-python3} src/fmbuild.py $SITE $FM
# source files for reuse
cp $FM/src/{render.py,lecture_render.py,split.py,lint.py,ncheck.py,nlint.py,deck.js,fmbuild.py,course.json,ex_engine.js,acca-fm.css,publish.sh,queue_micro.sh,queue_lecture.sh} $SITE/source/
cp $FM/RENDER.md $FM/BUILD_NOTES.md $SITE/source/ 2>/dev/null || true
cp $FM/lecture_out/lecture-durations.json $SITE/source/ 2>/dev/null || true
cp $FM/out/durations.json $SITE/source/ 2>/dev/null || true
mkdir -p $SITE/source/lectures $SITE/source/narration $SITE/source/gen; cp $FM/gen/*.py $SITE/source/gen/
for i in $(seq -f %02g 1 $N); do cp $FM/lectures/L$i.json $SITE/source/lectures/; cp $FM/narration/L$i.json $SITE/source/narration/; done
rm -rf $REPO && mkdir -p $REPO && cp -r $SITE/. $REPO/
echo published $N to $REPO
