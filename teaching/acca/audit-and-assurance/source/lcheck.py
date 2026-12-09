"""Layout check for the landscape lecture video scenes: flags text that would overlap or overflow."""
import json, glob, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lecture_render as LR
from lecture_render import F, W, BOTTOM, wrap, money, timeline
from PIL import Image, ImageDraw
d = ImageDraw.Draw(Image.new("RGB", (10, 10)))
bad = 0
def flag(*a):
    global bad; bad += 1; print(*a)
for f in sorted(glob.glob(LR.ROOT + "/lectures/L*.json")):
    L = json.load(open(f)); n = L["meta"]["n"]
    for idx, (ch, head, sc, parts) in enumerate(timeline(L)):
        t = sc["type"]; tag = f"L{n} #{idx} {t} {sc.get('heading', sc.get('q', ''))[:40]!r}"
        if t == "table":
            rows = sc["rows"]; cols = sc.get("cols"); y0 = 250
            rh = min(74, (BOTTOM - y0 - 60) / max(len(rows), 1)); fs = 38 if rh >= 62 else 32
            if cols:
                nv = len(cols); xs = [W - 110 - (nv - 1 - k) * 300 for k in range(nv)]
            else: xs = [W - 110]
            for r in rows:
                lab = r[0]; vals = r[1:1 + len(cols)] if cols else [r[1] if len(r) > 1 else ""]
                lw = d.textlength(lab, font=F(fs, "Bold")); x = 110
                first_v = vals[0] if vals else ""
                vw = d.textlength(money(first_v), font=F(fs, "SemiBold"))
                if x + lw + 30 > xs[0] - vw: flag(tag, "TABLE overlap", r)
                if cols:
                    for k in range(1, len(vals)):
                        if d.textlength(money(vals[k]), font=F(fs, "SemiBold")) > 280: flag(tag, "TABLE col wide", r)
            if len(rows) > 10: flag(tag, "TABLE rows", len(rows))
        elif t == "compare":
            rows = sc["rows"]; y = 250 + 60; rh = min(110, (BOTTOM - y) / max(len(rows), 1) - 14)
            one = len(sc["cols"]) == 1
            for r in rows:
                cells = [(r[0], 480, "Medium")] + ([(r[1], 1160, "SemiBold")] if one or len(r) == 2 else [(r[1], 560, "SemiBold"), (r[2], 560, "SemiBold")])
                for txt, mw, w in cells:
                    if len(wrap(d, txt, F(34, w), mw)) * 42 > rh + 6: flag(tag, "COMPARE cell too tall", txt)
        elif t in ("list", "flow", "bullets"):
            items = sc["items"]; nn = len(items); y = 250
            hgt = min(110, (BOTTOM - y - 18 * (nn - 1)) / max(nn, 1)); fs = 40 if hgt >= 90 else 34
            if t == "flow" and nn <= 5:
                bw = (1740 - 60 * (nn - 1)) / nn
                for it in items:
                    if len(wrap(d, it, F(38, "SemiBold"), bw - 40)) > 5: flag(tag, "FLOW box", it)
                continue
            for it in items:
                ls = wrap(d, it, F(fs - 6, "SemiBold"), W - 90 - 190 - 30)
                if len(ls) * (fs - 6) * 1.15 > hgt + 4: flag(tag, "LIST item tall", it)
            if nn > 9: flag(tag, "LIST n", nn)
        elif t == "text":
            y = 250
            for p in sc["paras"]: y += len(wrap(d, p, F(42, "Medium"), 1700)) * 42 * 1.3 + 26
            if y > BOTTOM: flag(tag, "TEXT overflow", int(y - BOTTOM))
        elif t in ("ask", "quiz"):
            q = sc["q"]; fq = F(52 if len(q) < 160 else 42, "Bold")
            y = 200 + len(wrap(d, q, fq, 1740)) * fq.size * 1.16 + 24
            if t == "quiz":
                for o in sc["opts"]:
                    if d.textlength(o, font=F(38, "SemiBold")) > W - 90 - 200 - 20: flag(tag, "QUIZ opt long", o)
                if y + len(sc["opts"]) * 80 > BOTTOM: flag(tag, "QUIZ overflow")
            elif sc.get("a"):
                ah = 60 + 50 * len(wrap(d, sc["a"], F(38, "Medium"), 1660))
                if y + ah > BOTTOM: flag(tag, "ASK overflow", int(y + ah - BOTTOM))
        elif t in ("key", "define", "recap"):
            big = sc["big"]; size = sc.get("size", 120 if len(big) < 20 else (96 if len(big) < 36 else 72))
            y = 270 + len(wrap(d, big, F(size, "Black"), 1650)) * size * 1.08 + 30
            for s in sc.get("sub", []): y += len(wrap(d, s, F(42, "Medium"), 1500)) * 42 * 1.18 + 6
            if y > BOTTOM: flag(tag, "KEY overflow", int(y - BOTTOM))
        elif t == "formula":
            if len(wrap(d, sc["big"], F(76, "Bold"), 1300)) > 2: flag(tag, "FORMULA long", sc["big"])
        elif t == "section":
            if len(wrap(d, sc["big"], F(80, "Bold"), 1600)) > 3: flag(tag, "SECTION long")
print("lecture layout issues", bad)
