#!/usr/bin/env python3
"""Build a month of Gridectomy grids: python3 _scripts/gen/grid_build.py 2027-02

Generalised from grid_jan27.py on 29 Dec 2026, which was hardcoded to January. Every entry is a word that
has already been clued in an earlier month, so each one gets a real clue; the grids themselves are new.
Sundays are the 7x7 Big Gridectomy, the rest are 5x5. The starting number continues from the last puzzle
dated before this month, so rebuilding one month does not renumber the ones after it.
"""
import json, os, sys, random, collections, datetime, glob, io as _io
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from grid_fill import bank, slots, cells, PAT5, PAT5_ALL, PAT7, ROOT
from grid_acro import ACRO, PAT_ACRO, fill as acro_fill

B, USED = bank()
# 29 Dec 2026: the bank only grows as fast as the months do, and it held just 22 seven-letter
# words, which is what the Sunday 7x7 grids need. grid_extra.py widens it permanently.
try:
    from grid_extra import EXTRA
    for _w, _c in EXTRA.items():
        B.setdefault(_w, []).append(_c)
except ImportError:
    pass
# 2 Jan 2027 (owner): "allow these as crossword answers in gridectomy". Acronyms now sit in the
# ordinary bank too, clued by what they stand for, so they turn up in any month's grids and not
# only in the Abbrevix special on the first.
for _a, _c in ACRO.items():
    if len(_a) >= 3: B.setdefault(_a, []).append(_c + ", in short")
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
if len(sys.argv) < 2:
    print(__doc__); sys.exit(2)
YM = sys.argv[1]
YEAR, MONTH = int(YM[:4]), int(YM[5:7])

def start_number():
    """Continue from the last puzzle dated before this month."""
    n = 0
    for p in sorted(glob.glob(os.path.join(ROOT, "gridectomy/puzzles/2*.json"))):
        if os.path.basename(p) == YM + ".json":
            continue
        for x in json.load(_io.open(p, encoding="utf-8")):
            if x["date"] < YM + "-01":
                n = max(n, x["number"])
    return n

rng = random.Random(int(YM.replace("-", "")))
seen = set(USED)
wordcount = collections.Counter()
clueuse = collections.Counter()
out = []; n = start_number()
d = datetime.date(YEAR, MONTH, 1)
while d.month == MONTH:
    # 2 Jan 2027 (owner): the first of every month is Abbrevix, where every entry is a medical
    # acronym clued by what it stands for. Its grids come from grid_acro.py, which has its own
    # 7x7 patterns because the ordinary ones need five-letter entries and there are only twelve
    # five-letter acronyms.
    if d.day == 1:
        made = None
        for attempt in range(60):
            pat = PAT_ACRO[(int(YM.replace("-", "")) + attempt) % len(PAT_ACRO)]
            rows = acro_fill(pat, rng)
            if not rows or tuple(rows) in seen: continue
            _g, sl = slots(pat)
            acr, dwn = entries(rows, sl)
            for e in acr + dwn:
                e["clue"] = ACRO[e["w"]]; del e["w"]
            made = (rows, acr, dwn); break
        if made is None:
            print("could not build Abbrevix for", d); sys.exit(1)
        rows, acr, dwn = made
        seen.add(tuple(rows))
        n += 1
        out.append({"date": d.isoformat(), "number": n, "difficulty": DIFF[d.weekday()],
                    "special": "abbrevix", "rows": rows, "across": acr, "down": dwn})
        d += datetime.timedelta(days=1)
        continue
    sunday = d.weekday() == 6
    best = None
    # 29 Dec 2026: the clue bank only holds words already clued in an earlier month, so three new
    # months in a row exhaust it. The cap on how often a word may repeat within the month now
    # relaxes all the way rather than failing the build: a word appearing six or seven times across
    # roughly 250 entries is a far smaller problem than a month with no puzzles in it.
    for attempt in range(90):
        pat = PAT7 if sunday else PAT5_ALL[(len(out) + attempt) % len(PAT5_ALL)]
        grid, sl = solve(pat, rng)
        if not grid: continue
        rows = ["".join(r) for r in grid]
        if tuple(rows) in seen: continue
        acr, dwn = entries(rows, sl)
        ws = [e["w"] for e in acr + dwn]
        cap = 2 if attempt < 20 else (3 if attempt < 34 else (4 if attempt < 48 else (5 if attempt < 62 else (6 if attempt < 76 else 8))))
        if any(wordcount[w] >= cap for w in ws): continue
        sc = medscore(ws)
        if best is None or sc > best[0]: best = (sc, rows, acr, dwn, ws)
        if sc >= (5 if sunday else 4): break
    if best is None:
        # 29 Dec 2026: this used to exit and write nothing, so a failure on day 24 threw away the
        # twenty-three grids already built. Write what there is, report the gap, and leave a
        # non-zero exit so a script calling this still knows the month is short.
        print("could not build", d, "- writing the %d day(s) already built" % len(out))
        if out:
            json.dump(out, open(os.path.join(ROOT, "gridectomy/puzzles/%s.json" % YM), "w", encoding="utf-8"),
                      ensure_ascii=False, indent=1)
            print("gridectomy %s: PARTIAL, %d days, #%d to #%d, last %s"
                  % (YM, len(out), out[0]["number"], out[-1]["number"], out[-1]["date"]))
        sys.exit(1)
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
json.dump(out, open(os.path.join(ROOT, "gridectomy/puzzles/%s.json" % YM), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("gridectomy %s: %d days, #%d to #%d, %d 7x7 grids, %d Abbrevix"
      % (YM, len(out), out[0]["number"], out[-1]["number"], sum(1 for r in out if len(r["rows"]) == 7),
         sum(1 for r in out if r.get("special") == "abbrevix")))
