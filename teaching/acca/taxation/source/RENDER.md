# Rendering the ACCA TX videos on your own computer

The course website is live without videos: each video slot says "coming soon" until the MP4 exists. This kit renders the 84 two-minute microteaches and the 14 full lecture videos with the same voice as the PM course.

## 1. Set up (once; the same set-up as the PM course)
- Python 3.10+, ffmpeg, Node 18+.
- pip install kokoro-onnx soundfile numpy pillow qrcode
- Download kokoro-v1.0.onnx and voices-v1.0.bin from the thewh1teagle/kokoro-onnx GitHub releases into a folder, e.g. ~/tts.
- Install the full Fira Sans family from Google Fonts (Regular, Medium, SemiBold, Bold and Black are used) and note the folder holding FiraSans-Bold.ttf etc.

## 2. Unpack and point the scripts at your folders
    tar xzf acca-tx-build-kit.tgz -C ~/acca-tx
    cd ~/acca-tx
    grep -rl /home/claude/tx src | xargs sed -i '' "s#/home/claude/tx#$HOME/acca-tx#g"     # macOS sed; on Linux drop the ''
    grep -rl /home/claude/tts src | xargs sed -i '' "s#/home/claude/tts#$HOME/tts#g"
    # in src/render.py set FD to your Fira Sans folder + "/FiraSans-"

## 3. Render
    python3 src/split.py
    python3 src/lint.py                 # should say issues 0
    bash src/queue_micro.sh             # 84 microteaches -> out/videos, out/posters, out/durations.json
    bash src/queue_lecture.sh           # 14 full lectures -> lecture_out/ACCA-TX-Lecture-NN.mp4

Expect roughly 1.4 minutes of rendering per minute of audio: about 4 hours for the microteaches and 8 to 9 hours for the full lectures on a typical laptop. Both queues skip anything already rendered, so they can be stopped and restarted.

## 4. Publish
- Upload lecture_out/ACCA-TX-Lecture-NN.mp4 to YouTube and put the video IDs in src/course.json under "youtube", e.g. {"1": "abc123XYZ"}.
- Clone the site repo, then: NODE_PATH=node_modules node src/deck.js site/slides   (refreshes durations on the QR slides)
- REPO=/path/to/andrewprimmer.github.io/teaching/acca/taxation bash src/publish.sh 14
- Commit and push teaching/acca/taxation.
