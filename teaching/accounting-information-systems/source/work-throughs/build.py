"""Build the ACCT 360 work-throughs.   python -X utf8 build.py"""
import sys, re, importlib
from pathlib import Path
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import wt_kit as K
AIS = HERE.parents[1]
OUT = AIS / 'work-throughs'
OUT.mkdir(exist_ok=True)
MODEL = (AIS.parent / 'principles-of-accounting/work-throughs/15c.html').read_text(encoding='utf8')
CSS = MODEL[MODEL.index('<style>') + 7:MODEL.index('</style>')] + K.EXTRA_CSS
SCRIPT = MODEL[MODEL.index('<script>'):MODEL.index('</script>') + 9]
esc = K.esc

for n in range(1, 15):
    if (HERE / f'lec{n:02d}.py').exists():
        importlib.import_module(f'lec{n:02d}')

for d in K.DECKS:
    K.timed(d)
    full = f'ACCT 360 Work-Through {d["num"]}: {esc(d["title"])}'
    secs = '\n'.join(f'<section id="s{i}-{s["id"]}"{" class=" + chr(34) + "gold" + chr(34) if s["gold"] else ""}>\n{s["inner"]}\n<aside>{esc(s["aside"])}</aside>\n</section>' for i, s in enumerate(d['slides'], 1))
    (OUT / f'{d["num"].lower()}.html').write_text(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{full} &middot; Andrew Primmer</title>
<meta name="description" content="{full}. {K.html.escape(d["desc"])} A slide-by-slide worked example for ACCT 360 Accounting Information Systems, Lecture {d["lecture"]}.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Titillium+Web:ital,wght@0,400;0,700;0,900;1,400&family=Roboto+Slab:wght@700&display=swap">
<style>{CSS}</style>
</head>
<body>
<div class="wt-bar" role="navigation" aria-label="Deck">
  <a href="./#lecture-{d["lecture"]}">&larr; Work-throughs</a>
  <span class="wt-title">{d["num"]} &middot; {esc(d["title"])}</span>
  <span class="wt-count" aria-live="polite">1 / {len(d["slides"])}</span>
  <button type="button" id="wt-prev" aria-label="Previous">&#8249;</button>
  <button type="button" id="wt-next" aria-label="Next">&#8250;</button>
  <button type="button" id="wt-notes" aria-pressed="false">Notes</button>
</div>
<main class="wt-stage" aria-label="Slides">
<div class="wt-canvas">
{secs}
</div>
</main>
<div class="wt-notes-panel" aria-live="polite"></div>
<p class="wt-help">&larr; &rarr; or click to step &middot; N notes &middot; F full screen</p>
{SCRIPT}
</body>
</html>
''', encoding='utf8', newline='\n')
    print(d['num'], len(d['slides']), 'slides', f'{int(d["secs"]) // 60}:{int(d["secs"]) % 60:02d}', d['title'])
print(len(K.DECKS), 'decks,', sum(len(d['slides']) for d in K.DECKS), 'slides,', round(sum(d['secs'] for d in K.DECKS) / 60), 'minutes')

# ---- index page, and the links from the course pages ----
m = (AIS.parent / 'principles-of-accounting/work-throughs/index.html').read_text(encoding='utf8')
top, foot = m[:m.index('<main class="site-main">')], m[m.index('</main>'):]
DESC = f'{len(K.DECKS)} worked examples for ACCT 360 Accounting Information Systems, three for each lecture, with a full script in the notes.'
top = re.sub(r'<title>.*?</title>', '<title>ACCT 360 work-throughs &middot; Andrew Primmer</title>', top)
top = re.sub(r'(<meta (?:name|property)="(?:og:)?description" content=")[^"]*', lambda x: x[1] + DESC, top)
top = re.sub(r'(<meta property="og:title" content=")[^"]*', r'\1ACCT 360 work-throughs', top)
top = top.replace('../acct211.css', '../ais.css')
top = top.replace('teaching/principles-of-accounting/work-throughs/', 'teaching/accounting-information-systems/work-throughs/')
NAMES = {}
for n in range(1, 15):
    NAMES[n] = re.search(r'page-title">([^<]*)', (AIS / f'lecture-{n:02d}.html').read_text(encoding='utf8'))[1]
lists = ''
for n in range(1, 15):
    lists += f'      <h3 class="part-heading" id="lecture-{n}">Lecture {n} &middot; <a href="../lecture-{n:02d}.html">{NAMES[n]}</a></h3>\n      <ol class="lesson-index">\n'
    for d in (d for d in K.DECKS if d['lecture'] == n):
        lists += f'<li><a href="{d["num"].lower()}.html"><span class="li-num">{d["num"]}</span><span><span class="li-title">{esc(d["title"])}</span><span class="li-case">{esc(d["desc"])}</span></span><span class="li-done">Open</span></a></li>\n'
    lists += '      </ol>\n'
(OUT / 'index.html').write_text(top + f'''<main class="site-main">
  <div class="site-narrow">
    <header class="page-header">
      <div class="page-eyebrow"><a href="../../">Teaching</a> &middot; <a href="../">ACCT 360 Accounting Information Systems</a> &middot; Work-throughs</div>
      <h1 class="page-title">Work-throughs</h1>
      <p class="page-lede">Three slide decks for each lecture. Each one works a single example from start to finish, so you can see every step before you try it yourself.</p>
    </header>
    <section class="page-section">
      <p>The work-throughs follow Kestrel Cycles, the fictional bike wholesaler in the <a href="../erp/">Ledgerline ERP simulator</a>. They use different numbers from the simulator&rsquo;s missions, so you can do the work-through first and then try the mission on your own.</p>
      <h2 class="section-heading">How to use them</h2>
      <ol class="steps">
        <li>Watch that lecture&rsquo;s microteaches first, then open its three decks in order: A, B, then C. Each takes five to eight minutes, plus the time you spend on the &ldquo;pause and try it&rdquo; slides.</li>
        <li>Step through with the arrow keys, a click or a swipe. When a slide says pause and try it, work it out on paper before you move on, because the next click shows the answer.</li>
        <li>Press <b>N</b> or the Notes button to read the explanation that goes with each slide. Press <b>F</b> for full screen.</li>
        <li>Each deck ends with three quick questions and a recap.</li>
      </ol>
      <h2 class="section-heading">Decks by lecture</h2>
{lists}    </section>
  </div>
''' + foot, encoding='utf8', newline='\n')
for n in range(1, 15):
    p = AIS / f'lecture-{n:02d}.html'
    s = p.read_text(encoding='utf8')
    s = re.sub(r'      <p class="download wt-link">.*?</p>\n', '', s)
    links = ', '.join(f'<a href="work-throughs/{d["num"].lower()}.html">{d["num"]} {esc(d["title"]).rstrip(".")}</a>' for d in K.DECKS if d['lecture'] == n)
    i = s.index('</p>\n', s.index('Open the lecture slides')) + 5
    p.write_text(s[:i] + f'      <p class="download wt-link">Work through it: {links}.</p>\n' + s[i:], encoding='utf8', newline='\n')
