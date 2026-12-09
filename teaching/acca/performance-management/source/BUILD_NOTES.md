# ACCA PM build notes (keep consistent across lectures)
Site path: teaching/acca/performance-management/ (section index teaching/acca/index.html; teaching/index.html gets an "ACCA" t-group)
File stem: ACCA-PM-Lecture-NN (pptx, long video). Microteach videos videos/N-J.mp4, posters/N-J.jpg (same as ACCT 341).
Voice: same as microteaches (Kokoro 60% am_fenrir / 40% am_michael, 0.95, en-us). UK spelling in text. Currency $ (ACCA exam convention).
Syllabus: PM S26-J27. meta.ch holds syllabus codes e.g. "B1a–B1f".
Running case: Arden Appliances Ltd, Redditch, West Midlands. Dishwashers: Compact (slimline), Family (full-size), Pro (commercial, for cafes and pubs).
  People: Priya Shah, finance director; Tom Hale, managing director; Leon Price, production manager.
  Divisions (L14 + elsewhere): Components division (motors and pumps; also sells outside) and Assembly division.
  Bottleneck: the tub-pressing line (L4/L7). Factory on a canal-side site.
Public-sector/NFP case (L13): Rowan Vale Leisure Trust (pools, gyms, a charity running council leisure centres).
Lecture JSON = meta, videos (6, microteach scenes, as ACCT 341), content (warmup, acts[6], case [name, situation, [4-5 qs], notes], exam [[q, marks, answer] x2], outcomes[6], take[6]), ex (8), lecture (long video):
  lecture = {intro, outcomes, warmup:[ask, answer], topics:[{open, deep:[scenes with say], act:[ask, answer]} x6], case:[situation say, answer say per q], case_a:[short answers per q], exam:[[ask, answer] x2], close}
  deep scene types (landscape renderer): key/define/recap, list/flow/bullets, table (rows [label, value, style]; optional cols for multi-value), compare, text {heading, paras}, formula {heading, big, sub}, ask {q, a, say, reveal}, quiz {q, opts, answer, say, reveal}.
Target per lecture: microteach ~1.2k words; long-video narration ~9-10k words (~60-70 min).
