#!/usr/bin/env python3
"""Build the ACCA LW course pages, exercise set and content.json.

Usage: lwbuild.py OUTDIR ROOT   (ROOT has src/course.json and lectures/)
Reads lectures/L*.json (scripts, lecture content, exercises) and out/durations.json.
"""
import html, json, glob, os, re, sys

ROOT = sys.argv[2]
CFG = json.load(open(f"{ROOT}/src/course.json"))
NUM = CFG["num"]; CODE = CFG["code"]
OUT = sys.argv[1]
e = html.escape
LECT = [json.load(open(f)) for f in sorted(glob.glob(f"{ROOT}/lectures/L*.json"))][:int(os.environ.get("PUBLISH", "14"))]
DUR = json.load(open(f"{ROOT}/out/durations.json")) if os.path.exists(f"{ROOT}/out/durations.json") else {}
COURSE = CFG["course"]
BOOK = "ACCA LW (ENG) syllabus and study guide, September 2026 to July 2027"
SG_URL = "https://www.accaglobal.com/gb/en/student/exam-support-resources/fundamentals-exams-study-resources/f4.html"
YT = CFG.get("youtube", {})
LDUR = json.load(open(f"{ROOT}/lecture_out/lecture-durations.json")) if os.path.exists(f"{ROOT}/lecture_out/lecture-durations.json") else {}

def kb(n):
    f = os.path.join(OUT, "slides", f"{CODE}-Lecture-{n:02d}.pptx")
    return round(os.path.getsize(f) / 1024) if os.path.exists(f) else 0
def has_video(vid): return os.path.exists(os.path.join(OUT, "videos", vid.replace(".", "-") + ".mp4"))
def mmss(vid):
    t = DUR.get(vid)
    return f"{int(t // 60)}:{int(round(t % 60)):02d}" if t else ""
def cap(s): return s[0].upper() + s[1:]
def script_html(v):
    out = []
    for sc in v["scenes"]:
        out.append("<p>" + e(sc["say"]) + "</p>")
        if sc.get("reveal"): out.append("<p>" + e(sc["reveal"]) + "</p>")
    return "".join(out)
def reading(m, v):
    return e(v.get("read") or ("Syllabus " + m["ch"])) + "."

def header(depth, title, desc):
    up = "../" * depth
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} &middot; Andrew Primmer</title>
<meta name="description" content="{e(desc)}">
<link rel="stylesheet" href="{up}assets/style.css">
<link rel="stylesheet" href="{CODE.lower()}.css">
</head>
<body id="top">

<header class="site-header">
  <div class="site-header-inner">
    <a href="{up}index.html" class="site-wordmark">
      Andrew Primmer
      <span class="site-wordmark-sub">Accounting Historian</span>
    </a>
    <nav class="site-nav" aria-label="Main">
      <a href="{up}index.html">Home</a>
      <a href="{up}research.html">Research</a>
      <a href="{up}publications.html">Publications</a>
      <a href="{up}cv.html">CV</a>
      <a href="{up}sources/">Primary Sources</a>
      <a href="{up}teaching/" aria-current="page">Teaching</a>
      <a href="{up}teaching/accounting-information-systems/railway/">Rails &amp; Ledgers</a>
      <a href="{up}contact.html">Contact</a>
    </nav>
  </div>
</header>

<main class="site-main">
  <div class="site-narrow">
"""

FOOT = """
    <section class="page-section">
      <p style="color:var(--muted);font-size:.95rem">This is a free, independent course for ACCA students. It is not produced or endorsed by ACCA. The companies in the examples are fictional. Free to use and share with attribution. Corrections welcome at <a href="mailto:a.primmer@aston.ac.uk">a.primmer@aston.ac.uk</a>.</p>
    </section>

  </div>
</main>

<footer class="site-footer">
  <div class="site-footer-inner">
    <span>&copy; Andrew Primmer. All rights reserved.</span>
    <span>Aston Business School &middot; Aston University</span>
  </div>
</footer>
</body>
</html>
"""

TEXTBOOK_BOX = f"""      <div class="textbook">
        <span class="tb-badge">Syllabus</span>
        <p class="tb-title"><a href="{SG_URL}"><cite>{BOOK}</cite></a></p>
        <p class="tb-meta">ACCA Applied Skills: Corporate and Business Law, English variant (LW-ENG). On-demand two-hour computer-based exam: 45 objective test questions (Section A, 70 marks) and five 6-mark scenario questions (Section B, 30 marks). Pass mark 50%.</p>
        <p>No textbook is needed. Each lecture is mapped to the syllabus learning outcomes, shown as codes such as B1a. ACCA's free technical articles and specimen exam on its LW study resources page are the best further reading. The course teaches English law as examinable for the 2026/27 sittings: law passed by 31 August 2025.</p>
        <p class="tb-note">Changing in 2027: the last LW sittings are in July 2027. From then, ACCA&rsquo;s new qualification replaces LW with K3 Business Law. The map at the bottom of this page shows what carries over.</p>
      </div>
"""

def full_lecture(n):
    yid = YT.get(str(n)); t = LDUR.get(str(n))
    length = f" ({int(round(t / 60))} minutes)" if t else ""
    if yid:
        player = f'<div class="yt"><iframe src="https://www.youtube-nocookie.com/embed/{yid}" title="ACCA LW Lecture {n} full lecture" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div>'
    else:
        player = '<p class="yt-soon">The full lecture video is on its way to YouTube. Until then, the six microteaches and the slides below cover the same ground.</p>'
    return f"""      <h2 class="section-heading">Full lecture{length}</h2>
      <p>The whole lecture as one narrated video: every topic from the microteaches, taught in more depth with worked examples, then the activities, the case study and exam practice. It has chapters, so you can jump to any topic.</p>
      {player}
"""

def lecture_page(L):
    m = L["meta"]; n = m["n"]; vids = L["videos"]
    out = header(3, f"{NUM} Lecture {n}: {e(m['short'])}", f"{COURSE}, Lecture {n}: {m['title']}. Six two-minute videos with readings and exercises.")
    out += f"""
    <header class="page-header">
      <div class="page-eyebrow"><a href="../../">Teaching</a> &middot; <a href="../">ACCA</a> &middot; <a href="./">{COURSE}</a> &middot; Lecture {n}</div>
      <h1 class="page-title">{e(cap(m['title']))}</h1>
      <p class="page-lede">{e(m['summary'])}</p>
    </header>

    <section class="page-section">
      <div class="reading">
        <span class="tb-badge">Syllabus</span>
        <p>Syllabus learning outcomes {m['ch']}. Week {m['week']}.</p>
      </div>
      <p>Start with the full lecture video, or watch the six microteaches in order. Then try the <a href="#practice">exercises</a> at the end. Each video has quick-check questions: pause it and answer before the reveal.</p>
{full_lecture(n)}
      <p class="download"><a href="slides/{CODE}-Lecture-{n:02d}.pptx" download>Download the lecture slides</a> <span>(PowerPoint, {kb(n)} KB)</span>. The slides have a QR code for each video, so you can follow along on your phone.</p>

      <h2 class="section-heading">Contents</h2>
      <ol class="lesson-index">
"""
    for v in vids:
        vid = v["id"]; slug = vid.replace(".", "-")
        out += f'        <li><a href="#video-{slug}"><span class="li-num">{vid}</span><span><span class="li-title">{e(v["title"])}</span><span class="li-case">{e(v["take"])}</span></span><span class="li-done">{mmss(vid) if has_video(vid) else "Coming soon"}</span></a></li>\n'
    out += f'        <li><a href="#practice"><span class="li-num">Practice</span><span><span class="li-title">Lecture {n} exercises</span><span class="li-case">Interactive questions on everything in this lecture, checked as you go.</span></span><span class="li-done"></span></a></li>\n      </ol>\n    </section>\n'
    for v in vids:
        vid = v["id"]; slug = vid.replace(".", "-")
        if has_video(vid):
            player = f"""<div class="player">
        <video controls playsinline preload="none" poster="posters/{slug}.jpg" width="540" height="960">
          <source src="videos/{slug}.mp4" type="video/mp4">
          Your browser cannot play this video. <a href="videos/{slug}.mp4">Download it instead</a>.
        </video>
      </div>"""
            dur = f" &middot; {mmss(vid)}"
        else:
            player = f'<div class="player placeholder" aria-label="Video coming soon"><span>Video {vid}<br>coming soon</span></div>'
            dur = ""
        out += f"""
    <section class="page-section micro" id="video-{slug}">
      <h2 class="section-heading"><span class="lesson-num">Microteach {vid}{dur}</span>{e(v['title'])}</h2>
      <p class="lesson-case">{e(v['take'])}.</p>
      <p class="micro-reading"><b>Reading:</b> {reading(m, v)}</p>
      {player}
      <details class="script">
        <summary>Read the script</summary>
        {script_html(v)}
      </details>
      <p class="back"><a href="#top">Back to the top</a></p>
    </section>
"""
    out += f"""
    <section class="page-section micro" id="practice">
      <h2 class="section-heading"><span class="lesson-num">Practice</span>Lecture {n} exercises</h2>
      <p class="lesson-case">Calculations, matching, sorting, ordering and multiple-choice questions on this lecture, using the course's running cases.</p>
      <p>Answer each question and press <em>Check answer</em>. A wrong answer tells you which video to rewatch, and you can show the answer if you're stuck. Completed exercises turn green. Your progress is kept on this device. For exam practice, try ACCA's LW specimen exam and practice questions on these syllabus areas.</p>
      <div class="ex" id="acct-ex" data-lecture="{n}"><noscript>These exercises need JavaScript switched on.</noscript></div>
    </section>

    <nav class="page-section lecture-nav" aria-label="Lecture navigation">
"""
    out += f'      <a href="lecture-{n-1:02d}.html">&larr; Lecture {n-1}</a>\n' if n > 1 else '      <a href="./">&larr; Course home</a>\n'
    out += f'      <a href="lecture-{n+1:02d}.html">Lecture {n+1} &rarr;</a>\n' if n < len(LECT) else '      <a href="./">Course home &rarr;</a>\n'
    out += "    </nav>\n"
    return out + FOOT.replace("</body>", '<script src="exercises.js"></script>\n</body>')

PARTS = CFG["parts"]
PLAN = CFG.get("plan", [])
PART_LABEL = ["Part one", "Part two", "Part three", "Part four", "Part five", "Part six"]

def course_index():
    nv = sum(len(L["videos"]) for L in LECT); nex = sum(len(L["ex"]) for L in LECT)
    out = header(3, COURSE, f"A free course in {CFG['desc']}: {len(LECT)} lectures, {nv} two-minute videos and a full narrated video for every lecture.")
    out += f"""
    <header class="page-header">
      <div class="page-eyebrow"><a href="../../">Teaching</a> &middot; <a href="../">ACCA</a></div>
      <h1 class="page-title">{COURSE}</h1>
      <p class="page-lede">{CFG["lede"]} {len(LECT)} lectures and {nv} two-minute videos, with a slide deck and an interactive exercise set for every lecture.</p>
    </header>

    <section class="page-section">
{TEXTBOOK_BOX}
      <p>{CFG["intro"]}</p>
      <h2 class="section-heading">How to study it</h2>
      <ol class="steps">
        <li>Work through the lectures in order. Each one starts with a full narrated lecture video, about forty minutes long.</li>
        <li>Watch the six microteaches. Each is under two minutes, made to be watched on a phone.</li>
        <li>When a video asks a quick-check question, pause it and answer before the reveal.</li>
        <li>Finish each lecture with its exercise set ({nex} questions in all), then ACCA's past exam questions on the same syllabus areas.</li>
      </ol>
      <div class="callout">Every lecture has a full narrated lecture video, six two-minute videos, a slide deck and an interactive exercise set. The videos are narrated with a synthetic voice.</div>

      <h2 class="section-heading">Lectures</h2>
"""
    for i, p in enumerate(PARTS):
        if not any(L["meta"]["part"] == p for L in LECT): continue
        out += f'      <h3 class="part-heading">{PART_LABEL[i]} &middot; {e(p)}</h3>\n      <ol class="lesson-index">\n'
        for L in LECT:
            m = L["meta"]
            if m["part"] != p: continue
            out += f'<li><a href="lecture-{m["n"]:02d}.html" data-acct-lecture="{m["n"]}"><span class="li-num">L{m["n"]}</span><span><span class="li-title">{e(cap(m["title"]))}</span><span class="li-case">{e(m["summary"])} <span class="li-read">Syllabus {m["ch"]}.</span></span></span><span class="li-done">Week {m["week"]}</span></a></li>\n'
        out += "      </ol>\n"
    if len(LECT) < 14:
        out += f'      <p class="yt-soon">Lectures {len(LECT) + 1}&ndash;14 are being made and will appear here as each one is finished. The plan: {", ".join(PLAN[len(LECT):])}.</p>\n'
    out += """
      <h2 class="section-heading">Syllabus map</h2>
      <p>Every lecture with the syllabus learning outcomes it covers.</p>
      <table class="reading-table">
        <thead><tr><th>Week</th><th>Lecture</th><th>Syllabus</th></tr></thead>
        <tbody>
"""
    for L in LECT:
        m = L["meta"]
        out += f'          <tr><td>{m["week"]}</td><td><a href="lecture-{m["n"]:02d}.html">L{m["n"]} {e(m["short"])}</a></td><td>{m["ch"]}</td></tr>\n'
    out += '          <tr class="exam"><td>Exam</td><td>ACCA LW (ENG) exam (on demand, to July 2027)</td><td>All of the above</td></tr>\n'
    out += """        </tbody>
      </table>

      <h2 class="section-heading">From LW to K3 Business Law</h2>
      <p>ACCA is moving to a new qualification. The last LW exams are in July 2027, and from then LW is replaced by K3 Business Law (ENG): a two-hour exam of 50 two-mark objective test questions, with no scenario section. Most of this course carries straight over. This map is based on the K3 study guide for July 2027 to August 2028; check ACCA's current version before you rely on it.</p>
      <table class="reading-table">
        <thead><tr><th>Lectures</th><th>LW areas</th><th>K3 areas</th></tr></thead>
        <tbody>
          <tr><td>L1</td><td>A Legal system</td><td>A Law and the legal system</td></tr>
          <tr><td>L2&ndash;L4</td><td>B1&ndash;B3 Contract</td><td>B Contract law</td></tr>
          <tr><td>L5</td><td>B4 Tort and negligence</td><td>Not in K3</td></tr>
          <tr><td>L6</td><td>C Employment</td><td>C Employment law</td></tr>
          <tr><td>L7</td><td>D1&ndash;D2 Agency, partnerships</td><td>D1 Agency and partnerships</td></tr>
          <tr><td>L8&ndash;L9</td><td>D3&ndash;D4 Companies, formation</td><td>D2&ndash;D3 Corporations, formation and constitution</td></tr>
          <tr><td>L10&ndash;L11</td><td>E Capital and financing</td><td>D4 Capital and financing</td></tr>
          <tr><td>L12&ndash;L13</td><td>F Management and administration</td><td>D5 Management and administration</td></tr>
          <tr><td>L14</td><td>G Insolvency</td><td>E1 Company liquidation (administration less prominent)</td></tr>
          <tr><td>L14</td><td>H Fraudulent behaviour</td><td>F1&ndash;F3, F6 Insider dealing, money laundering, bribery, fraudulent and wrongful trading</td></tr>
          <tr class="exam"><td>New</td><td>Not in LW</td><td>F4 Failure to prevent tax evasion and fraud; F5 Computer misuse and cybercrime; G1 Intellectual property</td></tr>
        </tbody>
      </table>

      <h2 class="section-heading">Lecture slides</h2>
      <p>Each lecture has a PowerPoint deck for a two-hour session, the same material as the full lecture video. Every topic has a QR code that opens its video on your phone, followed by worked examples and an activity, then a case study and exam practice. Model answers are in the speaker notes.</p>
      <ol class="lesson-index">
"""
    for L in LECT:
        m = L["meta"]
        out += f'        <li><a href="slides/{CODE}-Lecture-{m["n"]:02d}.pptx" download><span class="li-num">L{m["n"]}</span><span><span class="li-title">{e(cap(m["title"]))}</span><span class="li-case">PowerPoint, {kb(m["n"])} KB</span></span><span class="li-done">Download</span></a></li>\n'
    out += """      </ol>
    </section>
"""
    return out + FOOT.replace("</body>", '<script src="exercises.js"></script>\n</body>')

def exercises_js():
    eng = open(f"{ROOT}/src/ex_engine.js").read()
    data = {str(L["meta"]["n"]): L["ex"] for L in LECT}
    head = "/* End-of-lecture exercises for " + COURSE + """.
   Each lecture page has <div id="acct-ex" data-lecture="N">. Question types:
   mcq (choose one), match (pair each item), order (put steps in sequence),
   sort (put each item in a category) and num (enter a number).
   Progress is kept in this browser's localStorage. */
(function () {
  "use strict";

  var POOL = {};

  var DATA = """ + json.dumps(data, ensure_ascii=False, indent=1) + ";\n\n"
    return head + eng

os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, "index.html"), "w").write(course_index())
for L in LECT:
    open(os.path.join(OUT, f"lecture-{L['meta']['n']:02d}.html"), "w").write(lecture_page(L))
open(os.path.join(OUT, "exercises.js"), "w").write(exercises_js())
os.makedirs(os.path.join(OUT, "source"), exist_ok=True)
json.dump({str(L["meta"]["n"]): L["content"] for L in LECT}, open(os.path.join(OUT, "source", "content.json"), "w"), indent=1, ensure_ascii=False)
print("ok", len(LECT), "lectures")
