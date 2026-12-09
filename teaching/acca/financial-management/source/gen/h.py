import json, os
ROOT = os.environ.get("FM_ROOT", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def _fix(x):
    if x["type"] == "compare" and len(x["cols"]) == 1:
        return dict(type="table", heading=x["heading"], rows=[[r[0], r[1]] for r in x["rows"]], say=x["say"])
    return x
def V(n, i, lec, t, take, read, sc):
    sc = [_fix(x) for x in sc]
    return dict(id=f"{n}.{i}", title=t, lecture=f"Lecture {n} · {lec}", take=take, read=read, scenes=sc)
def ti(say): return dict(type="title", say=say)
def T(h, rows, say, cols=None, note=None):
    d = dict(type="table", heading=h, rows=rows, say=say)
    if cols: d["cols"] = cols
    if note: d["note"] = note
    return d
def L(h, items, say): return dict(type="list", heading=h, items=items, say=say)
def FL(h, items, say): return dict(type="flow", heading=h, items=items, say=say)
def F(h, big, sub, say): return dict(type="formula", heading=h, big=big, sub=sub, say=say)
def X(h, paras, say): return dict(type="text", heading=h, paras=paras, say=say)
def C(h, cols, rows, say): return dict(type="compare", heading=h, cols=cols, rows=rows, say=say)
def K(big, sub, say): return dict(type="key", big=big, sub=sub, say=say)
def D(big, sub, say): return dict(type="define", big=big, sub=sub, say=say)
def R(big, sub, say): return dict(type="recap", big=big, sub=sub, say=say)
def Q(q, opts, answer, say, reveal): return dict(type="quiz", q=q, opts=opts, answer=answer, say=say, reveal=reveal)
def A(q, a, say, reveal, tag="WORKED EXAMPLE"): return dict(type="ask", tag=tag, q=q, a=a, say=say, reveal=reveal)
# exercises
def num(q, a, why, video, unit="", tol=None):
    d = dict(type="num", q=q, a=a, unit=unit, why=why, video=video)
    if tol is not None: d["tol"] = tol
    return d
def mcq(q, opts, a, why, video): return dict(type="mcq", q=q, opts=opts, a=a, why=why, video=video)
def match(q, pairs, why, video): return dict(type="match", q=q, pairs=pairs, why=why, video=video)
def sort(q, cats, items, why, video): return dict(type="sort", q=q, cats=cats, items=items, why=why, video=video)
def order(q, items, why, video): return dict(type="order", q=q, items=items, why=why, video=video)
def save(n, lec, nar):
    os.makedirs(f"{ROOT}/lectures", exist_ok=True); os.makedirs(f"{ROOT}/narration", exist_ok=True)
    assert len(lec["videos"]) == 6 and len(lec["ex"]) == 8 and len(lec["content"]["acts"]) == 6
    assert len(nar["topics"]) == 6 and len(nar["case"]) == len(lec["content"]["case"][2]) + 1 == len(nar["case_a"]) + 1
    json.dump(lec, open(f"{ROOT}/lectures/L{n:02d}.json", "w"), ensure_ascii=False, indent=1)
    json.dump(nar, open(f"{ROOT}/narration/L{n:02d}.json", "w"), ensure_ascii=False, indent=1)
    w = lambda o: len(json.dumps(o, ensure_ascii=False).split())
    print(f"L{n:02d} saved; lecture words {w(lec)}, narration words {w(nar)}")
