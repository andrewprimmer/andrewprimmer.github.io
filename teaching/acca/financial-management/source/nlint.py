"""Layout lint for full-lecture (landscape) scenes in narration/L*.json."""
import json, glob, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.environ.get("FM_ROOT", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from render import F, money, wrap
from PIL import Image, ImageDraw
d = ImageDraw.Draw(Image.new("RGB", (10, 10)))
W, BOTTOM = 1920, 1080 - 170
def head_y(h): return 130 + len(wrap(d, h, F(58, "Bold"), 1740)) * 70 + 44
bad = 0
for f in sorted(glob.glob(ROOT + "/narration/L*.json")):
    n = json.load(open(f)); L = os.path.basename(f)[:3]
    for ti, t in enumerate(n["topics"]):
        for sc in t["deep"]:
            ty = sc["type"]; tag = f"{L} t{ti+1} {ty} '{sc.get('heading', sc.get('big', ''))[:30]}'"
            if ty == "table":
                y = head_y(sc["heading"]); rows = sc["rows"]; cols = sc.get("cols")
                if cols: y += 50
                rh = min(74, (BOTTOM - y - 60) / max(len(rows), 1)); fs = 38 if rh >= 62 else 32
                if rh < 48: print(tag, "too many rows", len(rows)); bad += 1
                nv = len(cols) if cols else 1
                xs = [W - 110 - (nv - 1 - k) * 300 for k in range(nv)]
                for r in rows:
                    st = r[-1] if isinstance(r[-1], str) and r[-1] in ("total", "head", "indent") and len(r) > nv + 1 else ""
                    x = 160 if st == "indent" else 110
                    lw = d.textlength(str(r[0]), font=F(fs, "Bold"))
                    vals = r[1:1 + nv]
                    vw = max([d.textlength(money(v), font=F(fs, "Bold")) for v in vals] or [0])
                    if x + lw + 30 > xs[0] - (vw if nv == 1 else max(vw, 0)):
                        print(tag, "label overlaps", r[0], int(x + lw + 30 - (xs[0] - vw))); bad += 1
                    if nv > 1:
                        for v in vals:
                            if d.textlength(money(v), font=F(fs, "Bold")) > 280: print(tag, "value too wide", v); bad += 1
            if ty == "compare":
                y = head_y(sc["heading"]) + 60; rows = sc["rows"]
                rh = min(110, (BOTTOM - y) / max(len(rows), 1) - 14)
                one = len(sc["cols"]) == 1
                for r in rows:
                    cells = [(r[0], 480)] + ([(r[1], 1160)] if one or len(r) == 2 else [(r[1], 560), (r[2], 560)])
                    for txt, mw in cells:
                        nl = len(wrap(d, str(txt), F(34, "Medium"), mw))
                        if nl * 42 > rh + 4: print(tag, "cell overflows", txt, nl, int(rh)); bad += 1
            if ty in ("list", "flow", "bullets"):
                y = head_y(sc["heading"]); k = len(sc["items"])
                if ty == "flow" and k <= 5:
                    bw = (1740 - 60 * (k - 1)) / k
                    for it in sc["items"]:
                        if len(wrap(d, it, F(38, "SemiBold"), bw - 40)) > 4: print(tag, "flow box text long", it); bad += 1
                else:
                    hgt = min(110, (BOTTOM - y - 18 * (k - 1)) / max(k, 1))
                    if hgt < 60: print(tag, "too many items", k); bad += 1
            if ty == "text":
                y = head_y(sc["heading"])
                for p in sc["paras"]: y += len(wrap(d, p, F(42, "Medium"), 1700)) * 55 + 26
                if y > BOTTOM + 10: print(tag, "text too long", int(y - BOTTOM)); bad += 1
print("narration layout issues", bad)
