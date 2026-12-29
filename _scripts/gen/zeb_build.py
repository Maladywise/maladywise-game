#!/usr/bin/env python3
"""Build a month of Zebritis days: python3 _scripts/gen/zeb_build.py zeb_feb27 2027-02

Zebritis is the most-played game on the site (71 opens a day over the 28 days to 29 Dec 2026) and it
went to five prompts a day on 1 Jan 2027, so it burns prompts faster than any other game. Days were
written by hand a month at a time; this takes a module of prompts and does the rest.

The module supplies POOL = [prompt, ...]; each day takes five prompts plus a spare, in order.
A prompt is {"q": ..., "note": ..., "a": [[name, rarity, [alternative spellings], source], ...]}.

Every rule zebritis_check.py enforces is checked here too, before anything is written:
  - the question has not been asked before, anywhere in the corpus
  - its answer set does not overlap an existing set by 75% or more
  - rarity values come only from 1, 3, 6, 10, 20, with exactly one unicorn (20)
  - at least six answers, none repeated
  - every answer is [name, rarity, list of alternatives, source]
"""
import io, json, os, sys, glob, datetime, importlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
DIFF = {0: "Easy", 1: "Easy", 2: "Medium", 3: "Medium", 4: "Hard", 5: "Hard", 6: "Genius"}
OK_RARITY = {1, 3, 6, 10, 20}


def corpus(skip_month=None):
    seen, sets, number = {}, {}, 0
    for f in sorted(glob.glob(os.path.join(ROOT, "zebritis/puzzles/2*.json"))):
        if skip_month and os.path.basename(f) == skip_month + ".json":
            continue
        for r in json.load(io.open(f, encoding="utf-8")):
            if not skip_month or r["date"] < skip_month + "-01":
                number = max(number, r["number"])
            for p in r["prompts"] + ([r["spare"]] if r.get("spare") else []):
                seen.setdefault(p["q"].strip().lower(), r["date"])
                sets[p["q"]] = (r["date"], set(a[0].strip().lower() for a in p["a"]))
    return seen, sets, number


def check(prompts, seen, sets):
    errs = []
    local = {}
    for p in prompts:
        q = p["q"].strip().lower()
        if q in seen:
            errs.append('duplicate question (also %s): %s' % (seen[q], p["q"][:60]))
        if q in local:
            errs.append('question twice in this month: %s' % p["q"][:60])
        local[q] = 1
        mine = set(a[0].strip().lower() for a in p["a"])
        for oq, (odate, oset) in list(sets.items()):
            ov = len(mine & oset) / max(1, min(len(mine), len(oset)))
            if ov >= 0.75:
                errs.append('%d%% same answers as %s "%s" <- %s' % (int(ov * 100), odate, oq[:40], p["q"][:40]))
        vals = [a[1] for a in p["a"]]
        bad = sorted(set(vals) - OK_RARITY)
        if bad:
            errs.append('rarity %s not allowed in %s' % (bad, p["q"][:45]))
        if vals.count(20) != 1:
            errs.append('%d unicorns (need exactly 1) in %s' % (vals.count(20), p["q"][:45]))
        if len(p["a"]) < 6:
            errs.append('only %d answers in %s' % (len(p["a"]), p["q"][:45]))
        names = [a[0].strip().lower() for a in p["a"]]
        if len(set(names)) != len(names):
            errs.append('an answer appears twice in %s' % p["q"][:45])
        for a in p["a"]:
            if len(a) < 4 or not isinstance(a[2], list) or not isinstance(a[3], str):
                errs.append('answer shape wrong: %s in %s' % (a[0], p["q"][:40]))
        if not p.get("note", "").strip():
            errs.append('no note on %s' % p["q"][:45])
        sets[p["q"]] = ("(this month)", mine)
        seen[q] = "(this month)"
    return errs


def main():
    if len(sys.argv) < 3:
        print(__doc__); return 2
    mod, ym = sys.argv[1], sys.argv[2]
    POOL = list(importlib.import_module(mod).POOL)
    y, m = int(ym[:4]), int(ym[5:7])
    ndays = (datetime.date(y + (m == 12), m % 12 + 1, 1) - datetime.date(y, m, 1)).days
    need = ndays * 6
    if len(POOL) < need:
        print("  FAIL pool has %d prompts, %s needs %d (5 a day plus a spare)" % (len(POOL), ym, need))
        return 1
    seen, sets, number = corpus(skip_month=ym)
    errs = check(POOL[:need], seen, sets)
    if errs:
        for e in errs[:40]:
            print("  FAIL", e)
        print("%d problem(s); nothing written" % len(errs))
        return 1
    out = []
    d = datetime.date(y, m, 1)
    i = 0
    while d.month == m:
        number += 1
        out.append({"date": d.isoformat(), "number": number, "difficulty": DIFF[d.weekday()],
                    "prompts": POOL[i:i + 5], "spare": POOL[i + 5]})
        i += 6
        d += datetime.timedelta(days=1)
    io.open(os.path.join(ROOT, "zebritis/puzzles/%s.json" % ym), "w", encoding="utf-8").write(
        json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print("%s: %d days, #%d-#%d, %d prompts and %d spares"
          % (ym, len(out), out[0]["number"], out[-1]["number"], len(out) * 5, len(out)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
