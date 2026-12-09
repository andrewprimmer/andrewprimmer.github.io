# Rendering the ACCA FM videos on your own computer

This kit makes the 84 microteach videos and the 14 full lecture videos for ACCA FM
(Financial Management). Everything runs offline once the voice model is downloaded.
Rendering is slow: allow about 1.5 minutes of computer time per minute of video
(roughly 4 hours for all microteaches and 12 to 15 hours for all full lectures).
You can stop and restart at any time; finished videos and the voice cache are kept.

## 1. Install (once)
Needs Python 3.10+, ffmpeg on the PATH, and Node.js only if you want to rebuild the slides.

    cd acca-fm
    python3 -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
    pip install kokoro-onnx soundfile numpy pillow qrcode
    npm install pptxgenjs                                    # optional, for slides

Voice model (about 340 MB) into tts/:

    mkdir -p tts
    curl -L -o tts/kokoro-v1.0.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
    curl -L -o tts/voices-v1.0.bin  https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin

The Fira Sans fonts are included in fonts/. If you already have the voice model or
fonts from another ACCA kit, point at them instead: TTS_DIR=/path/to/tts FONT_DIR=/path/to/fonts.

The voice is the same as the PM course: a 60/40 blend of Kokoro am_fenrir and am_michael at 0.95 speed.

## 2. Check, then render
After any edit to lectures/ or narration/, run the checks (all should report 0 issues):

    python3 src/split.py && python3 src/lint.py && python3 src/ncheck.py && python3 src/nlint.py

Microteaches (portrait 1080x1920, into out/videos and out/posters):

    bash src/queue_micro.sh
    python3 src/render.py scripts/L03.json out 3.2      # or just one video

Full lecture videos (1920x1080 with chapters, captions and thumbnail, into lecture_out/):

    bash src/queue_lecture.sh
    python3 src/lecture_render.py lectures/L03.json lecture_out   # or just one lecture

The two queues can run at the same time if your computer has the cores for it.

## 3. Publish
- Full lectures: upload lecture_out/ACCA-FM-Lecture-NN.mp4 to YouTube with the matching
  -chapters.txt in the description, the .srt as captions and the -thumbnail.jpg.
  Put the YouTube IDs into src/course.json under "youtube", e.g. {"1": "abc123XYZ"}.
- Microteaches and pages: with a clone of the website repo, run

      SITE_REPO=/path/to/andrewprimmer.github.io bash src/publish.sh 14

  This copies the finished videos and posters, rebuilds every page with the real video
  lengths and YouTube links, rebuilds the slides (if pptxgenjs is installed), and replaces
  teaching/acca/financial-management in the repo. Then commit and push.
  (Or send out/ and lecture_out/ to Claude and ask it to publish them.)

## Layout
- lectures/LNN.json: microteach scripts, lecture page content, exercises
- narration/LNN.json: full lecture voiceover and landscape scenes
- src/: render.py (microteaches), lecture_render.py (full lectures), deck.js (slides),
  fmbuild.py (web pages), course.json (titles, plan, E4 mapping, YouTube IDs)
- gen/: the Python generators that wrote lectures/ and narration/ (edit the JSON directly, or a generator and re-run it)
