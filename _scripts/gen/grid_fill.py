#!/usr/bin/env python3
"""Fill Gridectomy grids from the clue bank built out of past months, so every entry already has a clue."""
import json, glob, os, random, collections

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def bank():
    b = collections.defaultdict(set); used_grids = set()
    for f in glob.glob(os.path.join(ROOT, "gridectomy/puzzles/2*.json")):
        for r in json.load(open(f, encoding="utf-8")):
            rows = r["rows"]; used_grids.add(tuple(rows))
            for e in r["across"]:
                b[rows[e["r"]][e["c"]:e["c"] + e["len"]]].add(e["clue"])
            for e in r["down"]:
                b["".join(rows[e["r"] + i][e["c"]] for i in range(e["len"]))].add(e["clue"])
    return {w: sorted(c) for w, c in b.items()}, used_grids

PAT5 = ["##...\n.....\n.....\n.....\n...##", "#....\n.....\n.....\n.....\n....#",
        "...##\n.....\n.....\n.....\n##...", "....#\n.....\n.....\n.....\n#...."]
# 29 Dec 2026: four patterns and 135 grids already used meant roughly thirty distinct grids per
# pattern, and March 2027 could not be built at all: every candidate was either a grid already used
# or breached the cap on repeating a word. These are the rest of the 180-degree symmetric 5x5
# patterns whose every across and down run is at least two letters and whose white squares are all
# connected, which widens the space about sevenfold. Generated and checked, not written by hand.
PAT5_EXTRA = [
    "..#..\n.....\n.....\n.....\n..#..",
    ".....\n.....\n#...#\n.....\n.....",
    ".....\n.....\n..#..\n.....\n.....",
    "#...#\n.....\n.....\n.....\n#...#",
    "#....\n#....\n.....\n....#\n....#",
    "#....\n.....\n..#..\n.....\n....#",
    "..#..\n.....\n#...#\n.....\n..#..",
    "....#\n....#\n.....\n#....\n#....",
    "....#\n.....\n..#..\n.....\n#....",
    "###..\n.....\n.....\n.....\n..###",
]
PAT5_ALL = PAT5 + PAT5_EXTRA
PAT7 = "...#...\n...#...\n.......\n##...##\n.......\n...#...\n...#..."

def slots(pat):
    g = [list(r) for r in pat.split("\n")]; n = len(g); out = []
    for r in range(n):
        c = 0
        while c < n:
            if g[r][c] == "#": c += 1; continue
            s = c
            while c < n and g[r][c] != "#": c += 1
            if c - s > 1: out.append(("A", r, s, c - s))
    for c in range(n):
        r = 0
        while r < n:
            if g[r][c] == "#": r += 1; continue
            s = r
            while r < n and g[r][c] != "#": r += 1
            if r - s > 1: out.append(("D", s, c, r - s))
    return g, out

def cells(s):
    d, r, c, L = s
    return [(r, c + i) if d == "A" else (r + i, c) for i in range(L)]

def fill(pat, words, rng, tries=4000):
    g, sl = slots(pat)
    bylen = collections.defaultdict(list)
    for w in words: bylen[len(w)].append(w)
    n = len(g)
    grid = [[None] * n for _ in range(n)]
    for r, row in enumerate(g):
        for c, ch in enumerate(row):
            if ch == "#": grid[r][c] = "#"
    order = sorted(range(len(sl)), key=lambda i: -sl[i][3])
    cnt = [0]
    def pat_of(s):
        return "".join(grid[r][c] or "." for r, c in cells(s))
    def ok(w, p):
        return all(p[i] == "." or p[i] == w[i] for i in range(len(w)))
    def rec(k, used):
        cnt[0] += 1
        if cnt[0] > tries: return None
        if k == len(order): return [row[:] for row in grid]
        s = sl[order[k]]; p = pat_of(s)
        cands = [w for w in bylen[s[3]] if w not in used and ok(w, p)]
        rng.shuffle(cands)
        for w in cands[:40]:
            cs = cells(s); old = [grid[r][c] for r, c in cs]
            for i, (r, c) in enumerate(cs): grid[r][c] = w[i]
            res = rec(k + 1, used | {w})
            if res: return res
            for i, (r, c) in enumerate(cs): grid[r][c] = old[i]
        return None
    return rec(0, frozenset()), sl

def build(pat, words, rng, tries=4000):
    grid, sl = fill(pat, words, rng, tries)
    if not grid: return None
    rows = ["".join(x for x in row) for row in grid]
    starts = sorted({(s[1], s[2]) for s in sl})
    num = {rc: i + 1 for i, rc in enumerate(starts)}
    acr, dwn = [], []
    for s in sl:
        d, r, c, L = s
        w = "".join(rows[rr][cc] for rr, cc in cells(s))
        (acr if d == "A" else dwn).append({"n": num[(r, c)], "r": r, "c": c, "len": L, "_w": w})
    acr.sort(key=lambda e: e["n"]); dwn.sort(key=lambda e: e["n"])
    return rows, acr, dwn
