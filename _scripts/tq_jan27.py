#!/usr/bin/env python3
"""Add the January 2027 Toxiquest cases to bank.json and write puzzles/2027-01.json.
Cases live in tq_jan27_a/b/c/d.py. Idempotent: re-running replaces the same case ids and month file.
Run: python3 _scripts/tq_jan27.py"""
import json, os, sys, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TQ = os.path.join(ROOT, "toxiquest")
sys.path.insert(0, HERE)

import tq_jan27_a, tq_jan27_b, tq_jan27_c, tq_jan27_d
NEW = tq_jan27_a.CASES + tq_jan27_b.CASES + tq_jan27_c.CASES + tq_jan27_d.CASES

bank = json.load(open(os.path.join(TQ, "bank.json"), encoding="utf-8"))
cases = bank["cases"]

# Difficulty by weekday, read off the December month file (Mon easiest, Sun hardest).
dec = json.load(open(os.path.join(TQ, "puzzles", "2026-12.json"), encoding="utf-8"))
bywd = {}
for d in dec:
    wd = datetime.date.fromisoformat(d["date"]).weekday()
    bywd.setdefault(wd, d["difficulty"])

errs = []
for c in NEW:
    ns = sorted(s["n"] for s in c["suspects"])
    if ns != list(range(1, 9)):
        errs.append("%s: suspects numbered %s" % (c["id"], ns))
    if c["ans"] not in ns:
        errs.append("%s: ans %s not a suspect" % (c["id"], c["ans"]))
    want = {str(n) for n in ns if n != c["ans"]}
    got = set(c.get("why", {}))
    if want - got:
        errs.append("%s: no 'why' for suspect(s) %s" % (c["id"], sorted(want - got)))
    if got - want:
        errs.append("%s: stray 'why' for %s" % (c["id"], sorted(got - want)))
    src = c.get("art_from")
    if not src or src not in cases or not cases[src].get("art"):
        errs.append("%s: art_from '%s' has no art" % (c["id"], src))
    for k in ("who", "scene", "file", "note", "clues", "solver", "team", "answer", "toxin", "win", "plan", "recov", "tip"):
        if k == "answer" or k == "toxin":
            continue
        if not c.get(k):
            errs.append("%s: missing %s" % (c["id"], k))
    if len(c["clues"]) != 6:
        errs.append("%s: %d clues (need 6)" % (c["id"], len(c["clues"])))
if errs:
    print("\n".join(errs)); sys.exit(1)

for c in NEW:
    a = [s for s in c["suspects"] if s["n"] == c["ans"]][0]
    c.setdefault("answer", a["name"])
    c.setdefault("toxin", a["toxin"])
    cases[c["id"]] = c

days = []
d = datetime.date(2027, 1, 1)
n = max(x["number"] for x in dec)
i = 0
while d.month == 1:
    n += 1
    days.append({"date": d.isoformat(), "number": n, "difficulty": bywd[d.weekday()], "case": NEW[i % len(NEW)]["id"]})
    d += datetime.timedelta(days=1); i += 1

json.dump(bank, open(os.path.join(TQ, "bank.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
json.dump(days, open(os.path.join(TQ, "puzzles", "2027-01.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("bank: %d cases. January: %d days, #%d to #%d. Unused spare case: %s"
      % (len(cases), len(days), days[0]["number"], days[-1]["number"], ", ".join(c["id"] for c in NEW[len(days):]) or "none"))
