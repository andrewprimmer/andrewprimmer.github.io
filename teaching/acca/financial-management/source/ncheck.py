import json,sys,glob,os
ROOT=os.environ.get('FM_ROOT',os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
REQ={"list":["heading","items"],"flow":["heading","items"],"bullets":["heading","items"],"table":["heading","rows"],"compare":["heading","cols","rows"],
"text":["heading","paras"],"formula":["heading","big"],"key":["big"],"define":["big"],"recap":["big"],"ask":["q","a","reveal"],"quiz":["q","opts","answer","reveal"]}
bad=0
for f in sorted(glob.glob(ROOT+'/narration/L*.json')):
  d=json.load(open(f))
  for k in ["intro","outcomes","warmup","topics","case","case_a","exam","close"]:
    if k not in d: print(f,"missing",k);bad+=1
  if len(d["topics"])!=6: print(f,"topics",len(d["topics"]))
  L=json.load(open(f.replace('narration','lectures')))
  nq=len(L["content"]["case"][2])
  if len(d["case"])!=nq+1 or len(d["case_a"])!=nq: print(f,"case count",len(d["case"]),len(d["case_a"]),nq);bad+=1
  for i,t in enumerate(d["topics"]):
    for s in t["deep"]:
      ty=s["type"]
      if ty not in REQ: print(f,i,"type",ty);bad+=1;continue
      for r in REQ[ty]+["say"]:
        if r not in s: print(f,i,ty,"missing",r);bad+=1
      if ty=="table" and "cols" in s:
        for r in s["rows"]:
          n=len(r)-1-(1 if isinstance(r[-1],str) and r[-1] in("total","head","indent") else 0)
          if n!=len(s["cols"]): print(f,i,"table row",r);bad+=1
      if ty=="compare" and len(s["cols"])==2:
        for r in s["rows"]:
          if len(r)!=3: print(f,i,"compare row",r);bad+=1
  w=len(json.dumps(d).split())
  print(f,"words",w)
print("bad",bad)
