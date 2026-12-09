import json, os
R = "/home/claude/lw"
def title(say): return dict(type="title", say=say)
def lst(h, items, say, **k): return dict(type="list", heading=h, items=items, say=say, **k)
def flow(h, items, say): return dict(type="flow", heading=h, items=items, say=say)
def key(big, sub, say, tag=None):
    d = dict(type="key", big=big, sub=sub, say=say)
    if tag: d["tag"] = tag
    return d
def case(name, sub, say): return key(name, sub, say, "CASE")
def define(big, sub, say): return dict(type="define", big=big, sub=sub, say=say)
def cmp(h, cols, rows, say): return dict(type="compare", heading=h, cols=cols, rows=rows, say=say)
def table(h, rows, say, cols=None, note=None):
    d = dict(type="table", heading=h, rows=rows, say=say)
    if cols: d["cols"] = cols
    if note: d["note"] = note
    return d
def quiz(q, opts, a, say, rev): return dict(type="quiz", q=q, opts=opts, answer=a, say=say, reveal=rev)
def text(h, paras, say): return dict(type="text", heading=h, paras=paras, say=say)
def formula(h, big, sub, say): return dict(type="formula", heading=h, big=big, sub=sub, say=say)
def ask(q, a, say, rev): return dict(type="ask", q=q, a=a, say=say, reveal=rev)
# exercises
def mcq(q, opts, a, why, v): return dict(type="mcq", q=q, opts=opts, a=a, why=why, video=v)
def num(q, a, unit, why, v, tol=None):
    d = dict(type="num", q=q, a=a, unit=unit, why=why, video=v)
    if tol is not None: d["tol"] = tol
    return d
def match(q, pairs, why, v): return dict(type="match", q=q, pairs=pairs, why=why, video=v)
def sort(q, cats, items, why, v): return dict(type="sort", q=q, cats=cats, items=items, why=why, video=v)
def order(q, items, why, v): return dict(type="order", q=q, items=items, why=why, video=v)
def save(meta, vids, content, ex, narr):
    n = meta["n"]
    lec = f"Lecture {n} · {meta['short']}"
    videos = [dict(id=f"{n}.{i+1}", title=t, lecture=lec, take=tk, read=rd, scenes=sc) for i, (t, tk, rd, sc) in enumerate(vids)]
    assert len(videos) == 6 and len(content["acts"]) == 6 and len(ex) == 8 and len(narr["topics"]) == 6
    json.dump(dict(meta=meta, videos=videos, content=content, ex=ex), open(f"{R}/lectures/L{n:02d}.json", "w"), ensure_ascii=False, indent=1)
    json.dump(narr, open(f"{R}/narration/L{n:02d}.json", "w"), ensure_ascii=False, indent=1)
    mw = sum(len((s["say"] + " " + s.get("reveal", "")).split()) for v in videos for s in v["scenes"])
    nw = len(json.dumps(narr).split())
    print(f"L{n:02d} ok micro words {mw}, narration words ~{nw}")
