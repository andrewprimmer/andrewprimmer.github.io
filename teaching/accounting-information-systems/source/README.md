# ACCT 360 source

## Lecture slides

- `lecture-pptx/`: the original PowerPoint decks. All the words on the slides come from here, through `deck_spec.py`, which also holds the small wording changes made for solo viewers.
- `lecture-scripts/`: one recording script per lecture, one block per slide. These become the slide deck's notes (press N) and the PowerPoint speaker notes. Edit them freely, then rebuild both.
- `python build_lecture_decks.py ..` writes `../lecture-slides/01.html` … `14.html`, in the same viewer and style as ACCT 211. Add lecture numbers to build only some of them.
- `python build_lecture_pptx.py ..` writes the matching PowerPoints in `../slides/`.

## Work-throughs

- `work-throughs/lec01.py` … `lec14.py`: the slides and recording scripts, three decks for each lecture. In a table cell, `?` at the start means "reveal on a click".
- `work-throughs/wt_kit.py`: the slide types and diagrams. It also works out the time stamps in the scripts from their length.
- `cd work-throughs && python -X utf8 build.py` writes `../../work-throughs/*.html` and its index page, and refreshes the links on the lecture pages. The look and the viewer come from the ACCT 211 work-throughs.

## Microteach videos

- `render.py`: turns a scene file into a 1080×1920 MP4 and a poster image.
- `scripts/L01.json`: scenes and narration. Only videos that have been re-voiced are here so far (1.1 to 1.6).
- `voice/<id>/01.flac`, `02.flac` …: the instructor's recording, one clip per narration passage in scene order. A quick check's answer is its own passage. Mono, 24 kHz.

The other videos still use the original synthetic voice.
