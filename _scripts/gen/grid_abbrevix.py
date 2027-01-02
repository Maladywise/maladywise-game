#!/usr/bin/env python3
"""Put Abbrevix on the first of a month: python3 _scripts/gen/grid_abbrevix.py 2027-02

grid_build.py builds Abbrevix itself for any month it generates from scratch. This patches a
month that already exists, so the other thirty grids are left exactly as they are rather than
rebuilt. It refuses a date that has already been played.
"""
import json, os, sys, random, io, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from grid_fill import slots, cells, ROOT
from grid_acro import ACRO, PAT_ACRO, fill as acro_fill

if len(sys.argv) < 2: print(__doc__); sys.exit(2)
YM = sys.argv[1]
path = os.path.join(ROOT, "gridectomy/puzzles/%s.json" % YM)
days = json.load(io.open(path, encoding="utf-8"))
first = YM + "-01"
today = datetime.date.today().isoformat()
if first <= today:
    print("%s is today or past - not touching a grid people have played" % first); sys.exit(1)
i = next((k for k, x in enumerate(days) if x["date"] == first), None)
if i is None: print("no %s in %s" % (first, path)); sys.exit(1)

seen = {tuple(x["rows"]) for x in days if x["date"] != first}
rng = random.Random(int(YM.replace("-", "")))
for attempt in range(80):
    pat = PAT_ACRO[(int(YM.replace("-", "")) + attempt) % len(PAT_ACRO)]
    rows = acro_fill(pat, rng)
    if not rows or tuple(rows) in seen: continue
    _g, sl = slots(pat)
    starts = sorted({(s[1], s[2]) for s in sl})
    num = {rc: k + 1 for k, rc in enumerate(starts)}
    acr, dwn = [], []
    for s in sl:
        dd, r, c, L = s
        w = "".join(rows[rr][cc] for rr, cc in cells(s))
        (acr if dd == "A" else dwn).append({"n": num[(r, c)], "r": r, "c": c, "len": L, "clue": ACRO[w]})
    acr.sort(key=lambda e: e["n"]); dwn.sort(key=lambda e: e["n"])
    old = days[i]
    days[i] = {"date": first, "number": old["number"], "difficulty": old["difficulty"],
               "special": "abbrevix", "rows": rows, "across": acr, "down": dwn}
    json.dump(days, io.open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("Abbrevix on %s: #%d, %s, %d across, %d down" % (first, old["number"], old["difficulty"], len(acr), len(dwn)))
    for r in rows: print("   " + " ".join(r))
    sys.exit(0)
print("could not fill an Abbrevix grid for", YM); sys.exit(1)
