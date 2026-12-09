#!/usr/bin/env python3
"""Render the full narrated lecture video (YouTube, 1920x1080) for one ACCA LW lecture.

Usage: lecture_render.py lectures/L01.json OUTDIR
Writes OUTDIR/ACCA-LW-Lecture-01.mp4, .srt (captions) and -chapters.txt (YouTube chapters).

The video walks through the lecture in the order of the two-hour deck:
title, outcomes, warm-up, then for each of the six topics the microteach scenes
(same narration as the phone videos), the deeper teaching scenes and the activity,
then the case study, exam practice and takeaways. Same voice as the microteaches.
"""
import json, os, re, subprocess, sys, tempfile
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render as R
from render import F, tts, say_text, split_sentences, chunks, money, wrap, rr

W, H, SR = 1920, 1080, R.SR
BG, GOLD, TEAL, CARD, WHITE, SOFT, CAPBG, DIM, NAVY = R.BG, R.GOLD, R.TEAL, R.CARD, R.WHITE, R.SOFT, R.CAPBG, R.DIM, R.NAVY
PAUSE = 5.0  # seconds of countdown when the viewer is asked to pause

def ctext(d, x, y, text, font, fill, maxw, gap=1.18, anchor="ma"):
    for ln in wrap(d, text, font, maxw):
        d.text((x, y), ln, font=font, fill=fill, anchor=anchor); y += font.size * gap
    return y

def ltext(d, x, y, text, font, fill, maxw, gap=1.22):
    for ln in wrap(d, text, font, maxw):
        d.text((x, y), ln, font=font, fill=fill); y += font.size * gap
    return y

def pill(d, x, y, text, fill, fg=NAVY, size=28):
    f = F(size, "SemiBold"); tw = d.textlength(text, font=f); h = size + 20
    rr(d, (x, y, x + tw + 36, y + h), fill, r=h // 2)
    d.text((x + 18, y + h / 2), text, font=f, fill=fg, anchor="lm")

def base(head, progress):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, int(W * progress), 8), fill=GOLD)
    pill(d, 70, 40, head, GOLD, size=26)
    return im, d

def heading(d, text, y=130):
    y2 = ltext(d, 90, y, text, F(58, "Bold"), WHITE, 1740)
    d.rectangle((90, y2 + 4, 210, y2 + 11), fill=GOLD)
    return y2 + 44

def caption(d, text):
    if not text: return
    f = F(40, "SemiBold"); lines = wrap(d, text, f, 1500)
    h = len(lines) * 52 + 30; y0 = H - 40 - h
    rr(d, (160, y0, W - 160, y0 + h), CAPBG, r=16)
    y = y0 + 16
    for ln in lines:
        d.text((W / 2, y), ln, font=f, fill=WHITE, anchor="ma"); y += 52

BOTTOM = H - 170  # content must stay above the caption band

def draw(sc, reveal, state, d):
    t = sc["type"]
    if t == "cover":
        d.text((W / 2, 230), sc["kicker"], font=F(44, "SemiBold"), fill=GOLD, anchor="ma")
        y = ctext(d, W / 2, 320, sc["big"], F(96, "Black"), WHITE, 1600, 1.08)
        for s in sc.get("sub", []): y = ctext(d, W / 2, y + 30, s, F(40, "Medium"), SOFT, 1500)
    elif t == "section":
        d.text((W / 2, 250), sc["num"], font=F(200, "Black"), fill=GOLD, anchor="ma")
        y = ctext(d, W / 2, 520, sc["big"], F(80, "Bold"), WHITE, 1600, 1.1)
        if sc.get("sub"): ctext(d, W / 2, y + 24, sc["sub"], F(40, "Medium"), SOFT, 1500)
    elif t in ("key", "define", "recap"):
        tag = sc.get("tag", {"key": "KEY IDEA", "define": "DEFINITION", "recap": "RECAP"}[t])
        f = F(28, "SemiBold"); tw = d.textlength(tag, font=f)
        pill(d, W / 2 - (tw + 36) / 2, 170, tag, TEAL, size=28)
        big = sc["big"]; size = sc.get("size", 120 if len(big) < 20 else (96 if len(big) < 36 else 72))
        y = ctext(d, W / 2, 270, big, F(size, "Black"), WHITE, 1650, 1.08) + 30
        for s in sc.get("sub", []): y = ctext(d, W / 2, y, s, F(42, "Medium"), SOFT, 1500) + 6
    elif t in ("list", "flow", "bullets"):
        y = heading(d, sc["heading"])
        items = sc["items"]; n = len(items)
        avail = BOTTOM - y; hgt = min(110, (avail - 18 * (n - 1)) / max(n, 1)); fs = 40 if hgt >= 90 else 34
        if t == "flow" and n <= 5:  # horizontal boxes with arrows
            bw = (1740 - 60 * (n - 1)) / n
            for i, it in enumerate(items[:reveal]):
                x0 = 90 + i * (bw + 60)
                rr(d, (x0, y + 40, x0 + bw, y + 300), CARD, outline=TEAL, width=4)
                ctext(d, x0 + bw / 2, y + 120, it, F(38, "SemiBold"), WHITE, bw - 40)
                if i < n - 1: d.polygon([(x0 + bw + 14, y + 150), (x0 + bw + 14, y + 190), (x0 + bw + 46, y + 170)], fill=GOLD)
            return
        for i, it in enumerate(items):
            if i >= reveal: break
            rr(d, (90, y, W - 90, y + hgt), CARD)
            if t != "bullets":
                lab = str(i + 1) if sc.get("labels", "num") == "num" else "ABCDEFGH"[i]
                d.ellipse((116, y + hgt / 2 - 24, 164, y + hgt / 2 + 24), fill=GOLD)
                d.text((140, y + hgt / 2), lab, font=F(28, "Bold"), fill=NAVY, anchor="mm"); x0 = 190
            else:
                d.ellipse((124, y + hgt / 2 - 9, 142, y + hgt / 2 + 9), fill=GOLD); x0 = 170
            lines = wrap(d, it, F(fs, "SemiBold"), W - 90 - x0 - 30)
            if len(lines) > 1: f2 = F(fs - 6, "SemiBold"); lines = wrap(d, it, f2, W - 90 - x0 - 30)
            else: f2 = F(fs, "SemiBold")
            yy = y + hgt / 2 - len(lines) * f2.size * 0.58
            for ln in lines: d.text((x0, yy), ln, font=f2, fill=WHITE); yy += f2.size * 1.15
            y += hgt + 18
    elif t == "table":
        y = heading(d, sc["heading"]); rows = sc["rows"]
        rh = min(74, (BOTTOM - y - 60) / max(len(rows), 1)); fs = 38 if rh >= 62 else 32
        def _fits(fs):
            ncol = len(sc["cols"]) if sc.get("cols") else 1
            for r in rows:
                lw = d.textlength(r[0], font=F(fs, "Medium")) + 110
                vals = r[1:1 + ncol]
                if ncol == 1:
                    if lw + 40 + d.textlength(money(vals[0] if vals else ""), font=F(fs, "SemiBold")) > W - 110: return False
                else:
                    if lw + 40 > W - 110 - (ncol - 1) * 300 - max(d.textlength(money(v), font=F(fs, "SemiBold")) for v in vals): return False
            return True
        while fs > 26 and not _fits(fs): fs -= 2
        cols = sc.get("cols")  # optional header labels for value columns
        multi = cols is not None
        if multi:
            nv = len(cols); xs = [W - 110 - (nv - 1 - k) * 300 for k in range(nv)]
            for k, c in enumerate(cols): d.text((xs[k], y), c, font=F(30, "Bold"), fill=SOFT, anchor="ra")
            y += 50
        for i, r in enumerate(rows):
            if i >= reveal: break
            if multi:
                lab = r[0]; vals = r[1:1 + len(cols)]; style = r[1 + len(cols)] if len(r) > 1 + len(cols) else ""
            else:
                lab = r[0]; vals = [r[1] if len(r) > 1 else ""]; style = r[2] if len(r) > 2 else ""
                xs = [W - 110]
            col = GOLD if style == "total" else (SOFT if style == "head" else WHITE)
            if style == "total": d.line((min(xs) - 260, y + 2, W - 100, y + 2), fill=WHITE, width=3)
            x = 160 if style == "indent" else 110
            d.text((x, y + 12), lab, font=F(fs, "Bold" if style in ("total", "head") else "Medium"), fill=col)
            for xv, v in zip(xs, vals): d.text((xv, y + 12), money(v), font=F(fs, "Bold" if style == "total" else "SemiBold"), fill=col, anchor="ra")
            y += rh
        if sc.get("note") and reveal >= len(rows): ltext(d, 110, y + 14, sc["note"], F(34, "Medium"), SOFT, 1700)
    elif t == "compare":
        y = heading(d, sc["heading"]); cols = list(sc["cols"]); xa, xb = 640, 1240
        one = len(cols) == 1
        d.text((xa, y), cols[0], font=F(36, "Bold"), fill=GOLD)
        if not one: d.text((xb, y), cols[1], font=F(36, "Bold"), fill=TEAL)
        y += 60
        rows = sc["rows"]; rh = min(110, (BOTTOM - y) / max(len(rows), 1) - 14)
        for i, r in enumerate(rows):
            if i >= reveal: break
            rr(d, (90, y, W - 90, y + rh), CARD)
            cells = ((120, r[0], F(34, "Medium"), 480, SOFT), (xa, r[1], F(34, "SemiBold"), 1160, WHITE)) if one or len(r) == 2 else ((120, r[0], F(34, "Medium"), 480, SOFT), (xa, r[1], F(34, "SemiBold"), 560, WHITE), (xb, r[2], F(34, "SemiBold"), 560, WHITE))
            for x, txt, f, mw, c in cells:
                ls = wrap(d, txt, f, mw); yy = y + rh / 2 - len(ls) * 21
                for ln in ls: d.text((x, yy), ln, font=f, fill=c); yy += 42
            y += rh + 14
    elif t == "text":
        y = heading(d, sc["heading"])
        fs = 42
        while fs > 28 and y + sum(len(wrap(d, p, F(fs, "Medium"), 1700)) * fs * 1.3 + 26 for p in sc["paras"]) > BOTTOM: fs -= 2
        for p in sc["paras"]: y = ltext(d, 110, y, p, F(fs, "Medium"), WHITE, 1700, 1.3) + 26
    elif t == "formula":
        y = heading(d, sc["heading"])
        rr(d, (240, y + 20, W - 240, y + 250), CARD, outline=GOLD, width=4)
        ctext(d, W / 2, y + 80, sc["big"], F(76, "Bold"), WHITE, 1300)
        yy = y + 300
        for s in sc.get("sub", []): yy = ctext(d, W / 2, yy, s, F(40, "Medium"), SOFT, 1500) + 6
    elif t in ("quiz", "ask"):
        tag = sc.get("tag", "QUICK CHECK" if t == "quiz" else "YOUR TURN")
        pill(d, 90, 120, tag, TEAL, size=28)
        y = ltext(d, 90, 200, sc["q"], F(52 if len(sc["q"]) < 160 else 42, "Bold"), WHITE, 1740, 1.16) + 24
        if t == "quiz":
            opts = sc["opts"]; h = min(96, (BOTTOM - y - 70) / len(opts) - 14)
            for i, o in enumerate(opts):
                ans = state == "reveal" and i == sc["answer"]; dim = state == "reveal" and not ans
                rr(d, (90, y, W - 90, y + h), TEAL if ans else CARD)
                d.ellipse((116, y + h / 2 - 26, 168, y + h / 2 + 26), fill=NAVY if ans else (DIM if dim else GOLD))
                d.text((142, y + h / 2), "ABCD"[i], font=F(30, "Bold"), fill=WHITE if ans or dim else NAVY, anchor="mm")
                d.text((200, y + h / 2), o, font=F(38, "SemiBold"), fill=NAVY if ans else (DIM if dim else WHITE), anchor="lm")
                y += h + 14
        elif state == "reveal" and sc.get("a"):
            rr(d, (90, y, W - 90, min(BOTTOM, y + 60 + 50 * len(wrap(d, sc["a"], F(38, "Medium"), 1660)))), CARD, outline=TEAL, width=3)
            ltext(d, 120, y + 26, sc["a"], F(38, "Medium"), WHITE, 1660, 1.25)
        if state and state.startswith("count"):
            d.text((W / 2, BOTTOM - 30), f"Pause the video and try it … {state[5:]}", font=F(46, "SemiBold"), fill=GOLD, anchor="ma")

def n_reveal(sc):
    if sc["type"] in ("list", "flow", "bullets"): return len(sc["items"])
    if sc["type"] in ("table", "compare"): return len(sc["rows"])
    return 0

def timeline(L):
    """Build the list of (chapter, header, scene, [(kind, text)]) for the whole lecture."""
    m = L["meta"]; K = L["content"]; n = m["n"]
    X = L.get("lecture") or json.load(open(f"/home/claude/lw/narration/L{n:02d}.json"))
    head = f"ACCA LW · Lecture {n}"
    out = []
    def add(ch, sc, parts): out.append((ch, head, sc, parts))
    add("Introduction", {"type": "cover", "kicker": f"ACCA Corporate and Business Law · Lecture {n}", "big": m["title"][0].upper() + m["title"][1:],
                          "sub": [f"Syllabus {m['ch']}", "Andrew Primmer · andrewprimmer.com/teaching/acca/"]}, [("say", X["intro"])])
    add(None, {"type": "list", "heading": "By the end of this lecture you can", "items": K["outcomes"]}, [("say", X["outcomes"])])
    add("Warm-up", {"type": "ask", "tag": "WARM-UP", "q": K["warmup"][0], "a": K["warmup"][1]}, [("say", X["warmup"][0]), ("pause", ""), ("say", X["warmup"][1])])
    for j, v in enumerate(L["videos"]):
        add(f"{v['id']} {v['title']}", {"type": "section", "num": v["id"], "big": v["title"], "sub": v["take"]}, [("say", X["topics"][j]["open"])])
        for sc in v["scenes"][1:]:
            parts = [("say", sc["say"])]
            if sc["type"] == "quiz": parts += [("pause", ""), ("say", sc["reveal"])]
            add(None, sc, parts)
        for sc in X["topics"][j]["deep"]:
            parts = [("say", sc["say"])]
            if sc["type"] in ("quiz", "ask"): parts += [("pause", ""), ("say", sc["reveal"])]
            add(None, sc, parts)
        act = K["acts"][j]
        add(None, {"type": "ask", "tag": "ACTIVITY", "q": act[0], "a": act[1]}, [("say", X["topics"][j]["act"][0]), ("pause", ""), ("say", X["topics"][j]["act"][1])])
    cname, situation, qs, _ = K["case"]
    add("Case study", {"type": "text", "heading": "Case study: " + cname, "paras": [situation]}, [("say", X["case"][0])])
    for i, q in enumerate(qs):
        add(None, {"type": "ask", "tag": f"CASE QUESTION {i + 1}", "q": q, "a": X["case_a"][i]}, [("say", q), ("pause", ""), ("say", X["case"][i + 1])])
    for i, e in enumerate(K["exam"]):
        add("Exam practice" if i == 0 else None, {"type": "ask", "tag": f"EXAM PRACTICE · {e[1]} MARKS", "q": e[0], "a": e[2]}, [("say", X["exam"][i][0]), ("pause", ""), ("say", X["exam"][i][1])])
    add("Summary", {"type": "list", "heading": "Key takeaways", "items": K["take"]}, [("say", X["close"])])
    return out

def srt_time(t):
    h, r = divmod(t, 3600); mnt, s = divmod(r, 60)
    return f"{int(h):02d}:{int(mnt):02d}:{int(s):02d},{int((s % 1) * 1000):03d}"

def build(lpath, outdir):
    L = json.load(open(lpath)); n = L["meta"]["n"]; stem = f"ACCA-LW-Lecture-{n:02d}"
    os.makedirs(outdir, exist_ok=True)
    items = timeline(L)
    work = tempfile.mkdtemp(prefix=f"lec{n}_")
    wav_path = os.path.join(work, "a.wav")
    audio_f = sf.SoundFile(wav_path, "w", SR, 1, "PCM_16")
    t = 0.0; segs = []; chapters = []
    def silence(sec):
        nonlocal t
        audio_f.write(np.zeros(int(SR * sec), np.float32)); t += sec
    for idx, (ch, head, sc, parts) in enumerate(items):
        if ch: chapters.append((t, ch))
        start = t; nrev = n_reveal(sc); state = ""
        for kind, txt in parts:
            if kind == "pause":
                for c in range(int(PAUSE), 0, -1):
                    segs.append([t, t + 1.0, idx, "", nrev, f"count{c}"]); silence(1.0)
                state = "reveal"; continue
            if not txt.strip(): continue
            y = tts(say_text(txt)); dur = len(y) / SR
            audio_f.write(y)
            pieces = []
            sents = split_sentences(txt)
            for k, sn in enumerate(sents):
                for c in chunks(sn, 70): pieces.append([c, len(c)])
                if k < len(sents) - 1: pieces[-1][1] += 9
            tot = sum(w for _, w in pieces) or 1; ct = t
            for c, w in pieces:
                cd = dur * w / tot; segs.append([ct, ct + cd, idx, c, None, state]); ct += cd
            t += dur; silence(0.35); segs[-1][1] = t
        silence(0.5); segs[-1][1] = t
        sdur = max(t - start, 0.01)
        for sg in segs:
            if sg[2] == idx and sg[4] is None:
                sg[4] = min(nrev, 1 + int((sg[0] - start) / (sdur * 0.6) * nrev)) if nrev else 0
        print(f"  scene {idx + 1}/{len(items)}  {t / 60:.1f} min", flush=True)
    silence(1.0); segs[-1][1] = t
    audio_f.close(); total = t
    lst = []
    for i, (a, b, si, cap, rev, state) in enumerate(segs):
        ch, head, sc, _ = items[si]
        im, d = base(head, b / total); draw(sc, rev, state, d); caption(d, cap)
        p = os.path.join(work, f"f{i:05d}.png"); im.save(p, compress_level=1); lst.append((p, b - a))
        if i == 0: im.resize((1280, 720), Image.LANCZOS).save(os.path.join(outdir, stem + "-thumbnail.jpg"), quality=88)
    with open(os.path.join(work, "list.txt"), "w") as fh:
        for p, dur in lst: fh.write(f"file '{p}'\nduration {dur:.3f}\n")
        fh.write(f"file '{lst[-1][0]}'\n")
    out = os.path.join(outdir, stem + ".mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(work, "list.txt"), "-i", wav_path,
                    "-vf", "fps=10,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "30", "-tune", "stillimage", "-g", "300",
                    "-c:a", "aac", "-b:a", "80k", "-ar", str(SR), "-ac", "1", "-shortest", "-movflags", "+faststart", out], check=True)
    with open(os.path.join(outdir, stem + ".srt"), "w") as fh:
        k = 0
        for a, b, si, cap, rev, state in segs:
            if not cap: continue
            k += 1; fh.write(f"{k}\n{srt_time(a)} --> {srt_time(b)}\n{cap}\n\n")
    with open(os.path.join(outdir, stem + "-chapters.txt"), "w") as fh:
        for a, ch in chapters:
            mm, ss = divmod(int(a), 60); hh, mm = divmod(mm, 60)
            fh.write((f"{hh}:{mm:02d}:{ss:02d}" if hh else f"{mm}:{ss:02d}") + " " + ch + "\n")
    subprocess.run(["rm", "-rf", work])
    meta_p = os.path.join(outdir, "lecture-durations.json")
    meta = json.load(open(meta_p)) if os.path.exists(meta_p) else {}
    meta[str(n)] = round(total, 1); json.dump(meta, open(meta_p, "w"), indent=1)
    print(stem, f"{total / 60:.1f} min", flush=True)

if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
