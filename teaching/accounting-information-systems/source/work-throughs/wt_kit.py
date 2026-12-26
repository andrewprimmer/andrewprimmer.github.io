"""Slide kit for the ACCT 360 work-throughs. Same look as the ACCT 211 ones.

Content files (lec01.py ...) call deck(...) then one function per slide. In any text:
  *word* = highlighted in a headline, bold elsewhere      ?text at the start of a table cell = click to reveal
The last argument of every slide is the recording script. Time stamps are worked out from its length.
"""
import re, html

DECKS = []
WPM = 145


def esc(t):
    return html.escape(t, quote=False)


def rich(t, cls='b'):
    t = esc(t)
    if cls == 'hl':
        return re.sub(r'\*(.+?)\*', r'<span class="hl">\1</span>', t)
    return re.sub(r'\*(.+?)\*', r'<b>\1</b>', t)


def deck(num, title, mts, desc):
    DECKS.append(dict(num=num, lecture=int(num[:-1]), title=title, mts=mts, desc=desc, slides=[]))


def add(name, inner, script, gold=False, foot=None):
    d = DECKS[-1]
    f = foot or (f'ACCT 360 · WORK-THROUGH {d["num"]}', 'SMSU')
    d['slides'].append(dict(id=name, gold=gold, script=re.sub(r'[ \t]*\n[ \t]*', '\n', script.strip()), inner=inner +
        f'\n<div class="footer"><p>{esc(f[0])}</p><p class="brand">{esc(f[1])}</p></div>'))


def head(chip, h2, pause=False):
    p = '\n<p class="pause">PAUSE + TRY IT</p>' if pause else ''
    return f'<p class="chip">{esc(chip)}</p>\n<h2>{rich(h2, "hl")}</h2>{p}\n'


def notep(note, pause=False):
    """The line under a slide. On a try-it slide it waits for a click, so it can't give the answer away."""
    return f'\n<p class="body wt-line{" fragment" if pause else ""}">{rich(note)}</p>' if note else ''


def cover(h1, sub, cards, script):
    d = DECKS[-1]
    rec = ''.join(f'<div class="receipt {t} drop {dl}" style="width:470px{m}"><p class="meta">{esc(a)}</p><p class="amt"{sz(b)}>{esc(b)}</p></div>\n'
                  for (a, b), t, dl, m in zip(cards, ('tl', 'tr', 'tn'), ('d2', 'd3', 'd4'), ('', ';margin-right:60px', ';margin-right:20px')))
    add('cover', f'''<p class="chip rise">ACCT 360 · Lecture {d["lecture"]} · Work-Through {d["num"]}</p>
<div style="display:flex;gap:48px;align-items:center;flex:1">
<div style="width:1060px;flex:none;display:flex;flex-direction:column;gap:30px">
<h1 class="rise d1">{rich(h1, "hl")}</h1>
<p class="body rise d2 wt-sub">{esc(sub)}</p>
</div>
<div style="flex:1;display:flex;flex-direction:column;gap:22px;align-items:flex-end">
{rec}</div>
</div>''', script, foot=('ANDREW PRIMMER · NORTH STAR MUTUAL SCHOOL OF BUSINESS', 'Southwest Minnesota State University'))


def sz(t):
    n = len(t)
    return '' if n <= 13 else f' style="font-size:{44 if n <= 17 else 36}px"'


def plan(h2, moves, script):
    m = ''.join(f'<div class="move rise d{i}"><p class="n">{i + 1}</p><p class="verb">{esc(v)}</p><p class="txt">{esc(t)}</p><p class="ref">{esc(r)}</p></div>\n'
                for i, (v, t, r) in enumerate(moves))
    add('plan', head('The game plan', h2) + f'<div class="moves">\n{m}</div>\n<p class="pause rise d3">SEE “PAUSE + TRY”? STOP THE VIDEO AND HAVE A GO</p>', script)


def cell(c, tag, al):
    c = c.strip()
    cl = {'r': 'r', 'c': 'c', 'l': ''}[al]
    if c.startswith('>'):
        c, cl = c[1:].strip(), (cl + ' cr').strip()
    if c.startswith('?'):
        x = f'<span class="fragment rv">{rich(c[1:])}</span>'
    else:
        x = rich(c)
    return f'<{tag}{f" class={chr(34)}{cl}{chr(34)}" if cl else ""}>{x}</{tag}>'


def rows_html(rows, al):
    out = []
    for i, r in enumerate(r.strip() for r in rows.strip().split('\n')):
        k = ''
        if i and r[0] in '=^':
            k, r = {'=': ' class="tot"', '^': ' class="gap"'}[r[0]], r[1:]
        cs = r.split('|')
        assert len(cs) == len(al), (DECKS[-1]['num'], r, al)
        out.append(f'<tr{k}>' + ''.join(cell(c, 'td' if i else 'th', a) for c, a in zip(cs, al)) + '</tr>')
    return '\n'.join(out)


def fit(rows, h2, pause, note, font=0, extra=0):
    """Row size for a table, from the space that is left on the slide."""
    n = len(rows.strip().split('\n'))
    free = 818 - 54 - 36 - (86 if len(h2) <= 44 else 172) - (82 if pause else 0) - 36 - (90 if note else 0) - 60 - extra
    rh = max(44, min(84, free / n))
    f = font or max(25, min(36, rh * 0.5))
    return f' style="--rf:{f:.0f}px;--rp:{max(3, (rh - f * 1.45) / 2):.0f}px"'


def tab(chip, h2, al, rows, script, note='', size=0, pause=False, gold=False):
    add('table', head(chip, h2, pause) + f'<div class="paper rise">\n<table class="ledger wtfit"{fit(rows, h2, pause, note, size)}>\n{rows_html(rows, al)}\n</table>\n</div>' + notep(note, pause), script, gold)


def two(chip, h2, a, b, script, note='', size=0, pause=False):
    """Two tables side by side: a and b are (heading, alignment, rows)."""
    p = ''.join(f'<div class="paper rise d{i}"><h3>{esc(t)}</h3><table class="ledger wtfit"{fit(max(a[2], b[2], key=lambda z: z.strip().count(chr(10))), h2, pause, note, size or 28, 56)}>\n{rows_html(r, al)}\n</table></div>\n' for i, (t, al, r) in enumerate((a, b)))
    add('pair', head(chip, h2, pause) + f'<div class="tbpair wt-pair">\n{p}</div>' + notep(note, pause), script)


def vs(chip, h2, a, b, script, note=''):
    """Gold slide, two panels: (label, big, small)."""
    s = lambda x, c, d: f'<div class="side {c} rise {d}"><p class="lbl">{esc(x[0])}</p><p class="big" style="font-size:{110 if len(x[1]) <= 13 else 80}px">{esc(x[1])}</p><p class="sm">{rich(x[2])}</p></div>\n'
    add('versus', head(chip, h2) + '<div class="vs">\n' + s(a, 'plain', '') + s(b, 'right', 'd2') + '</div>' + notep(note), script, True)


def grid(chip, h2, cells, script, note='', reveal=False, pause=False):
    c = ''.join(f'<div class="cell"><p class="k">{esc(k)}</p><p class="t">{rich(t)}</p><p class="s{" fragment" if reveal else ""}">{rich(s)}</p></div>\n' for k, t, s in cells)
    cols = ' wt-six' if len(cells) == 6 else ''
    add('grid', head(chip, h2, pause) + f'<div class="grid4 wt-grid{cols}">\n{c}</div>' + notep(note, pause), script, True)


def chain(chip, h2, links, script, note='', reveal=False, pause=False):
    c = '<div class="arw"></div>\n'.join(f'<div class="lk{" fragment" if reveal else ""}"><p class="k">{esc(k)}</p><p class="v" style="font-size:{(60 if len(links) < 5 else 50) if max(len(w) for w in v.split()) <= (9 if len(links) < 4 else 7) else (46 if len(links) < 5 else 42)}px">{rich(v)}</p><p class="s">{rich(s)}</p></div>\n' for k, v, s in links)
    add('chain', head(chip, h2, pause) + f'<div class="chain">\n{c}</div>' + notep(note, pause), script, True)


def trio(chip, h2, boxes, script, note=''):
    c = ''.join(f'<div class="box rise d{i}"><p class="k">{esc(k)}</p><p class="v" style="font-size:{96 if len(v) <= 8 else 74}px">{esc(v)}</p><p class="s">{rich(s)}</p></div>\n' for i, (k, v, s) in enumerate(boxes))
    add('trio', head(chip, h2) + f'<div class="trio wt-trio">\n{c}</div>' + notep(note), script, True)


def sort(chip, h2, items, script, pause=True):
    """Items to classify: (number, item, stamp, why); the stamp and reason are revealed on a click."""
    c = ''.join(f'<div class="strip"><div class="receipt"><p class="meta">{esc(n)}</p><p class="what">{rich(w)}</p></div><div class="call fragment"><p class="stamp wide"{" style=" + chr(34) + f"font-size:{24 if len(s) < 17 else 21}px" + chr(34) if len(s) > 14 else ""}>{esc(s)}</p><p class="why">{rich(y)}</p></div></div>\n' for n, w, s, y in items)
    add('sort', head(chip, h2, pause) + f'<div class="strips wt-sort{" wt-snug" if len(items) > 5 else ""}">\n{c}</div>', script)


def code(chip, h2, text, script, note='', pause=False, reveal=False):
    c = re.sub(r'\b(SELECT|FROM|WHERE|GROUP BY|HAVING|ORDER BY|JOIN|ON|AND|SUM|COUNT|DESC|AS|OR)\b', r'<b>\1</b>', esc(text.strip('\n')))
    add('query', head(chip, h2, pause) + f'<div class="paper rise"><pre class="wt-code{" fragment" if reveal else ""}">{c}</pre></div>' + notep(note, pause), script)


def memo(chip, h2, lines, script, note='', pause=False):
    """A document on paper: email, memo or report extract."""
    c = ''.join(f'<p{" class=hd" if l.startswith("#") else ""}>{rich(l.lstrip("#"))}</p>\n' for l in lines)
    add('memo', head(chip, h2, pause) + f'<div class="paper rise wt-memo">\n{c}</div>' + notep(note, pause), script)


def quiz(qas, script, chip='Your turn', h2='Three quick ones. *Pause + try.*'):
    q = ''.join(f'<div class="quiz"><p class="qn">{i + 1}</p><p class="ask">{rich(a)}</p><p class="ans fragment">{rich(b)}</p></div>\n' for i, (a, b) in enumerate(qas))
    add('check', head(chip, h2) + f'<div class="qs">\n{q}</div>', script, True)


def recap(chip, lines, nxt, script):
    w = ''.join(f'<p class="w{" g" if i == 1 else ""} rise d{i}">{esc(l)}</p>\n' for i, l in enumerate(lines))
    add('recap', f'<p class="chip">{esc(chip)}</p>\n<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:40px">\n<div class="recap">\n{w}</div>\n<p class="next rise d3">Next · {esc(nxt)}</p>\n</div>',
        script + '\n\n[Recording note: hold this slide for 20 seconds of silence at the end. YouTube end-screen elements go in the empty right-hand side.]',
        foot=(f'ACCT 360 · WORK-THROUGH {DECKS[-1]["num"]}', 'Southwest Minnesota State University'))


# ---- diagrams: drawn as SVG on a paper panel, 1584 wide ----
def _txt(x, y, t, size=26, fill='#2A211D', w=700, anchor='middle'):
    ls = t.split('/')
    y0 = y - (len(ls) - 1) * size * 0.6
    return ''.join(f'<text x="{x}" y="{y0 + i * size * 1.2:.0f}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}" dominant-baseline="middle">{esc(l)}</text>' for i, l in enumerate(ls))


def box(x, y, w, h, t, kind='ext', s=26):
    """x, y = center. ext square, proc rounded, store open box, dec diamond, doc wavy page, circ circle, manual trapezoid, file triangle."""
    l, r, a, b = x - w / 2, x + w / 2, y - h / 2, y + h / 2
    st = 'stroke="#3A1807" stroke-width="4"'
    f, tc = '#F3E7C2', '#2A211D'
    if kind == 'ext': g = f'<rect x="{l}" y="{a}" width="{w}" height="{h}" fill="{f}" {st}/>'
    elif kind == 'proc': g, tc = f'<rect x="{l}" y="{a}" width="{w}" height="{h}" rx="34" fill="#3A1807" {st}/>', '#F6EFDF'
    elif kind == 'circ': g, tc = f'<circle cx="{x}" cy="{y}" r="{w / 2}" fill="#3A1807" {st}/>', '#F6EFDF'
    elif kind == 'end': g = f'<circle cx="{x}" cy="{y}" r="{w / 2}" fill="#fff" stroke="#3A1807" stroke-width="10"/>'
    elif kind == 'start': g = f'<circle cx="{x}" cy="{y}" r="{w / 2}" fill="#fff" {st}/>'
    elif kind == 'store': g = f'<rect x="{l}" y="{a}" width="{w}" height="{h}" fill="#fff"/><path d="M{r} {a}H{l}V{b}H{r}" fill="none" {st}/>'
    elif kind == 'dec': g = f'<path d="M{x} {a}L{r} {y}L{x} {b}L{l} {y}Z" fill="#BCAA71" {st}/>'
    elif kind == 'doc': g = f'<path d="M{l} {a}H{r}V{b - 12}C{x + w / 4} {b - 34},{x} {b - 6},{x - w / 8} {b + 2}S{l + 10} {b + 6},{l} {b - 8}Z" fill="#fff" {st}/>'
    elif kind == 'manual': g = f'<path d="M{l} {a}H{r}L{r - 30} {b}H{l + 30}Z" fill="{f}" {st}/>'
    elif kind == 'file': g = f'<path d="M{l} {a}H{r}L{x} {b}Z" fill="{f}" {st}/>'
    else: raise ValueError(kind)
    ty = y - h * 0.18 if kind == 'file' else y - (8 if kind == 'doc' else 0)
    return g + _txt(x, ty, t, s, tc)


def arr(*pts, t='', at=None, s=23, dash=False):
    p = 'M' + 'L'.join(f'{x} {y}' for x, y in pts)
    g = f'<path d="{p}" fill="none" stroke="#9A4A12" stroke-width="5" marker-end="url(#ah)"{" stroke-dasharray=" + chr(34) + "12 9" + chr(34) if dash else ""}/>'
    if t:
        (x1, y1), (x2, y2) = pts[0], pts[1]
        x, y = at or ((x1 + x2) / 2, (y1 + y2) / 2 - 20)
        g += _txt(x, y, t, s, '#7A3A0E')
    return g


def lab(x, y, t, s=26, fill='#9A4A12', anchor='middle'):
    return _txt(x, y, t, s, fill, 900, anchor)


def lane(y, h, t, w=1584):
    return f'<rect x="2" y="{y}" width="{w - 4}" height="{h}" fill="none" stroke="#CDBE95" stroke-width="3"/><rect x="2" y="{y}" width="150" height="{h}" fill="#EFE4C6"/>' + _txt(77, y + h / 2, t, 24, '#3A1807', 900)


def show(g):
    """Wrap diagram parts so that they are revealed on a click."""
    return f'<g class="fragment nz">{g}</g>'


def dia(chip, h2, h, parts, alt, script, note='', pause=False):
    k = f'ah{len(DECKS[-1]["slides"])}'
    parts = [p.replace('url(#ah)', f'url(#{k})') for p in parts]
    add('diagram', head(chip, h2, pause) + f'<div class="paper rise wt-dia"><svg viewBox="0 0 1584 {h}" width="1584" height="{h}" role="img" aria-label="{html.escape(alt)}" font-family="Titillium Web, Arial, sans-serif"><defs><marker id="{k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#9A4A12"/></marker></defs>\n{"".join(parts)}\n</svg></div>' + notep(note, pause), script)


EXTRA_CSS = '''
/* Added for ACCT 360 */
.wt-sub{font-size:40px;font-family:'Roboto Slab',Georgia,serif;font-weight:700;color:#D9C48A}
.wt-line{font-size:34px;margin-top:6px} .wt-line b{color:#D9C48A} section.gold .wt-line b{color:var(--brown)}
.receipt .amt{overflow-wrap:break-word}
.ledger td b{color:var(--rust);font-weight:900} .ledger .tot td{color:var(--brown)}
.ledger .rv{display:inline-block;color:var(--teal);font-weight:700}
.wt-pair .paper h3{font-family:'Roboto Slab',Georgia,serif;font-weight:700;font-size:30px;color:var(--brown);margin:0 0 12px;text-transform:uppercase;letter-spacing:.04em}
.wt-pair{flex:none}
.wt-six{grid-template-columns:repeat(3,1fr)} .wt-six .t{font-size:50px} .wt-six .s{font-size:29px} .wt-six .cell{padding:30px 34px}
.wt-grid .cell{padding:26px 40px} .wt-grid .t{font-size:56px} .wt-grid .s{font-size:32px} .wt-six.wt-grid .t{font-size:46px} .wt-six.wt-grid .s{font-size:29px}
.wt-trio{flex:1;align-items:center} .wt-trio .s{font-size:32px} .wt-trio .box{padding:44px 44px 50px;gap:16px;align-self:stretch;justify-content:center}
.wt-sort{flex:1;justify-content:center;gap:24px} .wt-sort .receipt{width:760px;padding:18px 24px;align-items:center} .wt-sort .stamp.wide{color:var(--gold-hi);border-color:var(--gold-hi);width:290px;font-size:27px} .wt-sort .why{font-size:29px}
.wt-code{font:700 34px/1.5 Consolas,'Courier New',monospace;margin:0;color:var(--ink);white-space:pre} .wt-code b{color:var(--rust)}
.wt-memo{display:flex;flex-direction:column;gap:14px;padding:36px 52px} .wt-memo p{font-size:32px;line-height:1.4;margin:0;color:var(--ink)} .wt-memo p.hd{font-family:'Roboto Slab',Georgia,serif;font-weight:700;font-size:28px;color:var(--rust)} .wt-memo b{color:var(--rust)}
.wt-dia{padding:28px 40px} .wt-dia svg{display:block;max-width:100%}
.fragment.nz,.wt-line.fragment{transform:none}
.chain .s{font-size:29px}

.ledger.wtfit td{font-size:var(--rf);padding:var(--rp) 18px;line-height:1.3} .ledger.wtfit td.cr{padding-left:70px} .ledger.wtfit .tot td{font-size:calc(var(--rf) + 2px)}
.wt-sort .stamp.wide{white-space:nowrap;width:310px} .wt-snug{gap:16px} .wt-snug .receipt{padding:10px 24px} .wt-snug .why{font-size:28px}
.vs,.wt-trio,.wt-grid{margin-top:12px!important} .vs .side{justify-content:center;gap:24px} .chain{min-width:0} .chain .lk{align-self:stretch;margin:70px 0;justify-content:center} .chain .lk{min-width:0;padding-left:26px;padding-right:22px}
'''


def stamp(sec):
    sec = int(round(sec / 5) * 5)
    return f'[{sec // 60}:{sec % 60:02d}]'


def spoken(s):
    t = re.sub(r'\[Recording note.*?\]', '', s, flags=re.S)
    pauses = len(re.findall(r'\[Pause', t))
    t = re.sub(r'\[.*?\]', '', t)
    # figures take longer to say than one word each
    return len(t.split()) + 2 * len(re.findall(r'\d[\d,.]*', t)), pauses


def timed(d):
    now = 0
    for s in d['slides']:
        s['aside'] = f'{stamp(now)} {s["script"]}'
        w, p = spoken(s['script'])
        now += w / WPM * 60 + p * 5 + 2
    d['secs'] = now
