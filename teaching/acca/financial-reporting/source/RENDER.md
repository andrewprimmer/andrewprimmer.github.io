# Rendering the ACCA FR videos on your own computer

This kit makes the 84 microteach videos and the 14 full lecture videos for ACCA FR.
Everything runs offline once the voice model is downloaded. Rendering is slow:
allow about 1.5 minutes of computer time per minute of video (roughly 4 hours for
all microteaches and 12-15 hours for all full lectures). You can stop and restart;
finished videos and the voice cache are kept.

## 1. Install (once)
Needs Python 3.10+, ffmpeg on the PATH, and Node.js only if you want to rebuild the slides.

    cd acca-fr
    python3 -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
    pip install kokoro-onnx soundfile numpy pillow qrcode

Voice model (about 340 MB) into tts/:

    mkdir -p tts
    curl -L -o tts/kokoro-v1.0.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
    curl -L -o tts/voices-v1.0.bin  https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin

Fonts: the Fira Sans .ttf files are included in fonts/. If you already used the
PM kit you can point both at one copy with KOKORO_DIR=/path/to/tts and FONT_DIR=/path/to/fonts.

## 2. Render
Microteaches (portrait 1080x1920, written to out/videos and out/posters):

    bash src/queue_micro.sh

Or one lecture, or one video:

    python3 src/split.py
    python3 src/render.py scripts/L03.json out            # all six videos of L3
    python3 src/render.py scripts/L03.json out 3.2        # just video 3.2

Full lecture videos (1920x1080 with chapters, captions and thumbnail, written to lecture_out/):

    mkdir -p lecture_out && bash src/queue_lecture.sh
    python3 src/lecture_render.py lectures/L03.json lecture_out   # just L3

The two queues can run at the same time if your computer has the cores for it.

## 3. Publish
- Full lectures: upload lecture_out/ACCA-FR-Lecture-NN.mp4 to YouTube with the
  matching -chapters.txt in the description, the .srt as captions and the -thumbnail.jpg.
  Put the YouTube IDs into src/course.json under "youtube", e.g. {"1": "abc123XYZ"}.
- Microteaches and pages: with a clone of the website repo, run

      SITE_REPO=/path/to/andrewprimmer.github.io bash src/publish.sh 14

  This copies the finished videos and posters, rebuilds every page with the real
  video lengths and YouTube links, and replaces teaching/acca/financial-reporting
  in the repo. Then commit and push. (Or send out/ and lecture_out/ to Claude and
  ask it to publish them.)
