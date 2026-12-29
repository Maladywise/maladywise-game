#!/usr/bin/env python3
"""Validate Suturix puzzle files: python3 suturix/check.py

There was no checker until 29 Dec 2026, which is part of why the boards were hand-laid and slow to write.
Checks every board the game relies on: full cover, no overlap, 8-way adjacency, the spangram crossing the
board, grid size and the "long" flag on Saturdays, weekday difficulty, contiguous numbering and unique dates.
"""
import json, glob, sys, datetime, os, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIFF = {0: "Easy", 1: "Easy", 2: "Medium", 3: "Medium", 4: "Hard", 5: "Hard", 6: "Genius"}
bad = 0


def err(m):
    global bad; bad += 1; print("ERROR", m)


def sides(path, R, C):
    s = set()
    for r, c in path:
        if r == 0: s.add("T")
        if r == R - 1: s.add("B")
        if c == 0: s.add("L")
        if c == C - 1: s.add("R")
    return s


def check(mode):
    base = "suturix/puzzles/normie/2*.json" if mode == "normie" else "suturix/puzzles/2*.json"
    files = sorted(glob.glob(os.path.join(ROOT, base)))
    days, num = [], None
    for f in files:
        days += json.load(open(f, encoding="utf-8"))
    days.sort(key=lambda x: x["date"])
    seen_date = set()
    for p in days:
        d = p.get("date", "?"); w = ("N " if mode == "normie" else "") + d + ":"
        for k in ("date", "number", "difficulty", "clue", "rows", "spangram", "words"):
            if not p.get(k):
                err("%s missing %s" % (w, k))
        if d in seen_date:
            err("%s duplicate date" % w)
        seen_date.add(d)
        if num is not None and p.get("number") != num + 1:
            err("%s number %s should be %s" % (w, p.get("number"), num + 1))
        num = p.get("number")
        rows = p["rows"]; R, C = len(rows), len(rows[0])
        if any(len(r) != C for r in rows):
            err("%s rows are not all %d wide" % (w, C))
        dd = datetime.date.fromisoformat(d)
        long_day = dd.weekday() == 5
        want = (10, 7) if long_day else (8, 6)
        if (R, C) != want and (R, C) != (8, 6):
            err("%s grid %dx%d, expected %dx%d" % (w, R, C, want[0], want[1]))
        if (R, C) == (10, 7) and not p.get("long"):
            err('%s a 10x7 board needs "long": true' % w)
        if p.get("long") and (R, C) != (10, 7):
            err('%s "long" set on a %dx%d board' % (w, R, C))
        if p.get("difficulty") not in (DIFF[dd.weekday()], "Einstein"):
            err("%s difficulty %s != %s" % (w, p.get("difficulty"), DIFF[dd.weekday()]))
        cells, seen = {}, set()
        for item in p["words"]:
            path = [tuple(x) for x in item["p"]]
            if len(path) != len(item["w"]):
                err("%s %s: path is %d cells for %d letters" % (w, item["w"], len(path), len(item["w"])))
                continue
            if item["w"] in seen:
                err("%s %s appears twice in one board" % (w, item["w"]))
            seen.add(item["w"])
            for i, (r, c) in enumerate(path):
                if not (0 <= r < R and 0 <= c < C):
                    err("%s %s runs off the grid" % (w, item["w"])); break
                if (r, c) in cells:
                    err("%s cell (%d,%d) used by %s and %s" % (w, r, c, cells[(r, c)], item["w"]))
                cells[(r, c)] = item["w"]
                if rows[r][c] != item["w"][i]:
                    err("%s %s: grid has %s at (%d,%d), word wants %s" % (w, item["w"], rows[r][c], r, c, item["w"][i]))
                if i and max(abs(r - path[i - 1][0]), abs(c - path[i - 1][1])) != 1:
                    err("%s %s: cells %d and %d are not adjacent" % (w, item["w"], i - 1, i))
        if len(cells) != R * C:
            err("%s covers %d of %d cells" % (w, len(cells), R * C))
        sp = [i for i in p["words"] if i["w"] == p["spangram"]]
        if not sp:
            err("%s spangram %s is not among the words" % (w, p["spangram"]))
        else:
            s = sides([tuple(x) for x in sp[0]["p"]], R, C)
            if not (("T" in s and "B" in s) or ("L" in s and "R" in s)):
                err("%s spangram does not touch two opposite sides" % w)
        if p["spangram"].lower() in p["clue"].lower():
            err("%s clue gives the spangram away" % w)
    return len(days)


n = check("medical")
m = len(glob.glob(os.path.join(ROOT, "suturix/puzzles/normie/2*.json"))) and check("normie") or 0
print("Medical %d%s. %s" % (n, (", Normie %d" % m) if m else "", "OK" if not bad else "%d ERRORS" % bad))
sys.exit(1 if bad else 0)
