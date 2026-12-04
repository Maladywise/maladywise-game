#!/usr/bin/env python3
"""Build panelysis/puzzles/2027-01.json from pan_jan27_a/b.py."""
import json, os, sys, glob, datetime
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0,HERE)
import pan_jan27_a as A, pan_jan27_b as B
CASES={**A.CASES, **B.CASES}
DIFF={0:"Easy",1:"Easy",2:"Medium",3:"Medium",4:"Hard",5:"Hard",6:"Genius"}
old=set()
for f in glob.glob(os.path.join(ROOT,"panelysis/puzzles/2*.json")):
    if f.endswith("2027-01.json"): continue
    for r in json.load(open(f,encoding="utf-8")): old.add(r["answer"])
errs=[]; out=[]
prev=json.load(open(os.path.join(ROOT,"panelysis/puzzles/2026-12.json"),encoding="utf-8"))
n=max(r["number"] for r in prev)
d=datetime.date(2027,1,1)
while d.month==1:
    k=d.isoformat()
    if k not in CASES: errs.append("missing "+k); d+=datetime.timedelta(1); continue
    c=dict(CASES[k])
    if c["answer"] in old: errs.append(k+": answer reused: "+c["answer"])
    if len(c["wrong"])!=5: errs.append(k+": %d wrong options"%len(c["wrong"]))
    if c["answer"] in c["wrong"]: errs.append(k+": answer also in wrong list")
    names=[r[0] for p in c["panels"] for r in p["rows"]]
    if len(names)!=len(set(names)): errs.append(k+": duplicate test name")
    for h in c["hints"]:
        for t in h[1]:
            if t not in names: errs.append("%s: hint points at missing test %r"%(k,t))
    for t in c["key"]:
        if t not in names: errs.append("%s: key test missing: %r"%(k,t))
    for p in c["panels"]:
        for r in p["rows"]:
            if len(r)!=5: errs.append("%s: row not 5 fields: %r"%(k,r))
    n+=1
    out.append({"date":k,"number":n,"difficulty":DIFF[d.weekday()],"patient":c["patient"],"story":c["story"],
                "panels":c["panels"],"answer":c["answer"],"wrong":c["wrong"],"hints":c["hints"],
                "key":c["key"],"why":c["why"],"pearl":c["pearl"]})
    d+=datetime.timedelta(1)
if errs: print("\n".join(errs)); sys.exit(1)
json.dump(out, open(os.path.join(ROOT,"panelysis/puzzles/2027-01.json"),"w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("panelysis January: %d days, #%d to #%d"%(len(out),out[0]["number"],out[-1]["number"]))
