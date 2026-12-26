"""Build one slide deck for each capstone class, in the same style as the ACCT 211 and ACCT 360 decks.

    python build_decks.py            (run from source/, after build.py)

Words are in decks_1.py (weeks 1-5), decks_2.py (6-10) and decks_3.py (11-15). Dates are worked out from
SEMESTER below, so a new year needs changes only there. These decks are public: never put the answers to
Cases 2 to 5 in them, on a slide or in the notes."""
import datetime as D, html, os, sys
sys.dont_write_bytecode = True
H = os.path.dirname(os.path.abspath(__file__)); O = os.path.dirname(H); OUT = os.path.join(O, 'class-slides')
AIS = os.path.join(O, '..', 'accounting-information-systems')
sys.path[:0] = [H, os.path.join(AIS, 'source')]
_a = sys.argv; sys.argv = ['x', AIS]
import build_lecture_decks as B
sys.argv = _a
from weeks import WEEKS
import decks_1, decks_2, decks_3
DECKS = decks_1.DECKS + decks_2.DECKS + decks_3.DECKS
e = html.escape
COURSE = 'Accounting Capstone'

# ---- the semester. first = Monday of week 1; brk = Monday of spring break; off = class days with no class.
SEMESTER = dict(name='SPRING 2027', first=D.date(2027, 1, 11), brk=D.date(2027, 3, 8),
                hol=[D.date(2027, 1, 18), D.date(2027, 2, 15)],
                off=[D.date(2027, 1, 18), D.date(2027, 2, 15), D.date(2027, 4, 14)])
DAYS = {1: ('Monday', 'mon', 0), 2: ('Wednesday', 'wed', 2)}

def day(x): return x.strftime('%a %b ') + str(x.day)
def dates(w):
    """Class days for a week, and the date its work is due: the next Monday, or Tuesday after a holiday Monday."""
    S = SEMESTER; m = S['first'] + D.timedelta(7 * (w - 1))
    if m >= S['brk']: m += D.timedelta(7)
    due = m + D.timedelta(7)
    if due == S['brk']: due += D.timedelta(7)
    if due in S['hol']: due += D.timedelta(1)
    return m, m + D.timedelta(DAYS[2][2]), due
def slug(w, c): return f'week-{w:02d}-{DAYS[c][1]}.html'
CLASSES = [(w, c) for w in range(1, 16) for c in (1, 2) if dates(w)[c - 1] not in SEMESTER['off']]

CSS = B.LECTURE_CSS + r"""
/* ---- ACCT 445 class slides ---- */
.cv .what { font-size: 38px; }
.cv .amt { font-size: 84px; line-height: 1; }
.plan.cp td { font-size: 38px; padding: 15px 22px; }
.act-r .prompt { line-height: 1.32; }
.act-l .stamp { font-size: 30px; max-width: 320px; white-space: normal; text-align: center; }
.rv td { font-size: 35px; line-height: 1.22; padding: 15px 20px; vertical-align: middle; }
.rv td:first-child { width: 54%; }
.rv td:last-child { color: var(--teal); font-weight: 700; }
.rv th { font-size: 25px; padding: 12px 20px; }
.duec { width: 600px; flex: none; padding: 40px 44px; }
.duec .li2 { font-size: 36px; line-height: 1.3; margin: 0; padding: 12px 0; border-bottom: 2px dashed #DDD2BC; color: var(--ink); }
.duec .li2:last-child { border-bottom: none; }
.duec .amt { font-size: 62px; line-height: 1.05; }
.sit p + p { margin-top: 4px; }
.nota { font-size: 30px; line-height: 1.35; color: var(--soft); margin: 0; }
"""

def pt(xs, fs=40):
    return '\n'.join(f'<div class="pt rise d{min(n+1,5)}" style="padding:14px 0"><p class="n" style="font-size:56px;width:44px">{n+1}</p><p class="t" style="font-size:{fs}px">{e(q)}</p></div>' for n, q in enumerate(xs))

def body(s, k):
    t = s.get('title', '')
    if k == 'cover':
        fs = 150 if len(t) <= 20 else (118 if len(t) <= 34 else 96)
        return f'''<p class="chip rise">ACCT 445 · Week {s['w']}, {DAYS[s['c']][0]}</p>
<div style="display:flex;gap:64px;align-items:center;flex:1">
<div style="flex:1;display:flex;flex-direction:column;gap:34px">
<h1 class="rise d1" style="font-size:{fs}px">{B.hl(t)}</h1>
<p class="read rise d2" style="font-size:38px">{e(s['sub'])}</p>
</div>
<div class="receipt tr drop d3 phone cv" style="width:500px;flex:none"><p class="meta">{SEMESTER['name']}</p><p class="amt">{e(day(s['date']))}</p><p class="what">In class and on Zoom</p></div>
</div>
<div class="footer"><p>ANDREW PRIMMER</p><p class="brand">{COURSE}</p></div>''', False
    if k == 'outcome':
        return f'<p class="chip">Today</p>\n<h2>By the end of this class <span class="hl">you can</span></h2>\n{B.ogrid(s["items"])}', False
    if k == 'plan':
        rows = ''.join(f'<tr><td>{e(a)}</td><td>{m} min</td></tr>' for a, m in s['rows'])
        return f'''<div class="row" style="align-items:stretch">
<div class="col" style="width:520px;flex:none"><p class="chip">The plan</p><h2>Our 75 <span class="hl">minutes</span></h2>
<div class="checks blk" style="width:auto;margin-top:auto"><p class="h">You will need</p>{''.join(f'<p class="c">{e(x)}</p>' for x in s['need'])}</div></div>
<div class="paper tb" style="flex:1;align-self:center"><table class="ledger plan cp"><tr><th>What we will do</th><th>Time</th></tr>{rows}</table></div>
</div>''', True
    if k == 'warm':
        return f'''<p class="chip">Warm-up</p>
<h2>Before we start: <span class="hl">think it through</span></h2>
<div class="warm">
<div class="receipt tl drop d1"><p class="meta">THINK ABOUT THIS</p><p class="what">{e(s['q'])}</p></div>
<div class="ins"><p class="rise d2">Take two minutes to write down your own answer.</p><p class="rise d3">Compare it with one other person.</p><p class="rise d4">On Zoom, put your answer in the chat. On the recording, pause here.</p></div>
</div>''', True
    if k == 'activity':
        lst = ('<ul class="lst">' + ''.join(f'<li>{e(x)}</li>' for x in s['items']) + '</ul>') if s['items'] else ''
        fs = 35 if lst else (42 if len(s['prompt']) < 190 else 37)
        return f'''<div class="act">
<div class="act-l"><p class="mega rise">{s['mins']}</p><p class="mega-lbl rise d1">MINUTES</p><p class="stamp rise d2">{e(s['who'].upper())}</p></div>
<div class="act-r"><p class="chip">Activity</p>
{B.h2(t)}
<div class="paper prompt rise d1" style="font-size:{fs}px">{e(s['prompt'])}{lst}</div>
<p class="share rise d3">Watching the recording? Pause here and do it on your own before you play on.</p>
</div></div>''', True
    if k == 'discuss':
        return f'<p class="chip">Discuss</p>\n{B.h2(t)}\n<div class="pts">{pt(s["items"], 48 if len(s["items"]) < 4 else 43)}</div>', False
    if k == 'reveal':
        rows = ''.join(f'<tr><td>{e(a)}</td><td><span class="fragment" data-fragment-index="{n}">{e(b)}</span></td></tr>' for n, (a, b) in enumerate(s['rows']))
        return f'<p class="chip">Check yourself</p>\n{B.h2(t)}\n<div class="row"><div class="paper tb rise d1" style="flex:1"><table class="ledger rv"><tr><th>{e(s["head"][0])}</th><th>{e(s["head"][1])}</th></tr>{rows}</table></div></div>', False
    if k == 'case':
        ps = ''.join(f'<p style="font-size:{s["fs"]}px">{e(p)}</p>' for p in s['sit'].split('|'))
        return f'<p class="chip">{e(s["chip"])}</p>\n{B.h2(t)}\n<div class="case"><div class="paper rise d1 sit"><h3>The situation</h3>{ps}</div><div class="qs2"><p class="h">Your turn</p>\n{pt(s["qs"], 38)}</div></div>', False
    if k == 'next':
        steps = '\n'.join(f'<li>{e(x)}</li>' for x in s['prep'])
        due = ''.join(f'<p class="li2">{e(x)}</p>' for x in s['due'])
        fin = f'<p class="li2"><b>Final exam period:</b> learning portfolio</p>' if s['w'] == 15 else ''
        return f'''<p class="chip">Before next time</p>
<div class="mt"><div class="mt-l">
<h2 class="rise sm">{B.hl(s['title'])}</h2>
<ol class="how rise d1">{steps}</ol>
<p class="next rise d2">{e(s['nxt'])}</p>
<a class="url" href="../week-{s['w']:02d}.html">Open the week {s['w']} page: andrewprimmer.com/teaching/accounting-capstone</a>
</div>
<div class="receipt duec tr drop d2"><p class="meta">DUE BY 11:59 P.M.</p><p class="amt">{e(day(s['duedate']))}</p>{due}{fin}</div></div>''', False
    inner, gold = B.body(s, None)
    return inner, gold

def build(i, d):
    w, c = d['w'], d['c']; dt = dates(w)[c - 1]; mo = dates(w)[2]
    assert sum(m for _, m in d['plan']) == 75, (w, c, sum(m for _, m in d['plan']))
    nx = DECKS[i + 1] if i + 1 < len(DECKS) else None
    due = [x for x in WEEKS[w - 1][5] if 'final exam' not in x]
    nxt = 'This was our last class. Thank you.' if not nx else f"Next class, {day(dates(nx['w'])[nx['c'] - 1])}: {nx['title']}"
    if w == 8 and c == 2: nxt = 'Spring break first. ' + nxt
    if nx and nx['w'] > w and (w + 1, 1) not in CLASSES: nxt = f'No class on {day(dates(w + 1)[0])}: holiday. ' + nxt
    if (w, 2) not in CLASSES and c == 1: nxt = f'No class on {day(dates(w)[1])}: assessment day. ' + nxt
    S = [dict(kind='cover', title=d['title'], sub=d['sub'], date=dt, week=WEEKS[w - 1][0], w=w, c=c, note=d['open']),
         dict(kind='outcome', title='', items=d['out'], note='Read the four quickly.|Tell students which one matters most for the work due this week.'),
         dict(kind='plan', rows=d['plan'], need=d['need'], note='Say what will happen and when.|Point out the activities, so people know they will be talking.|Keep an eye on the clock: cut from the discussion slides first, never from the activity.'),
         dict(kind='warm', q=d['warm'][0], note=d['warm'][1])] + d['slides'] + [
         dict(kind='take', title='What to take away', items=d['take'], note='Ask a student to say each one in their own words before you read it out.'),
         dict(kind='next', title='What to do next', prep=d['prep'], due=due, duedate=mo, nxt=nxt, w=w, note='Say the deadline out loud and show where it is on D2L.|Remind them that office hours are on Tuesdays.|Leave the slide up while people pack away, and take questions in the room first and then on Zoom.')]
    out = []
    for n, s in enumerate(S, 1):
        s['i'] = n; s['w'] = w; s['c'] = c; k = s['kind']; inner, gold = body(s, k)
        foot = '' if k == 'cover' else f'\n<div class="footer"><p>ACCT 445 · WEEK {w}, {DAYS[c][0].upper()}</p><p class="brand">{COURSE}</p></div>'
        note = '\n'.join('• ' + x.strip() for x in s['note'].split('|')); assert len(note) > 40, (w, c, n)
        out.append(f'<section id="{"cover" if n == 1 else f"s{n}"}"{" class=gold" if gold else ""} data-kind="{k}">\n{inner}{foot}\n<aside>{e(note)}</aside>\n</section>')
    fn = slug(w, c); nl = '\n'
    page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>ACCT 445 Week {w}, {DAYS[c][0]}: {e(d['title'])} &middot; Andrew Primmer</title>
<meta name="description" content="ACCT 445 Accounting Capstone, week {w} {DAYS[c][0]} slides: {e(d['title'])}.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Titillium+Web:ital,wght@0,400;0,700;0,900;1,400&family=Roboto+Slab:wght@700&display=swap">
<style>
{B.WT_CSS}
{CSS}
</style>
</head>
<body>
<div class="wt-bar" role="navigation" aria-label="Deck">
  <a href="../week-{w:02d}.html">&larr; Week {w}</a>
  <span class="wt-title">{DAYS[c][0]} &middot; {e(d['title'])}</span>
  <span class="wt-count" aria-live="polite">1 / {len(out)}</span>
  <button type="button" id="wt-prev" aria-label="Previous">&#8249;</button>
  <button type="button" id="wt-next" aria-label="Next">&#8250;</button>
  <button type="button" id="wt-notes" aria-pressed="false">Notes</button>
</div>
<main class="wt-stage" aria-label="Slides">
<div class="wt-canvas">
{nl.join(out)}
</div>
</main>
<div class="wt-notes-panel" aria-live="polite"></div>
<p class="wt-help">&larr; &rarr; to move &middot; N notes &middot; F full screen</p>
{B.WT_SCRIPT}
</body>
</html>
'''
    open(os.path.join(OUT, fn), 'w', encoding='utf8', newline='\n').write(page)
    return fn, len(out)

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    assert [(d['w'], d['c']) for d in DECKS] == CLASSES, 'decks do not match the class days'
    tot = 0
    for i, d in enumerate(DECKS):
        fn, n = build(i, d); tot += n
    print(len(DECKS), 'decks', tot, 'slides')
