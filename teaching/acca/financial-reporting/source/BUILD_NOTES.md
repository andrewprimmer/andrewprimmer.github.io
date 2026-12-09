# ACCA FR build notes (keep consistent across lectures)
Site path: teaching/acca/financial-reporting/ (section index teaching/acca/index.html).
File stem: ACCA-FR-Lecture-NN (pptx, full lecture video). Microteach videos videos/N-J.mp4, posters/N-J.jpg.
Voice: same as the other courses (Kokoro v1.0, 60% am_fenrir / 40% am_michael, speed 0.95, en-us). UK spelling in text. Currency $ (ACCA exam convention). Year 20X7.
Syllabus: FR September 2026 to June 2027 (no changes from the previous year). meta.ch holds syllabus codes such as "B1a–e"; meta.e2 notes where the topics sit in E2 Financial Reporting, which replaces FR from September 2027.
Running case: Malvern Orchard plc, Worcestershire cider and apple juice maker.
  People: Grace Bennett, finance director; Owen Clarke, chief executive.
  Group: Teme Valley Farms (80% subsidiary from 1 Jan 20X7; orchards, IAS 41), Wyvern Drinks (100% subsidiary, distributor), Ledbury Glass (30% associate, bottles).
  Other examples: Severn Cider (L12 bargain purchase), Rowan Hospice (L14 not-for-profit).
Lecture JSON = meta, videos (6 microteaches), content (warmup, acts[6], case, exam, outcomes[6], take[6]), ex (8), and narration/LNN.json (full lecture video).
Scene types: title, list, flow, table, compare, key/define/recap, formula, journal (Debit/Credit table), ask, quiz.
gen/lNN.py are the generators that write lectures/LNN.json and narration/LNN.json (python3 gen/lNN.py).
Checks: python3 src/split.py && python3 src/lint.py && python3 src/ncheck.py
