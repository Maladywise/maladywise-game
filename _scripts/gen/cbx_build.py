#!/usr/bin/env python3
"""Build comorbix/puzzles/2027-01.json from cbx_jan27.py. Run: python3 _scripts/gen/cbx_build.py"""
import json, os, sys, datetime, glob, collections
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0,HERE)
from cbx_jan27 import DAYS
DIFF={0:"Easy",1:"Hard",2:"Medium",3:"Medium",4:"Hard",5:"Hard",6:"Genius"}
old_labels=set(); old_wordsets=set()
for f in glob.glob(os.path.join(ROOT,"comorbix/puzzles/2*.json")):
    if f.endswith("2027-01.json"): continue
    for r in json.load(open(f,encoding="utf-8")):
        for g in r["groups"]:
            old_labels.add(g["label"]); old_wordsets.add(frozenset(g["words"]))
errs=[]; out=[]; n=76
d=datetime.date(2027,1,1)
while d.month==1:
    k=d.isoformat()
    if k not in DAYS: errs.append("missing day "+k); d+=datetime.timedelta(days=1); continue
    gs=DAYS[k]; want=5 if d.weekday()==1 else 4
    if len(gs)!=want: errs.append("%s: %d groups, want %d"%(k,len(gs),want))
    seen=collections.Counter()
    for i,g in enumerate(gs):
        g["level"]=i+1
        if len(g["words"])!=want: errs.append("%s/%s: %d words, want %d"%(k,g["label"],len(g["words"]),want))
        if g["label"] in old_labels: errs.append("%s: label reused: %s"%(k,g["label"]))
        if frozenset(g["words"]) in old_wordsets: errs.append("%s: word set reused: %s"%(k,g["label"]))
        if not g["info"].strip(): errs.append("%s/%s: no info"%(k,g["label"]))
        for w in g["words"]: seen[w]+=1
    dup=[w for w,c in seen.items() if c>1]
    if dup: errs.append("%s: word in two groups: %s"%(k,dup))
    n+=1
    out.append({"date":k,"number":n,"difficulty":DIFF[d.weekday()],"groups":gs})
    d+=datetime.timedelta(days=1)
# labels must be unique within January too
lc=collections.Counter(g["label"] for r in out for g in r["groups"])
errs+=["label used twice in January: "+l for l,c in lc.items() if c>1]
if errs: print("\n".join(errs)); sys.exit(1)
json.dump(out, open(os.path.join(ROOT,"comorbix/puzzles/2027-01.json"),"w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("comorbix January: %d days, #%d to #%d, %d groups"%(len(out),out[0]["number"],out[-1]["number"],sum(len(r["groups"]) for r in out)))
