"""Build the ACCT 211 lecture slide decks as web pages in the work-through style.

Reads source/lecture-pptx/ACCT211-Lecture-NN.pptx (the original PowerPoint lectures) and the
recording scripts in source/lecture-scripts/lecture-NN.txt (the speaker notes), recognises each
slide's type from its shape names, and writes lecture-slides/NN.html plus the QR
code images in lecture-slides/qr/. The page styling and slide viewer are copied
from work-throughs/1a.html so the two sets of decks stay identical in look.

    python build_lecture_decks.py ..      (run from source/, argument = course folder)
"""
import html, os, re, sys
from pptx import Presentation

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '..')
OUT = os.path.join(ROOT, 'lecture-slides')
os.makedirs(os.path.join(OUT, 'qr'), exist_ok=True)
e = html.escape

# Week label for each lecture, from the course page list (Week 8 is the midterm).
WEEK = {n: (n if n <= 7 else n + 1) for n in range(1, 15)}

# ------------------------------------------------------------------ style
wt = open(os.path.join(ROOT, 'work-throughs', '1a.html'), encoding='utf8').read()
WT_CSS = wt[wt.index('<style>') + 7: wt.index('</style>')]
WT_SCRIPT = wt[wt.index('<script>'): wt.index('</script>') + 9]
# Let links on a slide work without also advancing the deck.
WT_SCRIPT = WT_SCRIPT.replace("stage.addEventListener('click',next);",
                              "stage.addEventListener('click',function(e){if(e.target.closest('a'))return;next();});")
assert 'closest' in WT_SCRIPT

LECTURE_CSS = r"""
/* ---- Lecture slide types ---- */
section.gold h2 { line-height: 1.16; }
section.gold h2 .hl { padding: 0 14px; box-decoration-break: clone; -webkit-box-decoration-break: clone; }
.act-r h2 { font-size: 72px; }
.act-r h2.sm { font-size: 62px; }
.act-r h2.xs { font-size: 54px; }
.ledger.big td { font-size: 34px; padding: 12px 20px; }
.ledger.huge td { font-size: 38px; padding: 14px 22px; }
.ledger.huge th { font-size: 28px; padding: 12px 22px; }
.row { display: flex; gap: 64px; flex: 1; align-items: center; min-height: 0; }
.col { display: flex; flex-direction: column; gap: 28px; }
h2.sm { font-size: 72px; }
h2.xs { font-size: 60px; }
.read { font-size: 30px; line-height: 1.35; color: var(--soft); margin: 0; }
.read b { font-family: 'Roboto Slab', Georgia, serif; color: var(--gold); letter-spacing: 0.12em; margin-right: 14px; }
.phone .what { font-size: 34px; }
.phone .amt { font-size: 64px; }

/* numbered cards (outcomes, takeaways) */
.ogrid { display: grid; grid-template-columns: 1fr 1fr; gap: 26px 48px; flex: 1; align-content: center; }
.oc { display: flex; gap: 28px; align-items: center; border-top: 5px solid var(--gold); padding-top: 18px; }
.oc .n { font-weight: 900; font-size: 96px; line-height: 0.85; color: var(--gold); margin: 0; width: 70px; flex: none; }
.oc .t { font-size: 40px; line-height: 1.25; color: var(--cream); margin: 0; }

/* lists of points */
.pts { display: flex; flex-direction: column; flex: 1; justify-content: center; gap: 10px; }
.pts.two { display: grid; grid-template-columns: 1fr 1fr; gap: 18px 56px; align-content: center; }
.pt { display: flex; gap: 34px; align-items: baseline; border-bottom: 3px solid rgba(188,170,113,0.45); padding: 16px 0; }
.pt .n { font-weight: 900; font-size: 80px; line-height: 1; color: var(--gold); margin: 0; width: 64px; flex: none; }
.pt .dot { width: 22px; height: 22px; background: var(--gold); flex: none; transform: rotate(45deg) translateY(-6px); }
.pt .t { font-size: 48px; line-height: 1.2; color: var(--cream); margin: 0; }
.pt .t b { color: var(--gold); font-weight: 900; }
.pts.two .pt .t { font-size: 44px; }
.pts.two .pt { padding: 22px 0; }
.pts.two .pt .n { font-size: 64px; width: 52px; }

/* steps */
.moves .verb.long { font-size: 44px; text-transform: none; line-height: 1.1; }
.moves .arr { font-weight: 900; font-size: 80px; color: var(--gold); margin: 0; flex: none; align-self: center; }

/* definition */
.def { flex: 1; display: flex; gap: 56px; align-items: center; }
.def .paper { width: 1000px; min-height: 420px; padding: 50px 56px; flex: none; display: flex; flex-direction: column; justify-content: center; gap: 16px; }
.def .lbl { font-family: 'Roboto Slab', Georgia, serif; font-weight: 700; font-size: 26px; letter-spacing: 0.16em; color: var(--rust); margin: 0; }
.def .term { font-weight: 900; font-size: 96px; line-height: 0.95; color: var(--brown); margin: 0; }
.def .exp { flex: 1; font-size: 44px; line-height: 1.3; color: var(--cream); margin: 0; align-self: center; }

/* tables on paper */
.paper.tb { padding: 22px 30px 26px; }
.ledger.big th { font-size: 26px; }
.ledger td.lab { font-weight: 700; }
.ledger td.ind { padding-left: 90px; }
.ledger tr.brk td { color: #8A7A6A; font-style: italic; }
.checks { width: 400px; flex: none; background: var(--deep); border: 4px solid var(--gold); padding: 26px 30px; display: flex; flex-direction: column; gap: 14px; }
.checks .h { font-family: 'Roboto Slab', Georgia, serif; font-weight: 700; font-size: 26px; letter-spacing: 0.14em; color: var(--gold); margin: 0; text-transform: uppercase; }
.checks .c { font-size: 28px; line-height: 1.3; color: var(--cream); margin: 0; padding-left: 40px; position: relative; }
.checks .c::before { content: '\2713'; position: absolute; left: 0; color: var(--gold); font-weight: 900; }
.checks .c.plain { padding-left: 0; }
.checks .c.plain::before { content: none; }
.checks.blk .c::before { content: counter(blk); counter-increment: blk; }
.checks.blk { counter-reset: blk; }
.cap { font-family: 'Roboto Slab', Georgia, serif; font-weight: 700; font-size: 32px; color: var(--gold-hi); margin: 0; }

/* worked figures with reveal */
.report .paper { padding: 30px 44px; }
.rl p { font-size: 34px; }
.rl.tot p { font-size: 38px; }
.rl .v.neg { color: var(--rust); }

/* T account */
.tacct { width: 900px; }
.tacct .nm { text-align: center; font-weight: 900; font-size: 44px; color: var(--brown); margin: 0 0 8px; }
.tacct .tt { display: flex; border-top: 6px solid var(--brown); }
.tacct .tt > div { flex: 1; padding: 14px 30px; display: flex; flex-direction: column; gap: 8px; }
.tacct .tt > div:first-child { border-right: 6px solid var(--brown); }
.tacct .tt p { font-family: 'Roboto Slab', Georgia, serif; font-weight: 700; font-size: 40px; margin: 0; color: var(--ink); text-align: right; }
.tacct .bal { margin: 18px 0 0; text-align: center; font-weight: 900; font-size: 40px; color: var(--teal); }

/* activity */
.act { flex: 1; display: flex; gap: 80px; align-items: center; }
.act-l { width: 330px; flex: none; display: flex; flex-direction: column; gap: 18px; align-items: flex-start; }
.act-l .mega { font-size: 300px; }
.act-l .stamp { color: var(--brown); border-color: var(--brown); width: auto; font-size: 34px; margin-top: 20px; }
.act-r { flex: 1; display: flex; flex-direction: column; gap: 30px; }
.prompt { font-size: 40px; line-height: 1.35; }
.share { font-size: 28px; line-height: 1.35; color: var(--ink); margin: 0; }

/* warm-up */
.warm { flex: 1; display: flex; gap: 64px; align-items: center; }
.warm .receipt { width: 980px; flex: none; padding: 40px 48px; }
.warm .receipt .what { font-size: 44px; line-height: 1.3; }
.warm .ins { flex: 1; display: flex; flex-direction: column; gap: 22px; }
.warm .ins p { font-size: 34px; line-height: 1.3; margin: 0; color: var(--ink); border-left: 8px solid var(--brown); padding-left: 22px; }

/* microteach and before next time */
.mt { flex: 1; display: flex; gap: 90px; align-items: center; }
.mt-l { flex: 1; display: flex; flex-direction: column; gap: 26px; }
.how { margin: 0; padding: 0; list-style: none; counter-reset: how; display: flex; flex-direction: column; gap: 12px; }
.how li { counter-increment: how; font-size: 34px; line-height: 1.3; color: var(--cream); padding-left: 66px; position: relative; }
.how li::before { content: counter(how); position: absolute; left: 0; top: -4px; font-weight: 900; font-size: 46px; color: var(--gold); }
.url { font-size: 24px; color: var(--gold); text-decoration: none; word-break: break-all; }
.url:hover { text-decoration: underline; }
.qr { width: 470px; flex: none; align-items: center; padding: 34px 34px 28px; }
.qr img { width: 360px; height: 360px; image-rendering: pixelated; display: block; }
.qr .meta { margin-top: 10px; }
.qr .amt { font-size: 72px; }

/* case study */
.case { flex: 1; display: flex; gap: 56px; align-items: stretch; min-height: 0; }
.case .paper { width: 940px; flex: none; display: flex; flex-direction: column; gap: 14px; }
.case .paper h3 { font-family: 'Roboto Slab', Georgia, serif; font-weight: 700; font-size: 28px; letter-spacing: 0.12em; text-transform: uppercase; color: var(--rust); margin: 0; }
.case .paper p { font-size: 36px; line-height: 1.4; color: var(--ink); margin: 0; }
.case .qs2 { flex: 1; display: flex; flex-direction: column; gap: 10px; justify-content: center; }
.case .qs2 .h { font-family: 'Roboto Slab', Georgia, serif; font-weight: 700; font-size: 28px; color: var(--gold); margin: 0 0 6px; letter-spacing: 0.1em; text-transform: uppercase; }

/* exam practice */
.quiz .ask.w { width: auto; flex: 1; }
.quiz .qn { font-size: 80px; width: 90px; }
.qs .quiz { padding: 34px 40px; }
.quiz .mk { flex: none; font-weight: 900; font-size: 30px; color: var(--paper); background: var(--teal); padding: 10px 18px; margin: 0; white-space: nowrap; }
"""

# ------------------------------------------------------------------ helpers
STOP = set('a an the of to in on and or for with by at is are be you your them it its can we our this that how what why from as into than then after before up do does'.split())


def hl(title):
    """Highlight the last word of a title, unless it's a short filler word."""
    words = title.split(' ')
    if len(words) >= 2 and words[-1].lower().strip('?.,') not in STOP:
        return e(' '.join(words[:-1])) + ' <span class="hl">' + e(words[-1]) + '</span>'
    return e(title)


def h2(title, extra=''):
    n = len(title)
    cls = ' class="xs"' if n > 44 else (' class="sm"' if n > 30 else '')
    return f'<h2{cls}{extra}>{hl(title)}</h2>'


def term(t):
    """'Term: rest' -> bold term."""
    m = re.match(r'^([^:]{2,26}):\s+(.*)$', t)
    if m:
        return f'<b>{e(m.group(1))}:</b> {e(m.group(2))}'
    return e(t)


def num(v):
    return bool(re.match(r'^[\(\-–−+]?[$]?[\d,]+(\.\d+)?\)?%?$', v.strip()))


# The course is asynchronous: students watch the recorded lecture alone. The original decks were
# written for a live room, so their in-room instructions are swapped for solo ones here.
ASYNC = {
    'Bring your phone': 'Six microteaches',
    'Six two-minute videos, one QR code each': 'Pause the lecture to watch each two-minute video',
    'Watch the video on your phone': 'Pause and watch the microteach',
    'Activity in pairs': 'Try the activity on your own',
    'Talk with the person next to you for two minutes.': 'Pause the video and give yourself two minutes.',
    'Be ready to share one answer with the room.': 'Write your answer down, then press play.',
    "We'll come back to your answers during the lecture.": "We'll come back to your answer during the lecture.",
    'Watch it on your phone': 'Pause the lecture and watch it',
    'Scan the code with your phone camera.': 'Scan the code, or open the link below.',
    'Watch the video. Use headphones or keep the sound low.': 'Watch the video, then come back and press play.',
    'In pairs': 'On your own',
    'Be ready to share': 'Pause and try it',
    "Write down your answer, compare it with your partner's, and agree on one to share with the room.":
        'Pause the video and write your answer down. Then press play to check it against mine.',
    'In your group': 'Your turn',
}


def load_script(L):
    """Recording script for lecture L: {slide number: text}, from source/lecture-scripts."""
    path = os.path.join(ROOT, 'source', 'lecture-scripts', f'lecture-{L:02d}.txt')
    raw = open(path, encoding='utf8').read()
    return {int(m.group(1)): m.group(2).strip()
            for m in re.finditer(r'^== Slide (\d+) .*?==\n(.*?)(?=^== Slide |\Z)', raw, re.S | re.M)}


def neg(v):
    return v.strip().startswith('(')


class S:
    """One pptx slide, unpacked."""

    def __init__(self, slide):
        self.slide = slide
        self.names = [sh.name for sh in slide.shapes]
        self.texts = []
        self.table = None
        self.pic = None
        self.title = None
        for sh in slide.shapes:
            if sh.name.startswith('Slide Number'):
                continue
            if sh.has_table:
                self.table = [[c.text for c in r.cells] for r in sh.table.rows]
            elif sh.shape_type == 13:
                self.pic = sh.image
            elif sh.has_text_frame and sh.text_frame.text.strip():
                lines = [ASYNC.get(p.text.strip(), p.text) for p in sh.text_frame.paragraphs if p.text.strip()]
                if self.title is None and sh.is_placeholder and sh.top < 914400:
                    self.title = '\n'.join(lines)
                else:
                    self.texts.append((sh, lines))
        self.notes = slide.notes_slide.notes_text_frame.text.strip() if slide.has_notes_slide else ''

    def has(self, prefix):
        return any(n == prefix or n.startswith(prefix + '-') for n in self.names)

    def items(self):
        """Body texts that are not just a digit (the number badges)."""
        return [' '.join(l) for sh, l in self.texts if not re.fullmatch(r'\d+', ' '.join(l))]

    def kind(self, last):
        if self.has('phone-card'): return 'cover'
        if self.has('qr-card'): return 'next' if last else 'micro'
        for k in ('outcome', 'block-card', 'warmup-q', 'minutes', 'rule-card', 'work-card', 'key-card',
                  'situation', 'exam', 'take', 'step', 'item'):
            if self.has(k): return k
        if 'Shape 2' in self.names: return 'tacct'
        if self.table: return 'compare'
        return 'unknown'


# ------------------------------------------------------------------ slide builders
def table_html(rows, header=True, jrnl=False, big=False):
    out = [f'<table class="ledger{" big" if big else ""}">']
    body = rows
    if header:
        out.append('<tr>' + ''.join(f'<th{" class=r" if i and jrnl else ""}>{e(c)}</th>' for i, c in enumerate(rows[0])) + '</tr>')
        body = rows[1:]
    for r in body:
        brk = ' class="brk"' if r[0].strip().lower() == 'break' else ''
        cells = []
        for i, c in enumerate(r):
            cls = []
            if i == 0:
                cls.append('lab' if not jrnl else '')
                if jrnl and len(r) == 3 and not r[1].strip() and r[2].strip():
                    cls.append('ind')
            elif num(c) or (jrnl and i):
                cls.append('r')
                if neg(c): cls.append('neg')
            cl = ' '.join(x for x in cls if x)
            cells.append(f'<td{" class=\"" + cl + "\"" if cl else ""}>{e(c)}</td>')
        out.append(f'<tr{brk}>' + ''.join(cells) + '</tr>')
    out.append('</table>')
    return '\n'.join(out)


def split_title(t):
    """'June 1 · Buy insurance' -> ('June 1', 'Buy insurance'); 'Activity: X' -> ('Activity', 'X')."""
    for sep in (' · ', ': '):
        if sep in t:
            a, b = t.split(sep, 1)
            if len(a) <= 26:
                return a, b[0].upper() + b[1:]
    return None, t


def build_slide(s, kind, L, idx, qrname):
    tl = s.title or ''
    gold = False
    body = ''
    if kind == 'cover':
        lec, title, read, phone = [' '.join(l) if i != 3 else l for i, (sh, l) in enumerate(s.texts[:4])]
        fs = 150 if len(title) <= 24 else (120 if len(title) <= 40 else 96)
        read = re.sub(r'^Read:\s*', '', read)
        body = f'''<p class="chip rise">ACCT 211 · Week {WEEK[L]} · {e(lec)}</p>
<div style="display:flex;gap:64px;align-items:center;flex:1">
<div style="flex:1;display:flex;flex-direction:column;gap:34px">
<h1 class="rise d1" style="font-size:{fs}px">{hl(title)}</h1>
<p class="read rise d2"><b>READ</b>{e(read)}</p>
</div>
<div class="receipt tr drop d3 phone" style="width:500px;flex:none"><p class="meta">{e(phone[0].upper())}</p><p class="amt">6 × 2 min</p><p class="what">{e(' '.join(phone[1:]))}</p></div>
</div>
<div class="footer"><p>ANDREW PRIMMER · NORTH STAR MUTUAL SCHOOL OF BUSINESS</p><p class="brand">Southwest Minnesota State University</p></div>'''
        return body, False, 'cover'
    if kind == 'outcome':
        its = s.items()
        cards = '\n'.join(f'<div class="oc rise d{min(i,5)}"><p class="n">{i+1}</p><p class="t">{e(t)}</p></div>' for i, t in enumerate(its))
        body = f'<p class="chip">Learning outcomes</p>\n<h2>By the end of this lecture <span class="hl">you can</span></h2>\n<div class="ogrid">\n{cards}\n</div>'
    elif kind == 'take':
        its = s.items()
        cards = '\n'.join(f'<div class="oc rise d{min(i,5)}"><p class="n">{i+1}</p><p class="t">{e(t)}</p></div>' for i, t in enumerate(its))
        body = f'<p class="chip">Wrap-up</p>\n{h2(tl)}\n<div class="ogrid">\n{cards}\n</div>'
    elif kind == 'block-card':
        a, b = split_title(tl)
        card = s.texts[0][1]
        lines = '\n'.join(f'<p class="c">{e(x)}</p>' for x in card[1:])
        body = f'''<div class="row" style="align-items:stretch">
<div class="col" style="width:520px;flex:none">
<p class="chip">{e(a or 'Plan')}</p>
<h2>{hl(b)}</h2>
<div class="checks blk" style="width:auto;margin-top:auto"><p class="h">{e(card[0])}</p>
{lines}</div>
</div>
<div class="paper tb" style="flex:1;align-self:center">{table_html(s.table, jrnl=False)}</div>
</div>'''
        gold = True
    elif kind == 'warmup-q':
        q = ' '.join(s.texts[0][1])
        ins = '\n'.join(f'<p class="rise d{i+2}">{e(x)}</p>' for i, x in enumerate(s.texts[1][1]))
        body = f'''<p class="chip">Warm-up</p>
<h2>Before we start: <span class="hl">think it through</span></h2>
<div class="warm">
<div class="receipt tl drop d1"><p class="meta">THINK ABOUT THIS</p><p class="what">{e(q)}</p></div>
<div class="ins">{ins}</div>
</div>'''
        gold = True
    elif kind in ('micro', 'next'):
        tx = [l for sh, l in s.texts]
        if kind == 'micro':
            chip, title, how, url, scan = tx[0][0], tx[1][0], tx[2], tx[3][0], tx[4]
            steps = '\n'.join(f'<li>{e(x)}</li>' for x in how[1:])
            chip = re.sub(r'\s+·\s+', ' · ', chip)
            body = f'''<p class="chip">{e(chip)}</p>
<div class="mt">
<div class="mt-l">
<h2 class="rise">{hl(title)}</h2>
<p class="next rise d1">{e(how[0])}</p>
<ol class="how rise d2">
{steps}
</ol>
<a class="url" href="https://{e(url)}" target="_blank" rel="noopener">{e(url)}</a>
</div>
<div class="receipt qr tr drop d2"><img src="qr/{qrname}" alt="QR code linking to the microteach video"><p class="meta">{e(scan[0].upper())}</p><p class="amt">{e(scan[1] if len(scan) > 1 else '')}</p></div>
</div>'''
        else:
            title, lst = tx[0][0], tx[1]
            nxt = next((l[0] for l in tx[2:] if l[0].startswith('Next')), '')
            scan = next(l for l in tx[2:] if l[0].startswith('Scan'))
            url = next(l[0] for l in tx[2:] if 'andrewprimmer.com' in l[0])
            steps = '\n'.join(f'<li>{e(x)}</li>' for x in lst[1:])
            body = f'''<p class="chip">{e(title)}</p>
<div class="mt">
<div class="mt-l">
<h2 class="rise">{hl(lst[0])}</h2>
<ol class="how rise d1">
{steps}
</ol>
{(chr(60)+"p class=\"next rise d2\">"+e(nxt)+"</p>") if nxt else ""}
<a class="url" href="https://{e(url)}" target="_blank" rel="noopener">{e(url)}</a>
</div>
<div class="receipt qr tr drop d2"><img src="qr/{qrname}" alt="QR code linking to the exercises"><p class="meta">{e(' '.join(scan).upper())}</p></div>
</div>'''
    elif kind == 'minutes':
        a, b = split_title(tl)
        tx = [l for sh, l in s.texts]
        mins, word, who, prompt, share = tx[0][0], tx[1][0], tx[2][0], ' '.join(tx[3]), tx[4]
        fs = 40 if len(prompt) < 200 else 34
        body = f'''<div class="act">
<div class="act-l"><p class="mega rise">{e(mins)}</p><p class="mega-lbl rise d1">{e(word.upper())}</p><p class="stamp rise d2">{e(who.upper())}</p></div>
<div class="act-r">
<p class="chip">{e(a or 'Activity')}</p>
{h2(b)}
<div class="paper prompt rise d1" style="font-size:{fs}px">{e(prompt)}</div>
<p class="pause rise d2">{e(share[0].upper())}</p>
<p class="share rise d3">{e(' '.join(share[1:]))}</p>
</div>
</div>'''
        gold = True
    elif kind == 'rule-card':
        a, b = split_title(tl)
        card = None
        cap = []
        for sh, l in s.texts:
            if l and l[0] == 'Check':
                card = l
            else:
                cap.append(' '.join(l))
        checks = '\n'.join(f'<p class="c">{e(x)}</p>' for x in card[1:])
        capt = ''.join(f'\n<p class="cap rise d2">{e(c)}</p>' for c in cap)
        big = len(s.table) <= 5
        body = f'''<p class="chip">{e(a or 'Journal entry')}</p>
{h2(b)}
<div class="row" style="align-items:flex-start">
<div class="col" style="flex:1">
<div class="paper tb rise d1">{table_html(s.table, jrnl=True, big=big)}</div>{capt}
</div>
<div class="checks rise d2"><p class="h">{e(card[0])}</p>
{checks}</div>
</div>'''
    elif kind == 'work-card':
        a, b = split_title(tl)
        card = None
        cap = []
        for sh, l in s.texts:
            if l and l[0].startswith('Work it through'):
                card = l
            else:
                cap.append(' '.join(l))
        lines = []
        rows = s.table
        lastlab = rows[-1][0].strip().lower()
        tot = len(rows) >= 3 and re.match(r'^(net |total|book value|ending|gross profit|balance|adjusted|carrying|cost of goods sold|=)', lastlab)
        for i, r in enumerate(rows):
            lab, val = r[0], r[-1]
            cls = 'rl'
            if tot and i == len(rows) - 1: cls += ' tot'
            ind = ' ind' if lab.startswith(('Less', 'Add', 'Plus', 'Minus')) else ''
            vcls = 'v fragment' + (' neg' if neg(val) else '')
            lines.append(f'<div class="{cls}{ind}"><p>{e(lab)}</p><p class="{vcls}">{e(val)}</p></div>')
        h3 = f'<h3>{e(cap[0])}</h3>\n' if cap else ''
        body = f'''<p class="chip">{e(a or 'Work it through')}</p>
{h2(b)}
<div class="row" style="align-items:flex-start">
<div class="report" style="flex:1"><div class="paper rise d1">
{h3}{chr(10).join(lines)}
</div></div>
<div class="checks rise d2"><p class="h">{e(card[0])}</p>
<p class="c plain">{e(' '.join(card[1:]))}</p>
<p class="c plain" style="color:var(--gold)">Click to reveal each figure.</p></div>
</div>'''
    elif kind == 'key-card':
        tx = [l for sh, l in s.texts]
        lbl, trm, exp = tx[0][0], ' '.join(tx[1]), ' '.join(tx[2])
        fs = 96 if len(trm) <= 22 else 72
        body = f'''<p class="chip">{e(lbl.title())}</p>
{h2(tl)}
<div class="def">
<div class="paper rise d1"><p class="lbl">{e(lbl)}</p><p class="term" style="font-size:{fs}px">{e(trm)}</p></div>
<p class="exp rise d2">{e(exp)}</p>
</div>'''
    elif kind == 'compare':
        hdr = not s.table[0][0].strip() or len(s.table[0]) >= 3
        chip = 'Compare' if re.search(r' versus | vs |differ|which|compar', tl.lower()) else 'At a glance'
        tb = table_html(s.table, header=hdr, big=True)
        if len(s.table) <= 5: tb = tb.replace('class="ledger big"', 'class="ledger huge"', 1)
        body = f'''<p class="chip">{chip}</p>
{h2(tl)}
<div class="row"><div class="paper tb rise d1" style="flex:1">{tb}</div></div>'''
    elif kind == 'tacct':
        tx = [l for sh, l in s.texts]
        nm, left, right, bal = tx[0][0], tx[1], tx[2], ' '.join(tx[3]) if len(tx) > 3 else ''
        L_ = ''.join(f'<p>{e(x)}</p>' for x in left)
        R_ = ''.join(f'<p>{e(x)}</p>' for x in right)
        a, b = split_title(tl)
        body = f'''<p class="chip">{e(a or 'Post it')}</p>
{h2(b)}
<div class="row" style="justify-content:center">
<div class="paper tacct rise d1"><p class="nm">{e(nm)}</p><div class="tt"><div>{L_}</div><div>{R_}</div></div><p class="bal fragment">{e(bal)}</p></div>
</div>'''
    elif kind == 'situation':
        a, b = split_title(tl)
        sit = s.texts[0][1]
        rest = s.items()[1:]
        grp, qs = rest[0], rest[1:]
        qh = '\n'.join(f'<div class="pt rise d{min(i+1,5)}" style="padding:14px 0"><p class="n" style="font-size:56px;width:44px">{i+1}</p><p class="t" style="font-size:38px">{e(q)}</p></div>' for i, q in enumerate(qs))
        fs = 36 if len(' '.join(sit[1:])) < 330 else (32 if len(' '.join(sit[1:])) < 480 else 29)
        body = f'''<p class="chip">{e(a or 'Case study')}</p>
{h2(b)}
<div class="case">
<div class="paper rise d1"><h3>{e(sit[0])}</h3><p style="font-size:{fs}px">{e(' '.join(sit[1:]))}</p></div>
<div class="qs2"><p class="h">{e(grp)}</p>
{qh}</div>
</div>'''
    elif kind == 'exam':
        tx = [' '.join(l) for sh, l in s.texts]
        rows = []
        for i in range(0, len(tx) - 2, 3):
            q, ask, mk = tx[i], tx[i + 1], tx[i + 2]
            rows.append(f'<div class="quiz rise d{i//3+1}"><p class="qn">{e(q)}</p><p class="ask w" style="font-size:{42 if len(ask) < 120 else 36}px">{e(ask)}</p><p class="mk">{e(mk)}</p></div>')
        body = f'''<p class="chip">Exam practice</p>
<h2>Try it <span class="hl">under exam conditions</span></h2>
<div class="qs">
{chr(10).join(rows)}
</div>'''
        gold = True
    elif kind == 'step':
        its = s.items()
        moves = []
        for i, t in enumerate(its):
            long_ = ' long' if len(t) > 12 else ''
            moves.append(f'<div class="move rise d{min(i,5)}"><p class="n" style="font-size:{180 if len(its) <= 3 else 150}px">{i+1}</p><p class="verb{long_}">{e(t)}</p></div>')
        sep = '\n<p class="arr">→</p>\n' if 'arrow-1' in s.names else '\n'
        body = f'''<p class="chip">Step by step</p>
{h2(tl)}
<div class="moves">
{sep.join(moves)}
</div>'''
    elif kind == 'item':
        its = s.items()
        numbered = s.has('num')
        two = len(its) > 3
        rows = []
        for i, t in enumerate(its):
            mark = f'<p class="n">{i+1}</p>' if numbered else '<span class="dot"></span>'
            rows.append(f'<div class="pt rise d{min(i,5)}">{mark}<p class="t">{term(t)}</p></div>')
        a, b = split_title(tl)
        body = f'''<p class="chip">{e(a) if a else 'Key ideas'}</p>
{h2(b)}
<div class="pts{' two' if two else ''}">
{chr(10).join(rows)}
</div>'''
    else:
        raise SystemExit(f'Unknown slide type in lecture {L}, slide {idx}: {s.names}')
    return body, gold, None


def build(L):
    src = os.path.join(ROOT, 'source', 'lecture-pptx', f'ACCT211-Lecture-{L:02d}.pptx')
    prs = Presentation(src)
    slides = list(prs.slides)
    script = load_script(L)
    secs = []
    title = None
    for i, sl in enumerate(slides, 1):
        s = S(sl)
        kind = s.kind(i == len(slides))
        if kind == 'unknown':
            raise SystemExit(f'Unknown slide type: lecture {L} slide {i} {s.names}')
        qrname = None
        if s.pic is not None:
            qrname = f'L{L:02d}-{i:02d}.{s.pic.ext}'
            with open(os.path.join(OUT, 'qr', qrname), 'wb') as fh:
                fh.write(s.pic.blob)
        if kind == 'cover':
            title = ' '.join(s.texts[1][1])
        body, gold, sid = build_slide(s, kind, L, i, qrname)
        foot = '' if kind == 'cover' else f'\n<div class="footer"><p>ACCT 211 · LECTURE {L}</p><p class="brand">SMSU</p></div>'
        cls = ' class="gold"' if gold else ''
        sid = sid or f's{i}'
        s.notes = script.get(i, s.notes)
        notes = f'\n<aside>{e(s.notes)}</aside>' if s.notes else ''
        secs.append(f'<section id="{sid}"{cls} data-kind="{kind}">\n{body}{foot}{notes}\n</section>')
    n = len(secs)
    page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>ACCT 211 Lecture {L}: {e(title)} &middot; Andrew Primmer</title>
<meta name="description" content="ACCT 211 Principles of Accounting I, Week {WEEK[L]} lecture slides: {e(title)}.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Titillium+Web:ital,wght@0,400;0,700;0,900;1,400&family=Roboto+Slab:wght@700&display=swap">
<style>
{WT_CSS}
{LECTURE_CSS}
</style>
</head>
<body>
<div class="wt-bar" role="navigation" aria-label="Deck">
  <a href="../lecture-{L:02d}.html#lecture">&larr; Week {WEEK[L]}</a>
  <span class="wt-title">Lecture {L} &middot; {e(title)}</span>
  <a href="../slides/ACCT211-Lecture-{L:02d}.pptx" download>PowerPoint</a>
  <span class="wt-count" aria-live="polite">1 / {n}</span>
  <button type="button" id="wt-prev" aria-label="Previous">&#8249;</button>
  <button type="button" id="wt-next" aria-label="Next">&#8250;</button>
  <button type="button" id="wt-notes" aria-pressed="false">Notes</button>
</div>
<main class="wt-stage" aria-label="Slides">
<div class="wt-canvas">
{chr(10).join(secs)}
</div>
</main>
<div class="wt-notes-panel" aria-live="polite"></div>
<p class="wt-help">&larr; &rarr; to move &middot; N notes &middot; F full screen</p>
{WT_SCRIPT}
</body>
</html>
'''
    with open(os.path.join(OUT, f'{L:02d}.html'), 'w', encoding='utf8', newline='\n') as fh:
        fh.write(page)
    return title, n


if __name__ == '__main__':
    for L in range(1, 15):
        t, n = build(L)
        print(L, n, t)
