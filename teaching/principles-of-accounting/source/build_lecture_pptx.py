"""Build the ACCT 211 lecture PowerPoints in the work-through style.

Reads source/lecture-pptx/ACCT211-Lecture-NN.pptx (the original lectures), uses the
same slide recognition as build_lecture_decks.py, and writes editable decks to
slides/ACCT211-Lecture-NN.pptx with the brown and gold look of the web slides.
Speaker notes come from the recording scripts in source/lecture-scripts/; QR codes are
carried over, and worked figures appear on click.

Fonts are ones that ship with Microsoft Office (Arial Black, Calibri, Rockwell),
standing in for the web fonts Titillium Web and Roboto Slab.

    python build_lecture_pptx.py ..      (run from source/, argument = course folder)
"""
import copy, io, math, os, re, sys
import importlib.util
from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.oxml.ns import qn
from pptx.util import Emu, Pt

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('decks', os.path.join(HERE, 'build_lecture_decks.py'))
decks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(decks)
S, WEEK, split_title, num, neg, STOP = decks.S, decks.WEEK, decks.split_title, decks.num, decks.neg, decks.STOP
ROOT = decks.ROOT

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

    def footer(self, s, left=None, right='SMSU', size=12):
        g = s._gold
        text(s, 128, 1000, 1100, 34, [P((left or f'ACCT 211 · LECTURE {self.L}',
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
    m = re.match(r'^([^:]{2,26}):\s+(.*)$', t)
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
        wts = [min(max(l, 8), 38) for l in lens]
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


# ------------------------------------------------------------------ animation
def appear_on_click(slide, shapes):
    if not shapes:
        return
    ids = iter(range(3, 10000))
    pars = []
    for sh in shapes:
        a, b, c, d = next(ids), next(ids), next(ids), next(ids)
        pars.append(f'''<p:par><p:cTn id="{a}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst>
<p:par><p:cTn id="{b}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>
<p:par><p:cTn id="{c}" presetID="1" presetClass="entr" presetSubtype="0" fill="hold" grpId="0" nodeType="clickEffect"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>
<p:set><p:cBhvr><p:cTn id="{d}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn><p:tgtEl><p:spTgt spid="{sh.shape_id}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>
</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>''')
    blds = ''.join(f'<p:bldP spid="{sh.shape_id}" grpId="0" animBg="1"/>' for sh in shapes)
    xml = f'''<p:timing xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>
<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>{''.join(pars)}</p:childTnLst></p:cTn>
<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>
<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>
</p:childTnLst></p:cTn></p:par></p:tnLst><p:bldLst>{blds}</p:bldLst></p:timing>'''
    slide._element.append(etree.fromstring(xml))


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


def cover(d, s, sl):
    lec, title, read, phone = [' '.join(l) if i != 3 else l for i, (sh, l) in enumerate(sl.texts[:4])]
    read = re.sub(r'^Read:\s*', '', read)
    chip(s, f'ACCT 211 · Week {WEEK[d.L]} · {lec}')
    fs = 60 if len(title) <= 24 else (48 if len(title) <= 40 else 40)
    text(s, 128, 230, 1020, 440, [P(*title_runs(s, title, fs, upper=True), line=0.88)], anchor=MSO_ANCHOR.BOTTOM)
    text(s, 128, 700, 1020, 120, [P(('READ   ', dict(font=SLAB, size=15, bold=True, color=GOLD, spc=180)),
                                    (read, dict(size=16, color=SOFT)), line=1.1)])
    card = paper(s, 1260, 300, 500, 390, rot=1.8)
    text(s, 1260, 300, 500, 390, [
        P((phone[0].upper(), dict(font=SLAB, size=12, bold=True, color=RUST, spc=100)), after=6),
        P(('6 × 2 min', dict(font=HEAD, size=30, color=BROWN)), after=6),
        P((' '.join(phone[1:]), dict(size=17, color=INK)), line=1.05),
    ], rot=1.8, margin=(34, 34, 30, 30))
    d.footer(s, 'ANDREW PRIMMER · NORTH STAR MUTUAL SCHOOL OF BUSINESS', 'Southwest Minnesota State University')
    return False


def outcome(d, s, sl):
    chip(s, 'Learning outcomes')
    text(s, 128, 172, 1664, 150, [P(*title_runs(s, 'By the end of this lecture you can', 34, n_words=2))])
    numbered_grid(d, s, sl.items())


def take(d, s, sl):
    chip(s, 'Wrap-up')
    h2(s, sl.title or 'Key takeaways')
    numbered_grid(d, s, sl.items())


def item(d, s, sl):
    a, b = split_title(sl.title or '')
    chip(s, a or 'Key ideas')
    h2(s, b)
    its = sl.items()
    numbered = sl.has('num')
    two = len(its) > 3
    cols = 2 if two else 1
    gap = 56
    cw = (1664 - gap) / 2 if two else 1300
    rows = math.ceil(len(its) / cols)
    rh = 120 if two else 125
    top = 330 + ((950 - 330) - rh * rows) / 2
    fs = 22 if two else 24
    for i, t in enumerate(its):
        x = 128 + (i % cols) * (cw + gap)
        y = top + (i // cols) * rh
        if numbered:
            text(s, x, y, 70, rh - 10, [P((str(i + 1), dict(font=HEAD, size=32 if two else 38, color=GOLD)))], anchor=MSO_ANCHOR.MIDDLE)
        else:
            rect(s, x + 14, y + (rh - 10) / 2 - 11, 22, 22, fill=GOLD, rot=45)
        text(s, x + 80, y, cw - 80, rh - 10, [P(*term_runs(t, fs), line=1.0)], anchor=MSO_ANCHOR.MIDDLE)
        hline(s, x, y + rh - 4, cw, RULE, 3)


def step(d, s, sl):
    chip(s, 'Step by step')
    h2(s, sl.title or '')
    its = sl.items()
    n = len(its)
    arrows = 'arrow-1' in sl.names
    aw = 70 if arrows else 0
    gap = 48
    cw = (1664 - (n - 1) * (gap + aw)) / n
    y = 420
    any_long = any(len(t) > 12 for t in its)
    for i, t in enumerate(its):
        x = 128 + i * (cw + gap + aw)
        rect(s, x, y, cw, 6, fill=GOLD)
        text(s, x, y + 20, cw, 170, [P((str(i + 1), dict(font=HEAD, size=90 if n <= 3 else 72, color=GOLD)), line=0.85)],
             anchor=MSO_ANCHOR.TOP)
        long_ = any_long
        st = dict(font=HEAD, size=(19 if long_ else 28) if n <= 3 else (16 if long_ else 22), color=CREAM)
        text(s, x, y + 200, cw, 200, [P((t if long_ else t.upper(), st), line=0.98)])
        if arrows and i < n - 1:
            text(s, x + cw + gap / 2, y + 60, aw, 120, [P(('→', dict(font=HEAD, size=40, color=GOLD)), align=PP_ALIGN.CENTER)],
                 anchor=MSO_ANCHOR.MIDDLE)


def key_card(d, s, sl):
    tx = [l for sh, l in sl.texts]
    lbl, trm, exp = tx[0][0], ' '.join(tx[1]), ' '.join(tx[2])
    chip(s, lbl.title())
    h2(s, sl.title or '')
    paper(s, 128, 360, 1000, 440)
    fs = 46 if len(trm) <= 22 else 34
    text(s, 128, 360, 1000, 440, [
        P((lbl.upper(), dict(font=SLAB, size=13, bold=True, color=RUST, spc=200)), after=10),
        P((trm, dict(font=HEAD, size=fs, color=BROWN)), line=0.95),
    ], anchor=MSO_ANCHOR.MIDDLE, margin=(56, 50, 56, 50))
    text(s, 1184, 360, 608, 440, [P((exp, dict(size=24, color=CREAM)), line=1.1)], anchor=MSO_ANCHOR.MIDDLE)


def compare(d, s, sl):
    tl = sl.title or ''
    hdr = not sl.table[0][0].strip() or len(sl.table[0]) >= 3
    ch = 'Compare' if re.search(r' versus | vs |differ|which|compar', tl.lower()) else 'At a glance'
    chip(s, ch)
    h2(s, tl)
    rows = sl.table
    huge = len(rows) <= 5
    rowh = 66 if huge else 54
    size = 20 if huge else 17
    h = rowh * len(rows) + 44
    y = 330 + max(0, (600 - h) / 2) * 0.5
    paper(s, 128, y, 1664, h)
    ledger(s, 150, y + 22, 1620, rows, header=hdr, size=size, rowh=rowh, hsize=14 if huge else 13)


def rule_card(d, s, sl):
    a, b = split_title(sl.title or '')
    chip(s, a or 'Journal entry')
    h2(s, b)
    card, cap = None, []
    for sh, l in sl.texts:
        if l and l[0] == 'Check':
            card = l
        else:
            cap.append(' '.join(l))
    rows = sl.table
    big = len(rows) <= 5
    rowh = 62 if big else 50
    size = 19 if big else 16
    h = rowh * len(rows) + 40
    y = 340
    paper(s, 128, y, 1200, h)
    ledger(s, 148, y + 20, 1160, rows, jrnl=True, size=size, rowh=rowh, colw=[720, 220, 220])
    cy = y + h + 26
    for c in cap:
        text(s, 128, cy, 1200, 60, [P((c, dict(font=SLAB, size=16, bold=True, color=GOLD_HI)), line=1.05)])
        cy += 60
    checks_box(s, 1392, y, 400, max(300, 90 + 52 * (len(card) - 1)), card[0], card[1:])


def work_card(d, s, sl):
    a, b = split_title(sl.title or '')
    chip(s, a or 'Work it through')
    h2(s, b)
    card, cap = None, []
    for sh, l in sl.texts:
        if l and l[0].startswith('Work it through'):
            card = l
        else:
            cap.append(' '.join(l))
    rows = sl.table
    lastlab = rows[-1][0].strip().lower()
    tot = len(rows) >= 3 and re.match(r'^(net |total|book value|ending|gross profit|balance|adjusted|carrying|cost of goods sold|=)', lastlab)
    rh = 58 if len(rows) <= 6 else 50
    head_h = 54 if cap else 0
    h = head_h + rh * len(rows) + 50
    y, x, w = 340, 128, 1200
    paper(s, x, y, w, h)
    if cap:
        text(s, x + 44, y + 26, w - 88, 40, [P((cap[0].upper(), dict(font=SLAB, size=15, bold=True, color=BROWN, spc=60)))])
    vals = []
    yy = y + 26 + head_h
    for i, r in enumerate(rows):
        lab, val = r[0], r[-1]
        last = tot and i == len(rows) - 1
        ind = 30 if lab.startswith(('Less', 'Add', 'Plus', 'Minus')) else 0
        size = 19 if last else 17
        if last:
            hline(s, x + 44, yy + 2, w - 88, BROWN, 4)
        text(s, x + 44 + ind, yy, w - 400, rh, [P((lab, dict(size=size, bold=bool(last), color=INK)))], anchor=MSO_ANCHOR.MIDDLE)
        v = text(s, x + w - 344, yy, 300, rh, [P((val, dict(font=SLAB, size=size, bold=True, color=RUST if neg(val) else INK)),
                                                 align=PP_ALIGN.RIGHT)], anchor=MSO_ANCHOR.MIDDLE)
        vals.append(v)
        if not last and i < len(rows) - 1:
            hline(s, x + 44, yy + rh, w - 88, DASH, 2, dash=True)
        yy += rh
    checks_box(s, 1392, y, 400, 330, card[0], [' '.join(card[1:])], mark=None, note='Click to reveal each figure.')
    appear_on_click(s, vals)


def tacct(d, s, sl):
    tx = [l for sh, l in sl.texts]
    nm, left, right, bal = tx[0][0], tx[1], tx[2], ' '.join(tx[3]) if len(tx) > 3 else ''
    a, b = split_title(sl.title or '')
    chip(s, a or 'Post it')
    h2(s, b)
    x, y, w = 510, 330, 900
    rows = max(len(left), len(right))
    h = 120 + rows * 64 + 110
    paper(s, x, y, w, h)
    text(s, x, y + 24, w, 60, [P((nm, dict(font=HEAD, size=24, color=BROWN)), align=PP_ALIGN.CENTER)])
    hline(s, x + 50, y + 100, w - 100, BROWN, 6)
    vline(s, x + w / 2, y + 100, rows * 64 + 30, BROWN, 6)
    for col, vals in ((0, left), (1, right)):
        for i, v in enumerate(vals):
            text(s, x + 50 + col * (w / 2 - 50), y + 120 + i * 64, w / 2 - 100, 60,
                 [P((v, dict(font=SLAB, size=20, bold=True, color=INK)), align=PP_ALIGN.RIGHT)], anchor=MSO_ANCHOR.MIDDLE)
    if bal:
        bsh = text(s, x, y + 140 + rows * 64, w, 60, [P((bal, dict(font=HEAD, size=20, color=TEAL)), align=PP_ALIGN.CENTER)],
                   anchor=MSO_ANCHOR.MIDDLE)
        appear_on_click(s, [bsh])


def situation(d, s, sl):
    a, b = split_title(sl.title or '')
    chip(s, a or 'Case study')
    h2(s, b)
    sit = sl.texts[0][1]
    rest = sl.items()[1:]
    grp, qs = rest[0], rest[1:]
    body = ' '.join(sit[1:])
    fs = 18 if len(body) < 330 else (16 if len(body) < 480 else 14.5)
    paper(s, 128, 330, 940, 620)
    text(s, 128, 330, 940, 620, [
        P((sit[0].upper(), dict(font=SLAB, size=14, bold=True, color=RUST, spc=120)), after=8),
        P((body, dict(size=fs, color=INK)), line=1.15),
    ], margin=(40, 34, 40, 30))
    x, w = 1124, 668
    text(s, x, 360, w, 40, [P((grp.upper(), dict(font=SLAB, size=14, bold=True, color=GOLD, spc=100)))])
    n = len(qs)
    rh = min(130, 520 / max(n, 1))
    for i, q in enumerate(qs):
        yy = 410 + i * rh
        text(s, x, yy, 56, rh - 8, [P((str(i + 1), dict(font=HEAD, size=26, color=GOLD)))], anchor=MSO_ANCHOR.MIDDLE)
        text(s, x + 62, yy, w - 62, rh - 8, [P((q, dict(size=18 if len(q) < 90 else 16, color=CREAM)), line=1.05)],
             anchor=MSO_ANCHOR.MIDDLE)
        hline(s, x, yy + rh - 2, w, RULE, 3)


def exam(d, s, sl):
    chip(s, 'Exam practice')
    text(s, 128, 172, 1664, 150, [P(*title_runs(s, 'Try it under exam conditions', 34, n_words=3))])
    tx = [' '.join(l) for sh, l in sl.texts]
    qs = [(tx[i], tx[i + 1], tx[i + 2]) for i in range(0, len(tx) - 2, 3)]
    n = len(qs)
    gap = 26
    ch = min(190, (600 - gap * (n - 1)) / n)
    for i, (q, ask, mk) in enumerate(qs):
        y = 340 + i * (ch + gap)
        paper(s, 128, y, 1664, ch)
        text(s, 160, y, 120, ch, [P((q, dict(font=HEAD, size=36, color=GOLD)))], anchor=MSO_ANCHOR.MIDDLE)
        text(s, 290, y, 1250, ch, [P((ask, dict(size=21 if len(ask) < 120 else 18, color=INK)), line=1.08)],
             anchor=MSO_ANCHOR.MIDDLE, margin=(0, 10, 0, 10))
        text(s, 1580, y + ch / 2 - 30, 180, 60, [P((mk, dict(font=HEAD, size=14, color=PAPER)), align=PP_ALIGN.CENTER)],
             anchor=MSO_ANCHOR.MIDDLE, fill=TEAL)
    return True


def minutes(d, s, sl):
    a, b = split_title(sl.title or '')
    tx = [l for sh, l in sl.texts]
    mins, word, who, prompt, share = tx[0][0], tx[1][0], tx[2][0], ' '.join(tx[3]), tx[4]
    text(s, 128, 250, 360, 330, [P((mins, dict(font=HEAD, size=150 if len(mins) == 1 else 120, color=BROWN, spc=-300)), line=0.85)],
         anchor=MSO_ANCHOR.BOTTOM)
    text(s, 128, 590, 360, 50, [P((word.upper(), dict(font=SLAB, size=17, bold=True, color=BROWN)))])
    text(s, 110, 670, 70 + len(who) * 27, 60, [P((who.upper(), dict(font=HEAD, size=16, color=BROWN, spc=150)), align=PP_ALIGN.CENTER)],
         anchor=MSO_ANCHOR.MIDDLE, line=BROWN, lw=5, rot=-7)
    x, w = 540, 1252
    chip(s, a or 'Activity', x=x, y=190)
    h2(s, b, x=x, y=250, w=w, sizes=(32, 27, 23), cuts=(24, 34))
    fs = 20 if len(prompt) < 200 else 17
    ph = 250 if len(prompt) < 200 else 290
    text(s, x, 370, w, ph, [P((prompt, dict(size=fs, color=INK)), line=1.15)], anchor=MSO_ANCHOR.MIDDLE,
         fill=PAPER, shadow=True, margin=(40, 26, 40, 26))
    py = 370 + ph + 30
    text(s, x, py, 50 + len(share[0]) * 19.5, 52, [P((share[0].upper(), dict(font=HEAD, size=14, color=BROWN, spc=80)), align=PP_ALIGN.CENTER)],
         anchor=MSO_ANCHOR.MIDDLE, fill=CREAM, line=GOLD, lw=4)
    text(s, x, py + 70, w, 90, [P((' '.join(share[1:]), dict(size=15, color=INK)), line=1.1)])
    return True


def block_card(d, s, sl):
    a, b = split_title(sl.title or '')
    card = sl.texts[0][1]
    chip(s, a or 'Plan')
    text(s, 128, 172, 520, 260, [P(*title_runs(s, b, 34), line=0.95)])
    hb = 80 + sum(44 if len(c) < 30 else 72 for c in card[1:])
    checks_box(s, 128, 950 - hb - 20, 520, hb, card[0], card[1:], mark='num')
    rows = sl.table
    rowh = min(56, 640 / len(rows))
    h = rowh * len(rows) + 40
    y = 120 + (860 - h) / 2
    paper(s, 712, y, 1080, h)
    ledger(s, 732, y + 20, 1040, rows, size=15 if len(rows) > 8 else 17, rowh=rowh, colw=[600, 240, 200], label_bold=False)
    return True


def warmup(d, s, sl):
    q = ' '.join(sl.texts[0][1])
    chip(s, 'Warm-up')
    text(s, 128, 172, 1664, 150, [P(*title_runs(s, 'Before we start: think it through', 34, n_words=3))])
    paper(s, 128, 360, 960, 470, rot=-2.2)
    text(s, 128, 360, 960, 470, [
        P(('THINK ABOUT THIS', dict(font=SLAB, size=13, bold=True, color=RUST, spc=120)), after=12),
        P((q, dict(size=24, color=INK)), line=1.12),
    ], rot=-2.2, anchor=MSO_ANCHOR.MIDDLE, margin=(48, 40, 48, 40))
    ins = sl.texts[1][1]
    rh = 470 / len(ins)
    for i, t in enumerate(ins):
        y = 360 + i * rh
        rect(s, 1160, y + 12, 8, rh - 34, fill=BROWN)
        text(s, 1190, y + 6, 600, rh - 22, [P((t, dict(size=18, color=INK)), line=1.1)], anchor=MSO_ANCHOR.MIDDLE)
    return True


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


def micro(d, s, sl):
    tx = [l for sh, l in sl.texts]
    ch, title, how, url, scan = tx[0][0], tx[1][0], tx[2], tx[3][0], tx[4]
    chip(s, re.sub(r'\s+·\s+', ' · ', ch))
    w = 1100
    h2(s, title, y=220, w=w, sizes=(34, 30, 26), cuts=(28, 40))
    text(s, 128, 390, w, 50, [P((how[0], dict(font=SLAB, size=18, bold=True, color=GOLD)))])
    yy = how_list(s, 128, 450, w, how[1:])
    link(s, 128, yy + 30, w, url)
    qr_card(s, sl, scan[0], scan[1] if len(scan) > 1 else '')


def next_(d, s, sl):
    tx = [l for sh, l in sl.texts]
    title, lst = tx[0][0], tx[1]
    nxt = next((l[0] for l in tx[2:] if l[0].startswith('Next')), '')
    scan = next(l for l in tx[2:] if l[0].startswith('Scan'))
    url = next(l[0] for l in tx[2:] if 'andrewprimmer.com' in l[0])
    chip(s, title)
    w = 1100
    h2(s, lst[0], y=200, w=w, sizes=(34, 30, 26), cuts=(28, 40))
    yy = how_list(s, 128, 330, w, lst[1:], rh=66)
    if nxt:
        nh = 50 if len(nxt) <= 60 else 90
        text(s, 128, yy + 20, w, nh, [P((nxt, dict(font=SLAB, size=18, bold=True, color=GOLD)), line=1.05)])
        yy += nh + 20
    link(s, 128, yy + 20, w, url)
    qr_card(s, sl, ' '.join(scan))


BUILD = {'cover': cover, 'outcome': outcome, 'take': take, 'item': item, 'step': step, 'key-card': key_card,
         'compare': compare, 'rule-card': rule_card, 'work-card': work_card, 'tacct': tacct,
         'situation': situation, 'exam': exam, 'minutes': minutes, 'block-card': block_card,
         'warmup-q': warmup, 'micro': micro, 'next': next_}
GOLD_KINDS = {'exam', 'minutes', 'block-card', 'warmup-q'}


def set_link_colour(prs):
    from pptx.opc.constants import RELATIONSHIP_TYPE as RT
    theme = prs.slide_master.part.part_related_by(RT.THEME)
    xml = theme.blob.decode('utf8')
    xml = re.sub(r'<a:hlink>.*?</a:hlink>', f'<a:hlink><a:srgbClr val="{GOLD}"/></a:hlink>', xml, flags=re.S)
    xml = re.sub(r'<a:folHlink>.*?</a:folHlink>', f'<a:folHlink><a:srgbClr val="{GOLD_HI}"/></a:folHlink>', xml, flags=re.S)
    theme._blob = xml.encode('utf8')


def build(L):
    src = Presentation(os.path.join(ROOT, 'source', 'lecture-pptx', f'ACCT211-Lecture-{L:02d}.pptx'))
    d = Deck(L)
    slides = list(src.slides)
    script = decks.load_script(L)
    for i, x in enumerate(slides, 1):
        sl = S(x)
        kind = sl.kind(i == len(slides))
        if kind not in BUILD:
            raise SystemExit(f'Unknown slide type: lecture {L} slide {i} {sl.names}')
        s = d.slide(gold=kind in GOLD_KINDS)
        BUILD[kind](d, s, sl)
        if kind != 'cover':
            d.footer(s)
        notes = script.get(i, sl.notes)
        if notes:
            s.notes_slide.notes_text_frame.text = notes
    core = d.prs.core_properties
    core.title = f'ACCT 211 Lecture {L}'
    core.author = 'Andrew Primmer'
    set_link_colour(d.prs)
    out = os.path.join(ROOT, 'slides', f'ACCT211-Lecture-{L:02d}.pptx')
    d.prs.save(out)
    return len(slides)


if __name__ == '__main__':
    only = [int(a) for a in sys.argv[2:]] or range(1, 15)
    for L in only:
        print(L, build(L))
