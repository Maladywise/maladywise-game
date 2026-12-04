#!/usr/bin/env python3
"""Build gridectomy/puzzles/2027-01.json. Every entry is a word that has already been clued in an
earlier month, so each one gets a real clue; grids themselves are new. Run: python3 _scripts/gen/grid_jan27.py"""
import json, os, sys, random, collections, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from grid_fill import bank, slots, cells, PAT5, PAT7, ROOT

B, USED = bank()
bylen = collections.defaultdict(list)
for w in B: bylen[len(w)].append(w)
MED = ("vein","bone","blood","heart","lung","nerve","drug","medic","patient","artery","muscle","skin",
       "infect","virus","cell","doctor","nurse","surgeon","gland","joint","brain","kidney","liver",
       "clinic","vaccin","disease","wound","dose","tumour","organ","symptom","hospital","pulse","rash")

def medscore(ws):
    n = 0
    for w in ws:
        t = " ".join(B[w]).lower()
        if any(k in t for k in MED): n += 1
    return n

def solve(pat, rng, limit=40000):
    g, sl = slots(pat)
    grid = [[None if ch != "#" else "#" for ch in row] for row in g]
    cnt = [0]
    def pat_of(s): return "".join(grid[r][c] or "." for r, c in cells(s))
    def cands(s, used):
        p = pat_of(s)
        return [w for w in bylen[s[3]] if w not in used and all(p[i] == "." or p[i] == w[i] for i in range(len(w)))]
    def rec(done, used):
        cnt[0] += 1
        if cnt[0] > limit: return None
        rem = [s for s in sl if s not in done]
        if not rem: return [r[:] for r in grid]
        scored = sorted(((len(cands(s, used)), i) for i, s in enumerate(rem)), key=lambda x: x[0])
        if scored[0][0] == 0: return None
        s = rem[scored[0][1]]; cs = cells(s); cl = cands(s, used); rng.shuffle(cl)
        for w in cl:
            old = [grid[r][c] for r, c in cs]
            for i, (r, c) in enumerate(cs): grid[r][c] = w[i]
            got = rec(done | {s}, used | {w})
            if got: return got
            for i, (r, c) in enumerate(cs): grid[r][c] = old[i]
        return None
    return rec(frozenset(), frozenset()), sl

def entries(rows, sl):
    starts = sorted({(s[1], s[2]) for s in sl})
    num = {rc: i + 1 for i, rc in enumerate(starts)}
    acr, dwn = [], []
    for s in sl:
        d, r, c, L = s
        w = "".join(rows[rr][cc] for rr, cc in cells(s))
        (acr if d == "A" else dwn).append({"n": num[(r, c)], "r": r, "c": c, "len": L, "w": w})
    acr.sort(key=lambda e: e["n"]); dwn.sort(key=lambda e: e["n"])
    return acr, dwn

DIFF = {0: "Easy", 1: "Easy", 2: "Medium", 3: "Medium", 4: "Hard", 5: "Hard", 6: "Genius"}
rng = random.Random(20270101)
seen = set(USED)
wordcount = collections.Counter()
clueuse = collections.Counter()
out = []; n = 76
d = datetime.date(2027, 1, 1)
while d.month == 1:
    sunday = d.weekday() == 6
    best = None
    for attempt in range(24):
        pat = PAT7 if sunday else PAT5[(len(out) + attempt) % 4]
        grid, sl = solve(pat, rng)
        if not grid: continue
        rows = ["".join(r) for r in grid]
        if tuple(rows) in seen: continue
        acr, dwn = entries(rows, sl)
        ws = [e["w"] for e in acr + dwn]
        cap = 2 if attempt < 12 else (3 if attempt < 18 else 4)
        if any(wordcount[w] >= cap for w in ws): continue
        sc = medscore(ws)
        if best is None or sc > best[0]: best = (sc, rows, acr, dwn, ws)
        if sc >= (5 if sunday else 4): break
    if best is None:
        print("could not build", d); sys.exit(1)
    sc, rows, acr, dwn, ws = best
    seen.add(tuple(rows))
    for w in ws: wordcount[w] += 1
    for e in acr + dwn:
        cl = B[e["w"]]
        e["clue"] = min(cl, key=lambda c: clueuse[c]) if len(cl) > 1 else cl[0]
        clueuse[e["clue"]] += 1
        del e["w"]
    n += 1
    out.append({"date": d.isoformat(), "number": n, "difficulty": DIFF[d.weekday()],
                "rows": rows, "across": acr, "down": dwn})
    d += datetime.timedelta(days=1)

# checks
for r in out:
    rows = r["rows"]
    for e in r["across"]:
        assert len(rows[e["r"]][e["c"]:e["c"] + e["len"]]) == e["len"] and "#" not in rows[e["r"]][e["c"]:e["c"] + e["len"]], r["date"]
    for e in r["down"]:
        w = "".join(rows[e["r"] + i][e["c"]] for i in range(e["len"]))
        assert "#" not in w, r["date"]
    assert all(e["clue"] for e in r["across"] + r["down"]), r["date"]
json.dump(out, open(os.path.join(ROOT, "gridectomy/puzzles/2027-01.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("gridectomy January: %d days, #%d to #%d, %d 7x7 Sundays" % (len(out), out[0]["number"], out[-1]["number"], sum(1 for r in out if len(r["rows"]) == 7)))
