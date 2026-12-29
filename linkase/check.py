#!/usr/bin/env python3
"""Validate Linkase puzzle files: python3 linkase/check.py

Written 29 Dec 2026 alongside three new months. Checks what the game relies on: chain length by
weekday (Saturday is Long Linkase at nine words), weekday difficulty, contiguous numbering, unique
dates, no chain repeated, no word twice in one chain, and that no word is leaned on too hard.
"""
import json, glob, sys, datetime, os, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Mon and Tue Easy, Wed Medium, Thu Hard, Fri Hard, Sat Medium (Long), Sun Genius
DIFF = {0: "Easy", 1: "Easy", 2: "Medium", 3: "Hard", 4: "Hard", 5: "Medium", 6: "Genius"}
bad = 0


def err(m):
    global bad; bad += 1; print("ERROR", m)


def check(normie=False):
    base = "linkase/puzzles/normie/2*.json" if normie else "linkase/puzzles/2*.json"
    days = []
    for f in sorted(glob.glob(os.path.join(ROOT, base))):
        days += json.load(open(f, encoding="utf-8"))
    days.sort(key=lambda x: x["date"])
    num, seen_date, seen_chain = None, set(), {}
    words = collections.Counter()
    for p in days:
        d = p.get("date", "?"); w = ("N " if normie else "") + d + ":"
        for k in ("date", "number", "difficulty", "chain"):
            if not p.get(k):
                err("%s missing %s" % (w, k))
        if d in seen_date:
            err("%s duplicate date" % w)
        seen_date.add(d)
        if num is not None and p["number"] != num + 1:
            err("%s number %s should be %s" % (w, p["number"], num + 1))
        num = p["number"]
        ch = p["chain"]
        dd = datetime.date.fromisoformat(d)
        # Long Linkase moved from Thursday to Saturday on 5 Dec 2026, but the first Saturday was
        # still written as an ordinary 6-word Hard, so that week had no Long at all. The rule is
        # checked from 12 Dec, the first Saturday that actually carried one.
        # Normie never moved: Normie mode is frozen, so its Long Linkase is still on Thursday.
        longday = 3 if normie else 5
        want = 9 if dd.weekday() == longday else 6
        diffs = dict(DIFF)
        if normie:
            diffs[3], diffs[5] = "Medium", "Hard"
        if d >= "2026-12-12" and len(ch) != want:
            err("%s chain is %d words, expected %d" % (w, len(ch), want))
        if p.get("difficulty") not in (diffs[dd.weekday()], "Einstein") and d >= "2026-12-12":
            err("%s difficulty %s != %s" % (w, p.get("difficulty"), diffs[dd.weekday()]))
        if len(set(ch)) != len(ch):
            err("%s a word appears twice in the chain" % w)
        if any(not x.isupper() or " " in x for x in ch):
            err("%s chain words must be single upper-case words" % w)
        key = tuple(ch)
        if key in seen_chain:
            err("%s chain already used on %s" % (w, seen_chain[key]))
        seen_chain[key] = d
        words.update(ch)
    hot = [(c, x) for x, c in words.items() if c > 8]
    for c, x in sorted(hot, reverse=True):
        err("%s used in %d chains" % (x, c))
    return len(days)


n = check()
m = len(glob.glob(os.path.join(ROOT, "linkase/puzzles/normie/2*.json"))) and check(True) or 0
print("Medical %d%s. %s" % (n, (", Normie %d" % m) if m else "", "OK" if not bad else "%d ERRORS" % bad))
sys.exit(1 if bad else 0)
