# ACCT 360 source

## Lecture slides

- `lecture-pptx/`: the original PowerPoint decks. All the words on the slides come from here, through `deck_spec.py`, which also holds the small wording changes made for solo viewers.
- `lecture-scripts/`: one recording script per lecture, one block per slide. These become the slide deck's notes (press N) and the PowerPoint speaker notes. Edit them freely, then rebuild both.
- `python build_lecture_decks.py ..` writes `../lecture-slides/01.html` … `14.html`, in the same viewer and style as ACCT 211. Add lecture numbers to build only some of them.
- `python build_lecture_pptx.py ..` writes the matching PowerPoints in `../slides/`.

## Microteach videos

- `render.py`: turns a scene file into a 1080×1920 MP4 and a poster image.
- `scripts/L01.json`: scenes and narration. Only videos that have been re-voiced are here so far (1.1 and 1.2).
- `voice/<id>/01.flac`, `02.flac` …: the instructor's recording, one clip per narration passage in scene order. A quick check's answer is its own passage. Mono, 24 kHz.

The other videos still use the original synthetic voice.
