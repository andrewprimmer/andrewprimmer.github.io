# ACCA TX-UK build notes (keep consistent across lectures)
Site path: teaching/acca/taxation/ (section index teaching/acca/index.html).
File stem: ACCA-TX-Lecture-NN (pptx, long video). Microteach videos videos/N-J.mp4, posters/N-J.jpg.
Voice: same as the PM course and ACCT 341 microteaches (Kokoro v1.0, 60% am_fenrir / 40% am_michael, speed 0.95, en-us). UK spelling. Currency £.
Syllabus: TX-UK, June 2026 to June 2027 exams, Finance Act 2025 (tax year 2025/26, FY2025). meta.ch holds study guide codes e.g. "B3a–B3e".
Transition: TX-UK's last sitting is June 2027; E1 Taxation replaces it from September 2027 (map in course.json "transition", provisional until ACCA publishes the E1 UK study guide).
Running case: the Marsh family of Ludlow, Shropshire.
  Ellie Marsh: sole trader, Teme Valley Cider (year to 31 March); VAT registered from 1 October 2026 (L13); partner with Ruth Bell (caterer) from 1 April 2027 (L6).
  Sam Okafor: finance director of Marsh Fruit Farms Ltd (employment income, benefits).
  Margaret Marsh: widow (David died 2019, nil rate band unused); chairs MFF and holds 60%; pensions, Orchard Cottage rent, savings and dividends; IHT (L10).
  Jack Marsh: engineer, adjusted net income £108,400 (PA taper, pensions); owns Clee Packaging Ltd.
  Marsh Fruit Farms Ltd (MFF): TTP £105,000, augmented £112,000, one associate, CT £26,067.19 for y/e 31.3.26. Subsidiary Marsh Cold Store Ltd (100%).
  Other examples: Dev (cafe, early-years losses), Ledbury Ltd (company losses), Severn Ltd / Tor Ltd (large companies).
Lecture JSON and narration JSON follow the PM layout (see PM BUILD_NOTES); check.py validates both. Generators for each lecture were Python scripts (not needed to rebuild: edit the JSON directly).
Build: python3 src/split.py; NODE_PATH=node_modules node src/deck.js site/slides; bash src/publish.sh 14 (REPO env var sets the repo folder).
Full lecture narration is ~3,000-3,400 words per lecture, so each long video runs about 25 minutes.
