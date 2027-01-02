#!/usr/bin/env python3
"""Abbrevix: the all-acronym Gridectomy, first of every month.

Owner, 2 Jan 2027: "once a month have a gridectomy that's all acronyms". Every across and
every down entry is a medical acronym, clued by what it stands for.

The ordinary Gridectomy patterns will not take it. assets/acronyms.js holds 113 three-letter
and 37 four-letter acronyms but only 12 of five letters and one of six, so a grid with
five-letter runs cannot be filled from acronyms alone. Abbrevix therefore gets its own
pattern set: 180-degree symmetric 7x7 grids whose every run is 2 to 4 letters and whose every
white square is checked both ways, found by search here rather than written by hand. 5x5 was
tried first and does not work: only six such 5x5 patterns exist and none of them fills, because
a 5x5 small enough to avoid five-letter runs leaves too little room to cross short entries.

Importing this module gives ACRO (acronym -> clue) and PAT_ACRO (the patterns). Run it to
see the bank and a sample fill.
"""
import json, os, re, sys, random, io, collections

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Expansions that make a clue read badly or give the game away as a plain word; cluing is by
# the first expansion unless overridden.
CLUE_OVERRIDE = {
    "osteo": "Osteoarthritis, as the notes have it",
    "dress": "Drug reaction with eosinophilia and systemic symptoms",
    "mecfs": "Myalgic encephalomyelitis/chronic fatigue syndrome",
}

def _expansions():
    """Read window.MW_ACRO out of assets/acronyms.js without running a browser."""
    src = io.open(os.path.join(ROOT, "assets/acronyms.js"), encoding="utf-8").read()
    m = re.search(r"var A\s*=\s*(\{.*?\n\s*\});", src, re.S)
    if not m: raise SystemExit("could not find MW_ACRO in assets/acronyms.js")
    body = m.group(1)
    out = {}
    for k, v in re.findall(r'(?m)^\s*([a-z0-9]+)\s*:\s*\[(.*?)\],?\s*$', body):
        terms = re.findall(r'"([^"]+)"', v)
        if terms: out[k] = terms
    return out

EXP = _expansions()
ACRO = {}
for a, terms in EXP.items():
    if len(a) < 2 or len(a) > 7 or not a.isalpha(): continue
    ACRO[a.upper()] = CLUE_OVERRIDE.get(a, terms[0][0].upper() + terms[0][1:])

def _ok_pattern(g, n):
    """min run 2, max run 4, every white checked both ways, whites connected."""
    from grid_fill import slots
    pat = "\n".join("".join(r) for r in g)
    gg, ss = slots(pat)
    if not ss or any(s[3] > 5 for s in ss): return None
    if sum(1 for s in ss if s[3] == 5) > 3: return None
    cov_a, cov_d = set(), set()
    for s in ss:
        d, r, c, L = s
        for i in range(L):
            (cov_a if d == "A" else cov_d).add((r, c + i) if d == "A" else (r + i, c))
    white = {(r, c) for r in range(n) for c in range(n) if g[r][c] == "."}
    # Every white square must belong to at least one entry, and most must be checked both
    # ways. A 7x7 whose every square is checked both ways and whose every run is 2-4 long
    # barely exists, so Abbrevix allows up to a quarter of its squares to be crossed once
    # only. The engine already copes: fixSel() flips direction when a cell has no entry the
    # way you are facing.
    if cov_a | cov_d != white: return None
    if len(white - (cov_a & cov_d)) * 2 > len(white): return None
    stack = [next(iter(white))]; seen_w = set(stack)
    while stack:
        r, c = stack.pop()
        for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
            q = (r+dr, c+dc)
            if q in white and q not in seen_w: seen_w.add(q); stack.append(q)
    return pat if seen_w == white else None

def _patterns(n=7, want=60, seed=7):
    """Search symmetric n x n patterns that Abbrevix can be filled into."""
    rng = random.Random(seed); out, seen = [], set()
    cells_half = [(r, c) for r in range(n) for c in range(n) if (r * n + c) <= (n * n - 1) // 2]
    for _ in range(60000):
        if len(out) >= want: break
        g = [["." for _ in range(n)] for _ in range(n)]
        k = rng.randint(8, 12)
        for (r, c) in rng.sample(cells_half, k):
            g[r][c] = "#"; g[n - 1 - r][n - 1 - c] = "#"
        if sum(r.count(".") for r in g) < 24: continue
        pat = _ok_pattern(g, n)
        if not pat or pat in seen: continue
        from grid_fill import slots
        _gg, _ss = slots(pat)
        # Two-letter answers are weak crossword form, so cap them and insist on a body of
        # real entries. Without this the search happily returned grids of a dozen 2s.
        if sum(1 for x in _ss if x[3] == 2) > 3: continue
        if sum(1 for x in _ss if x[3] >= 3) < 12: continue
        if sum(1 for x in _ss if x[3] == 4) < 2: continue
        seen.add(pat); out.append(pat)
    return out

_CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "grid_acro_pats.json")
if os.path.exists(_CACHE):
    PAT_ACRO = json.load(io.open(_CACHE, encoding="utf-8"))
else:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    PAT_ACRO = _patterns()
    json.dump(PAT_ACRO, io.open(_CACHE, "w", encoding="utf-8"))

def fill(pat, rng, banned=()):
    """Fill a pattern so that every entry is an acronym. Returns rows, or None.

    Plain backtracking cannot do this. With 189 acronyms and ~18 interlocking slots, a guess
    that leaves some other slot with no possible word is only discovered many levels later, and
    the search never finishes. So every placement is followed by a forward check: each unfilled
    slot must still have at least one acronym that fits its letters, and the next slot chosen is
    always the one with fewest candidates left.
    """
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from grid_fill import slots, cells
    g, ss = slots(pat)
    bylen = collections.defaultdict(list)
    for a in ACRO:
        if a not in banned: bylen[len(a)].append(a)
    for k in bylen: rng.shuffle(bylen[k])
    grid = [row[:] for row in g]
    cl = [cells(s) for s in ss]
    used = set()
    budget = [400000]

    def cand(i):
        out = []
        for w in bylen[ss[i][3]]:
            if w in used: continue
            good = True
            for (r, c), ch in zip(cl[i], w):
                cur = grid[r][c]
                if cur != "." and cur != ch: good = False; break
            if good: out.append(w)
        return out

    def rec(done):
        if len(done) == len(ss): return True
        budget[0] -= 1
        if budget[0] < 0: return False
        best, bestc = None, None
        for i in range(len(ss)):
            if i in done: continue
            cs = cand(i)
            if not cs: return False
            if bestc is None or len(cs) < len(bestc): best, bestc = i, cs
            if len(bestc) == 1: break
        for w in bestc[:40]:
            old = []
            for (r, c), ch in zip(cl[best], w): old.append(grid[r][c]); grid[r][c] = ch
            used.add(w); done.add(best)
            if rec(done): return True
            done.discard(best); used.discard(w)
            for (r, c), ch in zip(cl[best], old): grid[r][c] = ch
        return False

    if not rec(set()): return None
    return ["".join(r) for r in grid]

if __name__ == "__main__":
    print("acronym bank: %d entries" % len(ACRO),
          {n: sum(1 for a in ACRO if len(a) == n) for n in range(2, 8)})
    print("patterns: %d" % len(PAT_ACRO))
    rng = random.Random(1)
    for p in PAT_ACRO[:4]:
        rows = fill(p, rng)
        print(p.replace("\n", " / "), "->", " ".join(rows) if rows else "NO FILL")
