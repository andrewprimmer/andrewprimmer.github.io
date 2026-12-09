import os as _o; ROOT = _o.environ.get("LW_ROOT", _o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))))
import json, glob, sys
sys.path.insert(0, ROOT + "/src")
import lecture_render as LR
from render import F, money, wrap
from PIL import Image, ImageDraw
W, BOTTOM = LR.W, LR.BOTTOM
d = ImageDraw.Draw(Image.new("RGB", (10, 10)))
def head_y(h): return 130 + len(wrap(d, h, F(58, "Bold"), 1740)) * 58 * 1.22 + 44
bad = 0
for f in sorted(glob.glob(ROOT + "/narration/L*.json")):
    N = json.load(open(f)); n = f[-7:-5]
    scenes = [s for t in N["topics"] for s in t["deep"]]
    for s in scenes:
        t = s["type"]; tag = f"L{n} {t} '{s.get('heading', s.get('big', s.get('q','')))[:40]}'"
        if t == "text":
            y = head_y(s["heading"]); fs = 42
            while fs > 28 and y + sum(len(wrap(d, p, F(fs, "Medium"), 1700)) * fs * 1.3 + 26 for p in s["paras"]) > BOTTOM: fs -= 2
            end = y + sum(len(wrap(d, p, F(fs, "Medium"), 1700)) * fs * 1.3 + 26 for p in s["paras"])
            if end > BOTTOM: print(tag, "TEXT overflow", int(end - BOTTOM)); bad += 1
            elif fs < 34: print(tag, "text small fs", fs)
        elif t == "table":
            ncol = len(s["cols"]) if s.get("cols") else 1
            fs = 26
            for r in s["rows"]:
                lw = d.textlength(r[0], font=F(fs, "Medium")) + 110; vals = r[1:1 + ncol]
                vw = [d.textlength(money(v), font=F(fs, "SemiBold")) for v in vals]
                if ncol == 1: over = lw + 40 + vw[0] - (W - 110)
                else: over = max(lw + 40 - (W - 110 - (ncol - 1) * 300 - max(vw)), max(vw) - 280)
                if over > 0: print(tag, "TABLE row", r[:2], int(over)); bad += 1
            y = head_y(s["heading"]) + (50 if s.get("cols") else 0)
            if len(s["rows"]) > 9: print(tag, "TABLE many rows", len(s["rows"]))
        elif t == "compare":
            y = head_y(s["heading"]) + 60; rows = s["rows"]; rh = min(110, (BOTTOM - y) / len(rows) - 14)
            for r in rows:
                cells = [(r[0], 480, "Medium")] + ([(r[1], 1160, "SemiBold")] if len(r) == 2 else [(r[1], 560, "SemiBold"), (r[2], 560, "SemiBold")])
                for txt, mw, w in cells:
                    if len(wrap(d, txt, F(34, w), mw)) * 42 > rh: print(tag, "COMPARE cell", txt[:40]); bad += 1
        elif t in ("list", "flow", "bullets"):
            y = head_y(s["heading"]); nn = len(s["items"]); hgt = min(110, (BOTTOM - y - 18 * (nn - 1)) / nn); fs = 40 if hgt >= 90 else 34
            if t == "flow" and nn <= 5: continue
            for it in s["items"]:
                ls = wrap(d, it, F(fs, "SemiBold"), W - 90 - 190 - 30)
                if len(ls) > 1: ls = wrap(d, it, F(fs - 6, "SemiBold"), W - 90 - 190 - 30)
                if len(ls) * (fs - 6) * 1.15 > hgt: print(tag, "LIST item", it[:40]); bad += 1
        elif t == "formula":
            if len(wrap(d, s["big"], F(76, "Bold"), 1300)) > 2: print(tag, "FORMULA big"); bad += 1
        elif t in ("quiz",):
            for o in s["opts"]:
                if d.textlength(o, font=F(38, "SemiBold")) > W - 90 - 200 - 20: print(tag, "QUIZ opt", o); bad += 1
        elif t == "ask":
            pass
print("deep issues", bad)
