#!/bin/bash
# Adds rendered short videos to teaching/acca/$COURSE and rebuilds its pages.
# Usage: bash .github/scripts/acca-publish.sh <artifact dir>   (needs ROOT, BUILDER, COURSE)
set -e
ART=$1; REPO=${GITHUB_WORKSPACE:-$(git rev-parse --show-toplevel)}
DEST=$REPO/teaching/acca/$COURSE; SITE=/tmp/site-$COURSE
rm -rf $SITE && cp -r $DEST $SITE && mkdir -p $SITE/videos $SITE/posters $SITE/source
shopt -s nullglob
for f in $ART/micro-*/videos/*.mp4; do cp "$f" $SITE/videos/; done
for f in $ART/micro-*/posters/*.jpg; do cp "$f" $SITE/posters/; done
# video lengths for the pages: measured from every short video on the site
python3 - "$SITE" "$ROOT" "$ART" <<'PY'
import json, os, glob, subprocess, sys
site, root, art = sys.argv[1:4]
dur = {}
p = os.path.join(site, "source", "durations.json")
if os.path.exists(p): dur.update(json.load(open(p)))
for f in sorted(glob.glob(os.path.join(site, "videos", "*.mp4"))):
    vid = os.path.basename(f)[:-4].replace("-", ".", 1)
    try:
        s = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip()
        dur[vid] = round(float(s), 1)
    except ValueError:
        pass
dur = dict(sorted(dur.items(), key=lambda kv: [int(x) for x in kv[0].split(".")]))
for d in (os.path.join(root, "out"), os.path.join(site, "source")):
    os.makedirs(d, exist_ok=True); json.dump(dur, open(os.path.join(d, "durations.json"), "w"), indent=1)
ld = {}
p = os.path.join(site, "source", "lecture-durations.json")
if os.path.exists(p): ld.update(json.load(open(p)))
for f in glob.glob(os.path.join(art, "lecture-*", "lecture-durations.json")): ld.update(json.load(open(f)))
for d in (os.path.join(root, "lecture_out"), os.path.join(site, "source")):
    os.makedirs(d, exist_ok=True); json.dump(ld, open(os.path.join(d, "lecture-durations.json"), "w"), indent=1)
print(len(dur), "short videos;", len(ld), "full lectures")
PY
(cd $ROOT && PUBLISH=14 python3 src/$BUILDER $SITE $ROOT)
# keep each page's live site navigation (the builders' templates may be older)
python3 - "$SITE" "$DEST" <<'PY'
import glob, os, re, sys
site, dest = sys.argv[1:3]
for f in glob.glob(os.path.join(site, "*.html")):
    o = os.path.join(dest, os.path.basename(f))
    if not os.path.exists(o): continue
    old = re.search(r"<nav\b.*?</nav>", open(o).read(), re.S)
    new = open(f).read()
    if old and re.search(r"<nav\b.*?</nav>", new, re.S):
        open(f, "w").write(re.sub(r"<nav\b.*?</nav>", lambda m: old.group(0), new, count=1, flags=re.S))
PY
big=$(find $SITE -type f -size +95M); [ -z "$big" ] || { echo "Files too big for GitHub: $big"; exit 1; }
cp -r $SITE/. $DEST/
echo "Updated $DEST"
