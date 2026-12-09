# ACCA AA Audit and Assurance: build and render kit

Source for the course at andrewprimmer.com/teaching/acca/audit-and-assurance/.

## Layout

- `gen/aNN.py` writes `lectures/LNN.json` (microteach scripts, lecture content, exercises) and `narration/LNN.json` (full-lecture voiceover). Edit these, then rerun.
- `src/split.py` writes `scripts/LNN.json` (microteach scripts only).
- `src/render.py` renders the portrait two-minute microteaches into `out/videos/` and `out/posters/`, and records lengths in `out/durations.json`.
- `src/lecture_render.py` renders each full narrated lecture (landscape, 1920x1080) into `lecture_out/`, with `.srt` captions, a YouTube chapter list and a thumbnail.
- `src/deck.js` builds the PowerPoint decks. `src/aabuild.py` builds the web pages and `exercises.js`. `src/publish.sh` does both page steps and copies the result into the site repo.
- Checks: `src/lint.py` (phone video layout), `src/lcheck.py` (lecture video layout), `src/ncheck.py` (narration structure).

## One-time setup on your computer (Mac or Linux)

1. Python 3.10+, ffmpeg and Node 18+ (on a Mac: `brew install python ffmpeg node`).
2. `pip install kokoro-onnx soundfile numpy pillow qrcode`
3. Kokoro voice model: download `kokoro-v1.0.onnx` and `voices-v1.0.bin` from the kokoro-onnx GitHub releases page (model-files-v1.0) into one folder, e.g. `~/tts`.
4. Fira Sans fonts (Medium, SemiBold, Bold, Black .ttf) from Google Fonts into one folder, e.g. `~/fonts/firasans`.
5. In this folder: `npm install pptxgenjs`
6. Set the paths (add to your shell profile):

```
export AA_ROOT=~/acca-aa            # this folder
export TTS_DIR=~/tts                # Kokoro model files
export FONT_DIR=~/fonts/firasans    # Fira Sans .ttf files
export SITE_REPO=~/andrewprimmer.github.io
```

The voice is Kokoro v1.0, 60% am_fenrir and 40% am_michael at speed 0.95, the same as the other courses.

## Render everything

```
cd $AA_ROOT
python3 src/split.py
bash src/queue_micro.sh      # 84 microteaches, about 2 minutes each
bash src/queue_lecture.sh    # 14 full lectures, about 40 minutes each
```

Both queues skip anything already rendered, so you can stop and restart them. The voice is cached in `ttscache/`, so a re-render after a small edit only re-voices the changed lines. Expect roughly 1 to 1.5 minutes of computer time per minute of finished video.

To render one microteach: `python3 src/render.py scripts/L04.json out 4.5`
To render one lecture: `python3 src/lecture_render.py lectures/L04.json lecture_out`

## Publish

1. Upload each `lecture_out/ACCA-AA-Lecture-NN.mp4` to YouTube with its `.srt` captions, `-chapters.txt` in the description and `-thumbnail.jpg`.
2. Put the YouTube IDs in `src/course.json` under `"youtube": {"1": "VIDEO_ID", ...}`.
3. Rebuild decks so the QR slides show real lengths: `node src/deck.js site/slides`
4. `bash src/publish.sh 14`, then commit and push the site repo. Microteach .mp4 files go on the site itself; full lectures are too big and go on YouTube.
