"""Build the ACCT 360 lecture PowerPoints to match the web slides in lecture-slides/.

Same words (deck_spec.py), same brown and gold look, editable text and tables. Speaker notes
are the recording scripts in source/lecture-scripts/. Fonts ship with Microsoft Office
(Arial Black, Calibri, Rockwell) and stand in for the web fonts.

    python build_lecture_pptx.py .. [lecture ...]      (run from source/)
"""
import io, math, os, re, sys
from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.oxml.ns import qn
from pptx.util import Emu, Pt
import deck_spec
from build_lecture_decks import STOP, COURSE

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '..')


def num(v):
    return False


def neg(v):
    return False


BROWN, DEEP, GOLD, GOLD_HI = '3A1807', '2A1105', 'BCAA71', 'D9C48A'
PAPER, INK, CREAM, SOFT, TEAL, RUST = 'FFFDF6', '2A211D', 'F6EFDF', 'D8CBB1', '2F5C5B', '9A4A12'
RULE = '755A37'      # gold at 45% over brown
DASH = 'DDD2BC'
HEAD, BODY, SLAB = 'Arial Black', 'Calibri', 'Rockwell'


def px(v):
    """Design units are the web slide's pixels (1920 x 1080)."""
    return Emu(int(round(v * 6350)))


def rgb(h):
    return RGBColor.from_string(h)


# ------------------------------------------------------------------ primitives
def rect(s, x, y, w, h, fill=None, line=None, lw=0, shape=MSO_SHAPE.RECTANGLE, rot=0, shadow=False, dash=None):
    sh = s.shapes.add_shape(shape, px(x), px(y), px(w), px(h))
    if fill:
        sh.fill.solid(); sh.fill.fore_color.rgb = rgb(fill)
    else:
        sh.fill.background()
    if line:
        sh.line.color.rgb = rgb(line); sh.line.width = px(lw)
        if dash:
            sh.line.dash_style = dash
    else:
        sh.line.fill.background()
    if rot:
        sh.rotation = rot
    if shadow:
        spPr = sh._element.spPr
        eff = etree.SubElement(spPr, qn('a:effectLst'))
        sd = etree.SubElement(eff, qn('a:outerShdw'), blurRad='228600', dist='114300', dir='5400000', algn='t', rotWithShape='0')
        c = etree.SubElement(sd, qn('a:srgbClr'), val='000000')
        etree.SubElement(c, qn('a:alpha'), val='35000')
    sh.text_frame.text = ''
    return sh


def hline(s, x, y, w, color, weight, dash=False):
    ln = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, px(x), px(y), px(x + w), px(y))
    ln.line.color.rgb = rgb(color); ln.line.width = px(weight)
    if dash:
        ln.line.dash_style = 4  # dash
    return ln


def vline(s, x, y, h, color, weight):
    ln = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, px(x), px(y), px(x), px(y + h))
    ln.line.color.rgb = rgb(color); ln.line.width = px(weight)
    return ln


def style_run(r, font=BODY, size=18, color=INK, bold=False, italic=False, spc=None, hilite=None):
    f = r.font
    f.name = font; f.size = Pt(size); f.bold = bold; f.italic = italic
    f.color.rgb = rgb(color)
    rPr = r._r.get_or_add_rPr()
    if spc:
        rPr.set('spc', str(int(spc)))
    if hilite:
        h = etree.Element(qn('a:highlight'))
        etree.SubElement(h, qn('a:srgbClr'), val=hilite)
        latin = rPr.find(qn('a:latin'))
        latin.addprevious(h)


def text(s, x, y, w, h, paras, anchor=MSO_ANCHOR.TOP, fill=None, line=None, lw=0, rot=0, shadow=False,
         margin=(0, 0, 0, 0), shape=None):
    """paras: list of dicts {runs: [(text, style)], align, after, before, line, indent}."""
    if fill or line or shape:
        sh = rect(s, x, y, w, h, fill=fill, line=line, lw=lw, rot=rot, shadow=shadow,
                  shape=shape or MSO_SHAPE.RECTANGLE)
    else:
        sh = s.shapes.add_textbox(px(x), px(y), px(w), px(h))
        if rot:
            sh.rotation = rot
    tf = sh.text_frame
    tf.word_wrap = True
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.vertical_anchor = anchor
    tf.margin_left, tf.margin_top, tf.margin_right, tf.margin_bottom = [px(m) for m in margin]
    for i, p in enumerate(paras):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = p.get('align', PP_ALIGN.LEFT)
        if 'after' in p: para.space_after = Pt(p['after'])
        if 'before' in p: para.space_before = Pt(p['before'])
        if 'line' in p: para.line_spacing = p['line']
        for t, st in p['runs']:
            r = para.add_run(); r.text = t
            style_run(r, **st)
    return sh


def P(*runs, **kw):
    d = {'runs': list(runs)}
    d.update(kw)
    return d


# ------------------------------------------------------------------ slide furniture
class Deck:
    def __init__(self, L):
        self.L = L
        self.prs = Presentation()
        self.prs.slide_width, self.prs.slide_height = Emu(12192000), Emu(6858000)
        self.blank = self.prs.slide_layouts[6]


    def slide(self, gold=False):
        s = self.prs.slides.add_slide(self.blank)
        bg = s.background.fill; bg.solid(); bg.fore_color.rgb = rgb(GOLD if gold else BROWN)
        s._gold = gold
        return s

    def footer(self, s, left=None, right=COURSE, size=12):
        g = s._gold
        text(s, 128, 1000, 1100, 34, [P((left or f'ACCT 360 · LECTURE {self.L}',
                                          dict(size=size, color=BROWN if g else SOFT, spc=80)))])
        text(s, 1092, 1000, 700, 34, [P((right, dict(font=SLAB, size=size, bold=True, color=BROWN if g else GOLD)),
                                        align=PP_ALIGN.RIGHT)])


def chip(s, label, x=128, y=112):
    label = label.upper()
    g = s._gold
    w = 56 + len(label) * 20.5
    text(s, x, y, w, 46, [P((label, dict(font=SLAB, size=12, bold=True, color=GOLD if g else BROWN, spc=170)),
                            align=PP_ALIGN.CENTER)],
         anchor=MSO_ANCHOR.MIDDLE, fill=BROWN if g else GOLD, rot=-2)


def split_hl(title, n_words=None):
    words = title.split(' ')
    if n_words:
        return ' '.join(words[:-n_words]) + ' ', ' '.join(words[-n_words:])
    if len(words) >= 2 and words[-1].lower().strip('?.,') not in STOP:
        return ' '.join(words[:-1]) + ' ', words[-1]
    return title, ''


def title_runs(s, title, size, n_words=None, upper=False):
    g = s._gold
    a, b = split_hl(title, n_words)
    if upper:
        a, b = a.upper(), b.upper()
    base = dict(font=HEAD, size=size, color=BROWN if g else CREAM, spc=-40)
    runs = [(a, base)]
    if b:
        hl = dict(base, color=PAPER, hilite=BROWN) if g else dict(base, color=GOLD)
        runs.append((b, hl))
    return runs


def h2(s, title, x=128, y=172, w=1664, n_words=None, sizes=(34, 28, 24), cuts=(30, 42)):
    n = len(title)
    size = sizes[0] if n <= cuts[0] else (sizes[1] if n <= cuts[1] else sizes[2])
    text(s, x, y, w, 150, [P(*title_runs(s, title, size, n_words), line=0.95)])
    return size


def paper(s, x, y, w, h, rot=0):
    return rect(s, x, y, w, h, fill=PAPER, rot=rot, shadow=True)


def checks_box(s, x, y, w, h, head, lines, mark='✓', note=None):
    rect(s, x, y, w, h, fill=DEEP, line=GOLD, lw=4)
    paras = [P((head.upper(), dict(font=SLAB, size=13, bold=True, color=GOLD, spc=180)), after=8)]
    for i, ln in enumerate(lines):
        m = str(i + 1) if mark == 'num' else mark
        if mark is None:
            paras.append(P((ln, dict(size=14, color=CREAM)), after=6))
        else:
            paras.append(P((m + '   ', dict(size=14, bold=True, color=GOLD)), (ln, dict(size=14, color=CREAM)), after=6))
    if note:
        paras.append(P((note, dict(size=14, color=GOLD)), before=4))
    text(s, x, y, w, h, paras, margin=(30, 24, 26, 20))


def term_runs(t, size, color=CREAM):
    m = re.match(r'^([^:]{2,34}):\s+(.*)$', t)
    if m:
        return [(m.group(1) + ': ', dict(size=size, bold=True, color=GOLD)), (m.group(2), dict(size=size, color=color))]
    return [(t, dict(size=size, color=color))]


# ------------------------------------------------------------------ tables
def _border(tc, side, color=None, w=0, dash=False):
    tcPr = tc.get_or_add_tcPr()
    tag = {'L': 'a:lnL', 'R': 'a:lnR', 'T': 'a:lnT', 'B': 'a:lnB'}[side]
    old = tcPr.find(qn(tag))
    if old is not None:
        tcPr.remove(old)
    ln = etree.Element(qn(tag), w=str(int(w * 6350)) if color else '0')
    if color:
        sf = etree.SubElement(ln, qn('a:solidFill')); etree.SubElement(sf, qn('a:srgbClr'), val=color)
        if dash:
            etree.SubElement(ln, qn('a:prstDash'), val='dash')
    else:
        etree.SubElement(ln, qn('a:noFill'))
    # borders must come before the cell fill
    first = tcPr.find(qn('a:solidFill'))
    if first is not None:
        first.addprevious(ln)
    else:
        tcPr.append(ln)


def ledger(s, x, y, w, rows, header=True, jrnl=False, size=17, rowh=54, hsize=13, colw=None, label_bold=True):
    nr, nc = len(rows), max(len(r) for r in rows)
    gs = s.shapes.add_table(nr, nc, px(x), px(y), px(w), px(rowh * nr))
    tbl = gs.table
    tblPr = tbl._tbl.tblPr
    tblPr.set('firstRow', '0'); tblPr.set('bandRow', '0')
    sid = tblPr.find(qn('a:tableStyleId'))
    if sid is not None:
        sid.text = '{2D5ABB26-0587-4C30-8999-92F81FD0307C}'  # No Style, No Grid
    if colw is None:
        lens = [max(len(r[c]) if c < len(r) else 0 for r in rows) for c in range(nc)]
        wts = [min(max(l, 12), 38) for l in lens]
        colw = [w * k / sum(wts) for k in wts]
    for c, cw in enumerate(colw):
        tbl.columns[c].width = px(cw)
    for ri, r in enumerate(rows):
        tbl.rows[ri].height = px(rowh)
        is_head = header and ri == 0
        brk = r[0].strip().lower() == 'break'
        for ci in range(nc):
            v = r[ci] if ci < len(r) else ''
            cell = tbl.cell(ri, ci)
            cell.fill.solid(); cell.fill.fore_color.rgb = rgb(BROWN if is_head else PAPER)
            cell.margin_left = px(18); cell.margin_right = px(18)
            cell.margin_top = px(4); cell.margin_bottom = px(4)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf = cell.text_frame; tf.word_wrap = True
            p = tf.paragraphs[0]
            run = p.add_run(); run.text = v
            right = (not is_head) and ci > 0 and (num(v) or jrnl)
            if is_head:
                style_run(run, font=SLAB, size=hsize, bold=True, color=GOLD, spc=100)
                run.text = v.upper()
                if jrnl and ci > 0:
                    p.alignment = PP_ALIGN.RIGHT
            elif brk:
                style_run(run, size=size, italic=True, color='8A7A6A')
            elif right:
                style_run(run, font=SLAB, size=size, bold=True, color=RUST if neg(v) else INK)
                p.alignment = PP_ALIGN.RIGHT
            else:
                style_run(run, size=size, bold=(ci == 0 and label_bold and not jrnl), color=INK)
            if jrnl and ci == 0 and len(r) == 3 and not r[1].strip() and r[2].strip():
                cell.margin_left = px(90)
            for side in 'LRT':
                _border(cell._tc, side)
            _border(cell._tc, 'B', None if is_head else DASH, 2, dash=True)
    return gs


# ------------------------------------------------------------------ slide types
def numbered_grid(d, s, items, y0=330, y1=950):
    cols = 2
    rows = math.ceil(len(items) / cols)
    gap = 48
    cw = (1664 - gap) / 2
    rh = min(190, (y1 - y0) / rows)
    top = y0 + ((y1 - y0) - rh * rows) / 2
    for i, t in enumerate(items):
        x = 128 + (i % 2) * (cw + gap)
        y = top + (i // 2) * rh
        rect(s, x, y + 6, cw, 5, fill=GOLD)
        text(s, x, y + 24, 80, rh - 40, [P((str(i + 1), dict(font=HEAD, size=40, color=GOLD)))], anchor=MSO_ANCHOR.MIDDLE)
        text(s, x + 100, y + 24, cw - 100, rh - 40, [P((t, dict(size=21 if len(t) < 60 else 19, color=CREAM)), line=1.05)],
             anchor=MSO_ANCHOR.MIDDLE)


def qr_card(s, sl, meta, amt=''):
    x, y, w, h = 1322, 250, 470, 610 if amt else 540
    paper(s, x, y, w, h, rot=1.8)
    blob = sl.pic.blob
    pic = s.shapes.add_picture(io.BytesIO(blob), px(x + 55), px(y + 40), px(360), px(360))
    pic.rotation = 1.8
    paras = [P((meta.upper(), dict(font=SLAB, size=13, bold=True, color=RUST, spc=100)), align=PP_ALIGN.CENTER)]
    if amt:
        paras.append(P((amt, dict(font=HEAD, size=36, color=BROWN)), align=PP_ALIGN.CENTER))
    text(s, x, y + 418, w, h - 430, paras, rot=1.8)


def how_list(s, x, y, w, items, size=18, rh=62):
    for i, t in enumerate(items):
        text(s, x, y + i * rh, 56, rh, [P((str(i + 1), dict(font=HEAD, size=23, color=GOLD)))], anchor=MSO_ANCHOR.MIDDLE)
        text(s, x + 66, y + i * rh, w - 66, rh, [P((t, dict(size=size, color=CREAM)), line=1.05)], anchor=MSO_ANCHOR.MIDDLE)
    return y + len(items) * rh


def link(s, x, y, w, url):
    sh = text(s, x, y, w, 40, [P((url, dict(size=12, color=GOLD)))])
    r = sh.text_frame.paragraphs[0].runs[0]
    r.hyperlink.address = 'https://' + url
    r.font.color.rgb = rgb(GOLD)



C, M = PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE


def cover(d, s, x):
    t = x['title']
    chip(s, f"ACCT 360 · {x['lec']}")
    fs = 60 if len(t) <= 24 else (44 if len(t) <= 40 else 37)
    if fs == 60 and max(map(len, t.split())) >= 12: fs = 50      # keep long words on one line
    text(s, 128, 230, 1060, 440, [P(*title_runs(s, t, fs, upper=True), line=0.9)], anchor=MSO_ANCHOR.BOTTOM)
    text(s, 128, 700, 1020, 140, [P((x['sub'], dict(size=18, color=SOFT)), line=1.1)])
    paper(s, 1260, 300, 500, 360, rot=1.8)
    text(s, 1260, 300, 500, 360, [
        P((x['phone'][0].upper(), dict(font=SLAB, size=12, bold=True, color=RUST, spc=100)), after=6),
        P(('6 × 2 min', dict(font=HEAD, size=30, color=BROWN)), after=6),
        P((' '.join(x['phone'][1:]), dict(size=17, color=INK)), line=1.05)], rot=1.8, margin=(34, 34, 30, 30))
    d.footer(s, 'ANDREW PRIMMER')


def outcome(d, s, x):
    chip(s, 'Learning outcomes')
    text(s, 128, 172, 1664, 150, [P(*title_runs(s, 'By the end of this lecture you can', 34, n_words=2))])
    numbered_grid(d, s, x['items'])


def take(d, s, x):
    chip(s, 'Wrap-up')
    h2(s, x['title'])
    numbered_grid(d, s, x['items'])


def plan(d, s, x):
    a, b = x['title'].split(': ', 1)
    chip(s, a)
    text(s, 128, 172, 520, 260, [P(*title_runs(s, b[0].upper() + b[1:], 34), line=0.95)])
    checks_box(s, 128, 660, 520, 280, x['card'][0], x['card'][1:], mark='num')
    rows = x['table']
    rowh = 58
    h = rowh * len(rows) + 40
    y = 120 + (860 - h) / 2
    paper(s, 712, y, 1080, h)
    ledger(s, 732, y + 20, 1040, rows, size=16, rowh=rowh, colw=[820, 220], label_bold=False)


def warm(d, s, x):
    chip(s, 'Warm-up')
    text(s, 128, 172, 1664, 150, [P(*title_runs(s, 'Before we start: think it through', 34, n_words=3))])
    paper(s, 128, 360, 960, 470, rot=-2.2)
    text(s, 128, 360, 960, 470, [
        P(('THINK ABOUT THIS', dict(font=SLAB, size=13, bold=True, color=RUST, spc=120)), after=12),
        P((x['q'], dict(size=24, color=INK)), line=1.12)], rot=-2.2, anchor=M, margin=(48, 40, 48, 40))
    rh = 470 / len(x['ins'])
    for i, t in enumerate(x['ins']):
        y = 360 + i * rh
        rect(s, 1160, y + 12, 8, rh - 34, fill=BROWN)
        text(s, 1190, y + 6, 600, rh - 22, [P((t, dict(size=18, color=INK)), line=1.1)], anchor=M)


class _Pic:
    def __init__(self, img): self.pic = img


def micro(d, s, x):
    chip(s, f"Microteach {x['num']}")
    h2(s, x['title'], y=220, w=1100, sizes=(34, 30, 26), cuts=(28, 40))
    text(s, 128, 390, 1100, 50, [P((x['how'][0], dict(font=SLAB, size=18, bold=True, color=GOLD)))])
    yy = how_list(s, 128, 450, 1100, x['how'][1:])
    link(s, 128, yy + 30, 1100, x['url'])
    qr_card(s, _Pic(x['pic']), 'Scan to watch', x['num'])


def next_(d, s, x):
    chip(s, 'Before next time')
    h2(s, x['title'], y=220, w=1100, sizes=(34, 30, 26), cuts=(28, 40))
    yy = how_list(s, 128, 370, 1100, x['how'], rh=66)
    text(s, 128, yy + 24, 1100, 90, [P((x['nxt'], dict(font=SLAB, size=18, bold=True, color=GOLD)), line=1.05)])
    link(s, 128, yy + 130, 1100, x['url'])
    qr_card(s, _Pic(x['pic']), 'Scan for the exercises')
    text(s, 1322, 710, 470, 50, [P((x['count'], dict(size=16, color=INK)), align=C)], rot=1.8)


def brk(d, s, x):
    chip(s, 'Halfway')
    text(s, 100, 260, 760, 430, [P((x['mins'], dict(font=HEAD, size=230, color=BROWN, spc=-600)), line=0.85)], anchor=MSO_ANCHOR.BOTTOM)
    text(s, 128, 710, 500, 60, [P(('MINUTES', dict(font=SLAB, size=20, bold=True, color=BROWN)))])
    text(s, 900, 300, 890, 130, [P(*title_runs(s, 'Take a break', 40, n_words=2))])
    text(s, 900, 460, 500, 56, [P(('PAUSE THE VIDEO HERE', dict(font=HEAD, size=14, color=BROWN, spc=80)), align=C)], anchor=M, fill=CREAM, line=GOLD, lw=4)
    text(s, 900, 560, 890, 260, [P((t, dict(size=22, color=INK)), line=1.15) for t in ['When you come back:'] + x['nxt']])


def activity(d, s, x):
    mins = x['mins']
    text(s, 128, 250, 360, 330, [P((mins, dict(font=HEAD, size=150 if len(mins) == 1 else 120, color=BROWN, spc=-300)), line=0.85)], anchor=MSO_ANCHOR.BOTTOM)
    text(s, 128, 590, 360, 50, [P(('MINUTES', dict(font=SLAB, size=17, bold=True, color=BROWN)))])
    text(s, 110, 670, 340, 60, [P(('ON YOUR OWN', dict(font=HEAD, size=16, color=BROWN, spc=100)), align=C)], anchor=M, line=BROWN, lw=5, rot=-7)
    X, w = 540, 1252
    its = x['items'] or []
    chip(s, 'Activity', x=X, y=150 if its else 190)
    y0 = 210 if its else 250
    h2(s, x['title'], x=X, y=y0, w=w, sizes=(32, 27, 23), cuts=(24, 34))
    fs = 21 if len(x['prompt']) < 190 else 18.5
    if its:
        rows = math.ceil(len(its) / 2)
        two = max(map(len, its)) < 34
        ph = 170 + (rows * 52 if two else len(its) * 46)
        paper(s, X, 320, w, ph)
        text(s, X, 320, w, 140, [P((x['prompt'], dict(size=18, color=INK)), line=1.1)], anchor=M, margin=(40, 20, 40, 10))
        rows = rows if two else len(its)
        for i, t in enumerate(its):
            cx = X + 40 + ((i // rows) * 590 if two else 0)
            cy = 460 + (i % rows) * (50 if two else 46)
            rect(s, cx + 4, cy + 18, 14, 14, fill=RUST, rot=45)
            text(s, cx + 36, cy, 540 if two else 1140, 50, [P((t, dict(size=17, color=INK)))], anchor=M)
        py = 320 + ph + 30
    else:
        ph = 280
        text(s, X, 370, w, ph, [P((x['prompt'], dict(size=fs, color=INK)), line=1.12)], anchor=M, fill=PAPER, shadow=True, margin=(40, 26, 40, 26))
        py = 370 + ph + 30
    text(s, X, py, 400, 52, [P(('PAUSE AND TRY IT', dict(font=HEAD, size=14, color=BROWN, spc=80)), align=C)], anchor=M, fill=CREAM, line=GOLD, lw=4)
    text(s, X, py + 70, w, 90, [P(('Pause the video and write your answer down. Then press play to check it against mine.', dict(size=16, color=INK)), line=1.1)])


def case(d, s, x):
    chip(s, 'Case study')
    h2(s, x['title'])
    fs = 18.5 if len(x['sit']) < 400 else 17
    paper(s, 128, 330, 940, 620)
    text(s, 128, 330, 940, 620, [P(('THE SITUATION', dict(font=SLAB, size=14, bold=True, color=RUST, spc=120)), after=8),
                                 P((x['sit'], dict(size=fs, color=INK)), line=1.15)], margin=(40, 34, 40, 30))
    X, w = 1124, 668
    text(s, X, 360, w, 40, [P(('YOUR TURN', dict(font=SLAB, size=14, bold=True, color=GOLD, spc=100)))])
    for i, q in enumerate(x['qs']):
        yy = 410 + i * 130
        text(s, X, yy, 56, 122, [P((str(i + 1), dict(font=HEAD, size=26, color=GOLD)))], anchor=M)
        text(s, X + 62, yy, w - 62, 122, [P((q, dict(size=19, color=CREAM)), line=1.05)], anchor=M)
        hline(s, X, yy + 128, w, RULE, 3)


def exam(d, s, x):
    chip(s, 'Exam practice')
    text(s, 128, 172, 1664, 150, [P(*title_runs(s, 'Try it under exam conditions', 34, n_words=3))])
    for i, (q, m) in enumerate(x['qs']):
        y = 380 + i * 230
        paper(s, 128, y, 1664, 190)
        text(s, 160, y, 130, 190, [P((f'Q{i + 1}', dict(font=HEAD, size=34, color=GOLD)))], anchor=M)
        text(s, 300, y, 1230, 190, [P((q, dict(size=21 if len(q) < 120 else 18.5, color=INK)), line=1.08)], anchor=M)
        text(s, 1570, y + 65, 190, 60, [P((m, dict(font=HEAD, size=13, color=PAPER)), align=C)], anchor=M, fill=TEAL)


def table(d, s, x):
    chip(s, 'At a glance')
    h2(s, x['title'])
    rows = x['table']
    long_ = sum(max(len(c) for c in r) > 38 for r in rows)
    roomy = len(rows) <= 6 and long_ < 3
    size, rowh = (19, 82) if roomy else (17, 72)
    lens = [min(max(max(len(r[c]) for r in rows), 12), 38) for c in range(len(rows[0]))]
    if any(len(v) * size > 1620 * lens[c] / sum(lens) - 36 for r in rows for c, v in enumerate(r)):
        size, rowh = 17, 84      # a cell takes two lines
    h = rowh * len(rows) + 44
    y = 320 + max(0, (640 - h) / 2) * 0.7
    paper(s, 128, y, 1664, h)
    ledger(s, 150, y + 22, 1620, rows, size=size, rowh=rowh, hsize=14)


def flow(d, s, x):
    chip(s, 'Step by step')
    h2(s, x['title'])
    its = x['items']
    n, aw = len(its), 90
    cw = (1664 - (n - 1) * aw) / n
    hs, ts = (21, 18) if n <= 4 else (16.5, 15.5)
    y = 400
    longest = max(max(len(w) for w in a.split()) for a, b in its)
    if n == 5 and longest > 11: hs = 14.5
    if n == 4 and longest > 12: hs = 18
    for i, (a, b) in enumerate(its):
        X = 128 + i * (cw + aw)
        rect(s, X, y, cw, 6, fill=GOLD)
        text(s, X, y + 18, cw, 150, [P((str(i + 1), dict(font=HEAD, size=66, color=GOLD)), line=0.85)])
        text(s, X, y + 176, cw, 110, [P((a, dict(font=HEAD, size=hs, color=CREAM, spc=-20)), line=0.92)])
        text(s, X, y + 290, cw, 220, [P((b, dict(size=ts, color=SOFT)), line=1.08)])
        if i < n - 1:
            text(s, X + cw, y + 50, aw, 100, [P(('→', dict(font=HEAD, size=30, color=GOLD)), align=C)], anchor=M)


def draw_symbol(s, k, x, y):
    """The flowchart symbols as real PowerPoint shapes, in a 190 x 120 box."""
    R = lambda shp, a, b, w, h, lw=5: rect(s, x + a, y + b, w, h, fill=PAPER, line=GOLD, lw=lw, shape=shp)
    if k == 'square': R(MSO_SHAPE.RECTANGLE, 45, 12, 100, 96)
    elif k == 'arrow': rect(s, x + 10, y + 36, 165, 48, fill=GOLD, shape=MSO_SHAPE.RIGHT_ARROW)
    elif k == 'circle': R(MSO_SHAPE.OVAL, 47, 12, 96, 96)
    elif k == 'open':
        hline(s, x + 20, y + 22, 155, GOLD, 5); hline(s, x + 20, y + 98, 155, GOLD, 5); vline(s, x + 20, y + 22, 76, GOLD, 5)
    elif k == 'document': R(MSO_SHAPE.FLOWCHART_DOCUMENT, 25, 14, 140, 92)
    elif k == 'manual': R(MSO_SHAPE.FLOWCHART_MANUAL_OPERATION, 12, 18, 166, 84)
    elif k == 'process': R(MSO_SHAPE.RECTANGLE, 15, 22, 160, 76)
    elif k == 'activity': R(MSO_SHAPE.ROUNDED_RECTANGLE, 15, 22, 160, 76)
    elif k == 'decision': R(MSO_SHAPE.DIAMOND, 12, 8, 166, 104)
    elif k == 'database': R(MSO_SHAPE.CAN, 45, 8, 100, 104)
    elif k == 'events':
        R(MSO_SHAPE.OVAL, 10, 36, 48, 48, 4); R(MSO_SHAPE.OVAL, 71, 36, 48, 48, 4); R(MSO_SHAPE.OVAL, 78, 43, 34, 34, 4); R(MSO_SHAPE.OVAL, 134, 38, 44, 44, 11)
    elif k == 'lanes':
        R(MSO_SHAPE.RECTANGLE, 10, 12, 170, 96); vline(s, x + 42, y + 12, 96, GOLD, 5); hline(s, x + 42, y + 60, 138, GOLD, 5)


def cards(d, s, x):
    its, sym = x['items'], x['sym']
    chip(s, 'Know the symbols' if sym else 'Key ideas')
    h2(s, x['title'])
    n = len(its)
    if not sym and (n in (3, 6) or (n == 5 and x['i'] % 2)):
        rots = [-2.2, -0.6, 1.8, -0.6, 1.8, -2.2]
        rows = math.ceil(n / 3)
        cw, ch = 528, 260
        top = 330 + (620 - rows * ch - (rows - 1) * 40) / 2
        for i, (a, b) in enumerate(its):
            X, Y = 128 + (i % 3) * (cw + 40), top + (i // 3) * (ch + 40)
            paper(s, X, Y, cw, ch, rot=rots[i])
            text(s, X, Y, cw, ch, [P((str(i + 1), dict(font=SLAB, size=13, bold=True, color=RUST)), after=3),
                                   P((a, dict(font=HEAD, size=18 if len(a) < 24 else 16, color=BROWN, spc=-20)), line=0.95, after=4),
                                   P((b, dict(size=16.5, color=INK)), line=1.05)], rot=rots[i], margin=(32, 26, 28, 20))
        return
    rows = math.ceil(n / 2)
    cw, rh = 804, 230 if rows == 2 else (196 if rows == 3 else 156)
    top = 330 + (630 - rows * rh) / 2
    off = 220 if sym else 100
    big = n <= 4
    for i, (a, b) in enumerate(its):
        X, Y = 128 + (i % 2) * (cw + 56), top + (i // 2) * rh
        rect(s, X, Y, cw, 5, fill=GOLD)
        if sym: draw_symbol(s, sym[i], X, Y + 26)
        else: text(s, X, Y + 14, 96, 120, [P((str(i + 1), dict(font=HEAD, size=44, color=GOLD)), line=0.9)])
        text(s, X + off, Y + 24, cw - off, rh - 34, [
            P((a, dict(font=HEAD, size=20 if big else 17, color=CREAM, spc=-20)), line=0.95, after=3),
            P((b, dict(size=19 if big else 17, color=SOFT)), line=1.05)])


def versus(d, s, x):
    chip(s, 'Side by side')
    h2(s, x['title'])
    n = max(len(x['a'][1]), len(x['b'][1]))
    wraps = max(map(len, x['a'][1] + x['b'][1])) > 38       # some points take two lines
    rh, fs = (98, 17.5) if wraps else (88, 19)
    h = 130 + n * rh + 20
    y = 320 + (640 - h) / 2 * 0.8
    for k, (hd, its) in enumerate((x['a'], x['b'])):
        X, w = 128 + k * 860, 804
        if k: rect(s, X, y, w, h, fill=DEEP, line=GOLD, lw=5)
        else: paper(s, X, y, w, h)
        text(s, X + 48, y + 34, w - 80, 70, [P((hd, dict(font=HEAD, size=22 if len(hd) < 28 else 18, color=GOLD if k else BROWN, spc=-20)))], anchor=M)
        for i, t in enumerate(its):
            yy = y + 118 + i * rh
            rect(s, X + 54, yy + rh / 2 - 8, 16, 16, fill=GOLD, rot=45)
            text(s, X + 98, yy, w - 140, rh, [P((t, dict(size=fs, color=CREAM if k else INK)), line=0.95)], anchor=M)
            if i < len(its) - 1:
                hline(s, X + 48, yy + rh, w - 96, RULE if k else DASH, 2, dash=True)


def statement(d, s, x):
    chip(s, 'The big idea')
    h2(s, x['title'])
    paper(s, 128, 360, 700, 540, rot=-0.6)
    n = len(x['text'])
    text(s, 128, 360, 700, 540, [P((x['text'], dict(font=HEAD, size=22 if n < 110 else 19, color=BROWN, spc=-20)), line=1.0)], anchor=M, rot=-0.6, margin=(56, 40, 50, 40))
    its = x['items']
    rh = 580 / max(len(its), 4)
    for i, t in enumerate(its):
        yy = 345 + i * rh
        rect(s, 898, yy + rh / 2 - 11, 22, 22, fill=GOLD, rot=45)
        text(s, 960, yy, 832, rh, [P(*term_runs(t, 21), line=1.0)], anchor=M)
        hline(s, 892, yy + rh, 900, RULE, 3)


BUILD = dict(cover=cover, outcome=outcome, plan=plan, warm=warm, micro=micro, next=next_, activity=activity, case=case,
             exam=exam, take=take, table=table, flow=flow, cards=cards, versus=versus, statement=statement)
BUILD['break'] = brk
GOLD_KINDS = {'plan', 'warm', 'break', 'activity', 'exam'}


def set_link_colour(prs):
    from pptx.opc.constants import RELATIONSHIP_TYPE as RT
    theme = prs.slide_master.part.part_related_by(RT.THEME)
    xml = theme.blob.decode('utf8')
    xml = re.sub(r'<a:hlink>.*?</a:hlink>', f'<a:hlink><a:srgbClr val="{GOLD}"/></a:hlink>', xml, flags=re.S)
    xml = re.sub(r'<a:folHlink>.*?</a:folHlink>', f'<a:folHlink><a:srgbClr val="{GOLD_HI}"/></a:folHlink>', xml, flags=re.S)
    theme._blob = xml.encode('utf8')


def build(L):
    d = Deck(L)
    script = deck_spec.load_script(ROOT, L)
    for x in deck_spec.load(ROOT, L):
        s = d.slide(gold=x['kind'] in GOLD_KINDS)
        BUILD[x['kind']](d, s, x)
        if x['kind'] != 'cover':
            d.footer(s)
        else:
            d.prs.core_properties.title = f"ACCT 360 Lecture {L}: {x['title']}"
        if x['i'] in script:
            s.notes_slide.notes_text_frame.text = script[x['i']]
    d.prs.core_properties.author = 'Andrew Primmer'
    set_link_colour(d.prs)
    d.prs.save(os.path.join(ROOT, 'slides', f'ACCT360-Lecture-{L:02d}.pptx'))
    return len(d.prs.slides)


if __name__ == '__main__':
    for L in [int(a) for a in sys.argv[2:]] or range(1, 15):
        print(L, build(L))
