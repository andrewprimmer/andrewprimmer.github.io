"""Build the ACCT 360 lecture slide decks as web pages, in the same style as ACCT 211.

Words come from source/lecture-pptx/ (through deck_spec.py) and the speaker notes from the
recording scripts in source/lecture-scripts/. The slide viewer and base styles are read from
the ACCT 211 work-through pages so both courses stay identical in look.

    python build_lecture_decks.py .. [lecture ...]      (run from source/)
"""
import html, os, re, sys
import deck_spec

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '..')
OUT = os.path.join(ROOT, 'lecture-slides')
os.makedirs(os.path.join(OUT, 'qr'), exist_ok=True)
e = html.escape
COURSE = 'Accounting Information Systems'

wt = open(os.path.join(ROOT, '..', 'principles-of-accounting', 'work-throughs', '1a.html'), encoding='utf8').read()
WT_CSS = wt[wt.index('<style>') + 7: wt.index('</style>')]
WT_SCRIPT = wt[wt.index('<script>'): wt.index('</script>') + 9]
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
.quiz .qn { font-size: 80px; width: 120px; }
.qs .quiz { padding: 34px 40px; }
.quiz .mk { flex: none; font-weight: 900; font-size: 30px; color: var(--paper); background: var(--teal); padding: 10px 18px; margin: 0; white-space: nowrap; }

/* ---- ACCT 360 slide types ---- */
.cards { display: grid; grid-template-columns: 1fr 1fr; gap: 30px 56px; flex: 1; align-content: center; }
.cards .oc { align-items: flex-start; padding-top: 22px; }
.cards .oc .n { font-size: 92px; }
.cards .hd { font-weight: 900; font-size: 46px; line-height: 1.08; color: var(--cream); margin: 0 0 8px; }
.cards .tx { font-size: 34px; line-height: 1.3; color: var(--soft); margin: 0; }
.cards.four .hd { font-size: 54px; }
.cards.four .tx { font-size: 38px; }
.cards .sym { width: 190px; height: 120px; flex: none; }
.slipgrid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 40px 40px; flex: 1; align-content: center; }
.slipgrid .receipt { min-height: 230px; padding: 28px 32px; }
.slipgrid .hd { font-weight: 900; font-size: 42px; line-height: 1.05; color: var(--brown); margin: 0; }
.slipgrid .what { font-size: 31px; line-height: 1.3; }
.moves.fl { gap: 26px; }
.moves.fl .move .n { font-size: 130px; }
.moves.fl .hd { font-weight: 900; font-size: 46px; line-height: 1.05; color: var(--cream); margin: 0; min-height: 97px; }
.moves.fl.five .hd { font-size: 39px; min-height: 82px; }
.moves.fl .txt { font-size: 32px; min-height: 172px; }
.moves.fl.five .txt { font-size: 29px; min-height: 190px; }
.moves.fl .arr { font-size: 64px; }
.pan { flex: 1; display: flex; flex-direction: column; gap: 6px; padding: 40px 48px; }
.pan.tight { padding: 26px 48px; }
.pan.tight .li { padding-top: 11px; padding-bottom: 11px; }
.pan.tight .li::before { top: 27px; }
.moves.fl.tall .hd { min-height: 123px; }
.pan.dk { background: var(--deep); border: 5px solid var(--gold); }
.pan .ph { font-weight: 900; font-size: 48px; line-height: 1.05; margin: 0 0 12px; color: var(--brown); }
.pan.dk .ph { color: var(--gold); }
.pan .li { font-size: 37px; line-height: 1.25; margin: 0; padding: 15px 0 15px 50px; position: relative; border-bottom: 2px dashed #DDD2BC; }
.pan.dk .li { border-bottom-color: rgba(188,170,113,0.35); color: var(--cream); }
.pan .li:last-child { border-bottom: none; }
.pan .li::before { content: ''; position: absolute; left: 6px; top: 31px; width: 16px; height: 16px; background: var(--gold); transform: rotate(45deg); }
.big1 { width: 700px; flex: none; align-self: center; padding: 56px 58px; }
.big1 p { font-weight: 900; font-size: 52px; line-height: 1.14; color: var(--brown); margin: 0; }
.ledger.wide td { font-size: 36px; padding: 17px 22px; line-height: 1.2; }
.ledger.mid td { font-size: 33px; padding: 13px 20px; line-height: 1.2; }
.ledger.wide th, .ledger.mid th { font-size: 25px; padding: 13px 20px; }
.ledger td.code { font-family: Consolas, 'Courier New', monospace; font-size: 31px; }
.plan td { font-size: 32px; padding: 10px 20px; }
.plan td:last-child, .plan th:last-child { text-align: right; }
.plan tr.brk td { color: #8A7A6A; font-style: italic; font-weight: 400; }
.lst { margin: 22px 0 0; padding: 0; list-style: none; columns: 2; column-gap: 40px; }
.lst li { padding: 6px 0 6px 40px; position: relative; break-inside: avoid; }
.lst li::before { content: ''; position: absolute; left: 6px; top: 24px; width: 15px; height: 15px; background: var(--rust); transform: rotate(45deg); }
.brkw { flex: 1; display: flex; gap: 90px; align-items: center; }
.brkw .mega { font-size: 420px; }
.brkw .nx { font-size: 44px; line-height: 1.35; color: var(--ink); margin: 0; }
"""

STOP = set('a an the of to in on and or for with by at is are be you your them it its can we our this that how what why from as into than then after before up do does'.split())


def hl(title):
    """Highlight the last word of a title, unless it's a short filler word."""
    w = title.split(' ')
    if len(w) >= 2 and w[-1].lower().strip('?.,') not in STOP:
        return e(' '.join(w[:-1])) + ' <span class="hl">' + e(w[-1]) + '</span>'
    return e(title)


def h2(title, extra=''):
    n = len(title)
    cls = ' xs' if n > 44 else (' sm' if n > 30 else '')
    return f'<h2 class="rise{cls}"{extra}>{hl(title)}</h2>'


def term(t):
    m = re.match(r'^([^:]{2,34}):\s+(.*)$', t)
    return f'<b>{e(m.group(1))}:</b> {e(m.group(2))}' if m else e(t)


SVG = {
    'square': '<rect x="45" y="12" width="100" height="96"/>',
    'arrow': '<path d="M10 60H165M140 36l28 24-28 24" fill="none"/>',
    'circle': '<circle cx="95" cy="60" r="48"/>',
    'open': '<path d="M175 22H20V98H175" fill="none"/>',
    'document': '<path d="M25 14H165V92C130 72 100 122 25 100Z"/>',
    'manual': '<path d="M12 18H178L148 102H42Z"/>',
    'process': '<rect x="15" y="22" width="160" height="76"/>',
    'decision': '<path d="M95 8L178 60 95 112 12 60Z"/>',
    'database': '<path d="M45 26V96C45 116 145 116 145 96V26"/><ellipse cx="95" cy="26" rx="50" ry="17"/>',
    'events': '<circle cx="34" cy="60" r="24"/><circle cx="95" cy="60" r="24"/><circle cx="95" cy="60" r="17"/><circle cx="156" cy="60" r="24" stroke-width="11"/>',
    'activity': '<rect x="15" y="22" width="160" height="76" rx="18"/>',
    'lanes': '<rect x="10" y="12" width="170" height="96"/><path d="M42 12V108M42 60H180" fill="none"/>',
}


def symbol(k):
    return f'<svg class="sym" viewBox="0 0 190 120" fill="#FFFDF6" stroke="#BCAA71" stroke-width="5" aria-hidden="true">{SVG[k]}</svg>'


def table(rows, cls):
    size = sum(max(len(c) for c in r) > 38 for r in rows)
    c = cls or ('wide' if len(rows) <= 6 and size < 3 else 'mid')
    out = [f'<table class="ledger {c}">', '<tr>' + ''.join(f'<th>{e(x)}</th>' for x in rows[0]) + '</tr>']
    code = rows[0][0] == 'Clause'
    for r in rows[1:]:
        tr = ' class="brk"' if r[0] == 'Take a break' else ''
        out.append(f'<tr{tr}>' + ''.join(
            f'<td{" class=lab" if i == 0 and cls != "plan" else (" class=code" if code and i == 2 else "")}>{e(x)}</td>'
            for i, x in enumerate(r)) + '</tr>')
    return '\n'.join(out + ['</table>'])


def ogrid(items):
    return '<div class="ogrid">\n' + '\n'.join(
        f'<div class="oc rise d{min(k, 5)}"><p class="n">{k + 1}</p><p class="t">{e(t)}</p></div>' for k, t in enumerate(items)) + '\n</div>'


def body(s, qr):
    """Return (inner html, gold background?)."""
    k, t = s['kind'], s['title']
    if k == 'cover':
        fs = 150 if len(t) <= 24 else (112 if len(t) <= 40 else 92)
        return f'''<p class="chip rise">ACCT 360 · {e(s['lec'])}</p>
<div style="display:flex;gap:64px;align-items:center;flex:1">
<div style="flex:1;display:flex;flex-direction:column;gap:34px">
<h1 class="rise d1" style="font-size:{fs}px">{hl(t)}</h1>
<p class="read rise d2" style="font-size:36px">{e(s['sub'])}</p>
</div>
<div class="receipt tr drop d3 phone" style="width:500px;flex:none"><p class="meta">{e(s['phone'][0].upper())}</p><p class="amt">6 × 2 min</p><p class="what">{e(' '.join(s['phone'][1:]))}</p></div>
</div>
<div class="footer"><p>ANDREW PRIMMER</p><p class="brand">{COURSE}</p></div>''', False
    if k == 'outcome':
        return f'<p class="chip">Learning outcomes</p>\n<h2>By the end of this lecture <span class="hl">you can</span></h2>\n{ogrid(s["items"])}', False
    if k == 'take':
        return f'<p class="chip">Wrap-up</p>\n{h2(t)}\n{ogrid(s["items"])}', False
    if k == 'plan':
        a, b = t.split(': ', 1)
        ln = '\n'.join(f'<p class="c">{e(x)}</p>' for x in s['card'][1:])
        return f'''<div class="row" style="align-items:stretch">
<div class="col" style="width:520px;flex:none">
<p class="chip">{e(a)}</p>
<h2>{hl(b[0].upper() + b[1:])}</h2>
<div class="checks blk" style="width:auto;margin-top:auto"><p class="h">{e(s['card'][0])}</p>
{ln}</div>
</div>
<div class="paper tb" style="flex:1;align-self:center">{table(s['table'], 'plan')}</div>
</div>''', True
    if k == 'warm':
        ins = '\n'.join(f'<p class="rise d{n + 2}">{e(x)}</p>' for n, x in enumerate(s['ins']))
        return f'''<p class="chip">Warm-up</p>
<h2>Before we start: <span class="hl">think it through</span></h2>
<div class="warm">
<div class="receipt tl drop d1"><p class="meta">THINK ABOUT THIS</p><p class="what">{e(s['q'])}</p></div>
<div class="ins">{ins}</div>
</div>''', True
    if k in ('micro', 'next'):
        steps = '\n'.join(f'<li>{e(x)}</li>' for x in (s['how'][1:] if k == 'micro' else s['how']))
        chip = f"Microteach {s['num']}" if k == 'micro' else 'Before next time'
        mid = f'<p class="next rise d1">{e(s["how"][0])}</p>\n' if k == 'micro' else ''
        end = f'<p class="next rise d2">{e(s["nxt"])}</p>\n' if k == 'next' else ''
        card = (f'<p class="meta">SCAN TO WATCH</p><p class="amt">{e(s["num"])}</p>' if k == 'micro'
                else f'<p class="meta">SCAN FOR THE EXERCISES</p><p class="what">{e(s["count"])}</p>')
        alt = 'the microteach video' if k == 'micro' else 'the exercises'
        frag = '#video-' + s['num'].replace('.', '-') if k == 'micro' else ''
        return f'''<p class="chip">{chip}</p>
<div class="mt">
<div class="mt-l">
{h2(t)}
{mid}<ol class="how rise d2">
{steps}
</ol>
{end}<a class="url" href="https://{e(s['url'])}{frag}" target="_blank" rel="noopener">{e(s['url'])}</a>
</div>
<div class="receipt qr tr drop d2"><img src="qr/{qr}" alt="QR code linking to {alt}">{card}</div>
</div>''', False
    if k == 'break':
        return f'''<p class="chip">Halfway</p>
<div class="brkw">
<div><p class="mega rise">{s['mins']}</p><p class="mega-lbl rise d1">MINUTES</p></div>
<div style="flex:1;display:flex;flex-direction:column;gap:34px">
<h2 class="rise d1">Take <span class="hl">a break</span></h2>
<p class="pause rise d2">PAUSE THE VIDEO HERE</p>
<p class="nx rise d3">When you come back:<br>{'<br>'.join(e(x) for x in s['nxt'])}</p>
</div>
</div>''', True
    if k == 'activity':
        fs = 42 if len(s['prompt']) < 190 else 37
        lst = ('<ul class="lst">' + ''.join(f'<li>{e(x)}</li>' for x in s['items']) + '</ul>') if s['items'] else ''
        if lst: fs = 36
        return f'''<div class="act">
<div class="act-l"><p class="mega rise">{e(s['mins'])}</p><p class="mega-lbl rise d1">MINUTES</p><p class="stamp rise d2">ON YOUR OWN</p></div>
<div class="act-r">
<p class="chip">Activity</p>
{h2(t)}
<div class="paper prompt rise d1" style="font-size:{fs}px">{e(s['prompt'])}{lst}</div>
<p class="pause rise d2">PAUSE AND TRY IT</p>
<p class="share rise d3">Pause the video and write your answer down. Then press play to check it against mine.</p>
</div>
</div>''', True
    if k == 'case':
        qh = '\n'.join(f'<div class="pt rise d{min(n + 1, 5)}" style="padding:14px 0"><p class="n" style="font-size:56px;width:44px">{n + 1}</p><p class="t" style="font-size:38px">{e(q)}</p></div>' for n, q in enumerate(s['qs']))
        fs = 37 if len(s['sit']) < 400 else 34
        return f'''<p class="chip">Case study</p>
{h2(t)}
<div class="case">
<div class="paper rise d1"><h3>The situation</h3><p style="font-size:{fs}px">{e(s['sit'])}</p></div>
<div class="qs2"><p class="h">Your turn</p>
{qh}</div>
</div>''', False
    if k == 'exam':
        rows = '\n'.join(f'<div class="quiz rise d{n + 1}"><p class="qn">Q{n + 1}</p><p class="ask w" style="font-size:{42 if len(q) < 120 else 37}px">{e(q)}</p><p class="mk">{e(m)}</p></div>' for n, (q, m) in enumerate(s['qs']))
        return f'<p class="chip">Exam practice</p>\n<h2>Try it <span class="hl">under exam conditions</span></h2>\n<div class="qs">\n{rows}\n</div>', True
    if k == 'table':
        return f'<p class="chip">At a glance</p>\n{h2(t)}\n<div class="row"><div class="paper tb rise d1" style="flex:1">{table(s["table"], "")}</div></div>', False
    if k == 'flow':
        mv = '\n<p class="arr">→</p>\n'.join(
            f'<div class="move rise d{min(n, 5)}"><p class="n">{n + 1}</p><p class="hd">{e(a)}</p><p class="txt">{e(b)}</p></div>' for n, (a, b) in enumerate(s['items']))
        return f'<p class="chip">Step by step</p>\n{h2(t)}\n<div class="moves fl{" five" if len(s["items"]) == 5 else ""}{" tall" if len(s["items"]) == 5 and max(len(a) for a, _ in s["items"]) > 22 else ""}">\n{mv}\n</div>', False
    if k == 'cards':
        its = s['items']
        if s['sym']:
            c = '\n'.join(f'<div class="oc rise d{min(n, 5)}">{symbol(s["sym"][n])}<div><p class="hd">{e(a)}</p><p class="tx">{e(b)}</p></div></div>' for n, (a, b) in enumerate(its))
        elif len(its) in (3, 6) or (len(its) == 5 and s['i'] % 2):
            r = ['tl', 'tn', 'tr', 'tn', 'tr', 'tl']
            c = '\n'.join(f'<div class="receipt {r[n]} drop d{min(n, 5)}"><p class="meta">{n + 1}</p><p class="hd">{e(a)}</p><p class="what">{e(b)}</p></div>' for n, (a, b) in enumerate(its))
            return f'<p class="chip">Key ideas</p>\n{h2(t)}\n<div class="slipgrid">\n{c}\n</div>', False
        else:
            c = '\n'.join(f'<div class="oc rise d{min(n, 5)}"><p class="n">{n + 1}</p><div><p class="hd">{e(a)}</p><p class="tx">{e(b)}</p></div></div>' for n, (a, b) in enumerate(its))
        return f'<p class="chip">{"Know the symbols" if s["sym"] else "Key ideas"}</p>\n{h2(t)}\n<div class="cards{" four" if len(its) <= 4 else ""}">\n{c}\n</div>', False
    if k == 'versus':
        tight = ' tight' if max(len(s['a'][1]), len(s['b'][1])) > 4 else ''
        p = lambda x, c, d: f'<div class="pan {c}{tight} rise {d}"><p class="ph">{e(x[0])}</p>' + ''.join(f'<p class="li">{e(y)}</p>' for y in x[1]) + '</div>'
        return f'<p class="chip">Side by side</p>\n{h2(t)}\n<div class="row" style="align-items:center"><div style="display:flex;gap:56px;flex:1;align-items:stretch">{p(s["a"], "paper", "d1")}\n{p(s["b"], "dk", "d2")}</div></div>', False
    if k == 'statement':
        pt = '\n'.join(f'<div class="pt rise d{min(n + 1, 5)}"><span class="dot"></span><p class="t" style="font-size:42px">{term(x)}</p></div>' for n, x in enumerate(s['items']))
        return f'<p class="chip">The big idea</p>\n{h2(t)}\n<div class="row"><div class="paper big1 tn drop d1"><p>{e(s["text"])}</p></div><div class="pts">\n{pt}\n</div></div>', False
    raise SystemExit(k)


def build(L):
    script = deck_spec.load_script(ROOT, L)
    secs, title = [], ''
    slides = deck_spec.load(ROOT, L)
    for s in slides:
        i, qr = s['i'], None
        if s.get('pic') is not None:
            qr = f'L{L:02d}-{i:02d}.{s["pic"].ext}'
            open(os.path.join(OUT, 'qr', qr), 'wb').write(s['pic'].blob)
        if s['kind'] == 'cover':
            title = s['title']
        inner, gold = body(s, qr)
        foot = '' if s['kind'] == 'cover' else f'\n<div class="footer"><p>ACCT 360 · LECTURE {L}</p><p class="brand">{COURSE}</p></div>'
        note = f'\n<aside>{e(script[i])}</aside>' if i in script else ''
        secs.append(f'<section id="{"cover" if i == 1 else f"s{i}"}"{" class=gold" if gold else ""} data-kind="{s["kind"]}">\n{inner}{foot}{note}\n</section>')
    nl = '\n'
    page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>ACCT 360 Lecture {L}: {e(title)} &middot; Andrew Primmer</title>
<meta name="description" content="ACCT 360 Accounting Information Systems, Lecture {L} slides: {e(title)}.">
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
  <a href="../lecture-{L:02d}.html">&larr; Lecture {L}</a>
  <span class="wt-title">Lecture {L} &middot; {e(title)}</span>
  <a href="../slides/ACCT360-Lecture-{L:02d}.pptx" download>PowerPoint</a>
  <span class="wt-count" aria-live="polite">1 / {len(secs)}</span>
  <button type="button" id="wt-prev" aria-label="Previous">&#8249;</button>
  <button type="button" id="wt-next" aria-label="Next">&#8250;</button>
  <button type="button" id="wt-notes" aria-pressed="false">Notes</button>
</div>
<main class="wt-stage" aria-label="Slides">
<div class="wt-canvas">
{nl.join(secs)}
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
    return len(secs), title


if __name__ == '__main__':
    for L in [int(a) for a in sys.argv[2:]] or range(1, 15):
        print(L, *build(L))
