# structural checks for TX lecture + narration JSON (no fonts needed)
import json, glob, sys
REQ={"list":["heading","items"],"flow":["heading","items"],"bullets":["heading","items"],"table":["heading","rows"],"compare":["heading","cols","rows"],
"text":["heading","paras"],"formula":["heading","big"],"key":["big"],"define":["big"],"recap":["big"],"ask":["q","a","reveal"],"quiz":["q","opts","answer","reveal"],"title":[]}
R="/home/claude/tx"; bad=0
def chk_scene(tag, s, micro):
    global bad
    t=s["type"]
    if t not in REQ: print(tag,"type",t); bad+=1; return
    for r in REQ[t]+["say"]:
        if r not in s: print(tag,t,"missing",r); bad+=1
    if t=="table":
        if len(s["rows"])>7: print(tag,"table rows",len(s["rows"])); bad+=1
        for r in s["rows"]:
            nv=len(r)-1-(1 if isinstance(r[-1],str) and r[-1] in("total","head","indent") else 0)
            if "cols" in s and nv!=len(s["cols"]): print(tag,"table row",r); bad+=1
            if "cols" not in s and nv>1: print(tag,"table row no cols",r); bad+=1
            if micro and "cols" not in s and len(str(r[0]))>30: print(tag,"long label",r[0]); bad+=1
    if t=="compare":
        if len(s["rows"])>5: print(tag,"compare rows"); bad+=1
        for r in s["rows"]:
            if len(r) not in (2,3) or (len(r)==3 and len(s["cols"])!=2): print(tag,"compare row",r); bad+=1
            if micro:
                for c in r[1:]:
                    if len(c)>(34 if len(r)==3 else 44): print(tag,"compare long",c); bad+=1
    if t in("list","flow") and len(s["items"])>6: print(tag,"items",len(s["items"])); bad+=1
    if t=="quiz" and not (0<=s["answer"]<len(s["opts"])): print(tag,"quiz answer"); bad+=1
for f in sorted(glob.glob(f"{R}/lectures/L*.json")):
    d=json.load(open(f)); n=d["meta"]["n"]; tag=f"L{n}"
    assert len(d["videos"])==6, tag
    for v in d["videos"]:
        if v["scenes"][0]["type"]!="title" or v["scenes"][-1]["type"]!="quiz": print(v["id"],"title/quiz"); bad+=1
        for s in v["scenes"]: chk_scene(v["id"], s, True)
    c=d["content"]
    for k in ["warmup","acts","case","exam","outcomes","take"]:
        if k not in c: print(tag,"content missing",k); bad+=1
    if len(c["acts"])!=6 or len(c["outcomes"])!=6 or len(c["take"])!=6: print(tag,"content counts"); bad+=1
    if len(d["ex"])!=8: print(tag,"ex count",len(d["ex"])); bad+=1
    for x in d["ex"]:
        if x["type"]=="mcq" and not 0<=x["a"]<len(x["opts"]): print(tag,"mcq a"); bad+=1
        if x["type"]=="sort" and any(i[1]>=len(x["cats"]) for i in x["items"]): print(tag,"sort cat"); bad+=1
        if not x.get("video","").startswith(f"{n}."): print(tag,"ex video",x.get("video")); bad+=1
    nf=f.replace("lectures","narration")
    try: N=json.load(open(nf))
    except FileNotFoundError: print(tag,"no narration"); bad+=1; continue
    for k in ["intro","outcomes","warmup","topics","case","case_a","exam","close"]:
        if k not in N: print(tag,"narr missing",k); bad+=1
    if len(N["topics"])!=6: print(tag,"topics",len(N["topics"])); bad+=1
    nq=len(c["case"][2])
    if len(N["case"])!=nq+1 or len(N["case_a"])!=nq: print(tag,"case count"); bad+=1
    for i,tp in enumerate(N["topics"]):
        for s in tp["deep"]: chk_scene(f"{tag} topic {i+1}", s, False)
        if len(tp["act"])!=2: print(tag,"act"); bad+=1
    mw=sum(len((s["say"]+" "+s.get("reveal","")).split()) for v in d["videos"] for s in v["scenes"])
    nw=len(" ".join(json.dumps(N).split()).split())
    print(tag,"micro words",mw,"narration words",nw)
print("bad",bad)
