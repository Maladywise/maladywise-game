#!/usr/bin/env python3
"""Build Suturix day files from themes: python3 _scripts/gen/sut_build.py <themes_module> <YYYY-MM>

Suturix boards were laid out by hand, so the game never had more than six weeks of puzzles and ran out
on 31 Dec 2026 while live and counted. A theme now only needs a clue, a spangram and a pool of themed
words; this picks a subset whose letters fill the grid exactly and sut_pack.py lays the paths.

A themes module supplies DAYS = {"YYYY-MM-DD": {"clue": ..., "spangram": ..., "pool": [...]}}.
Saturdays are Suturix Long: 10 rows of 7 (70 letters, "long": true). Every other day is 8 rows of 6 (48).
"""
import io, json, os, sys, glob, random, datetime, importlib, itertools

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from sut_pack import pack, verify

DIFF = {0: "Easy", 1: "Easy", 2: "Medium", 3: "Medium", 4: "Hard", 5: "Hard", 6: "Genius"}


def past(skip=None, before=None):
    """Everything already used, ignoring the month being rebuilt so a rerun does not clash with itself."""
    words, clues, spans, number = set(), set(), set(), 0
    for p in sorted(glob.glob(os.path.join(ROOT, "suturix/puzzles/2*.json"))):
        if skip and os.path.basename(p) == skip + ".json":
            continue
        for x in json.load(io.open(p, encoding="utf-8")):
            # number continues from the last puzzle BEFORE this month, so rebuilding a month in the
            # middle of the run does not renumber everything after it
            if before is None or x["date"] < before:
                number = max(number, x["number"])
            clues.add(x["clue"].lower()); spans.add(x["spangram"])
            for w in x["words"]:
                words.add(w["w"])
    return words, clues, spans, number


def choose(pool, spangram, total, rng, want=(5, 9)):
    """Pick words from the pool so spangram + words use exactly `total` letters.

    Tries the LARGEST word count first: the hand-laid boards averaged seven or eight words, and a board
    with five long words is a duller hunt than one with eight short ones.
    """
    need = total - len(spangram)
    pool = [w for w in pool if w != spangram]
    for n in range(want[1], want[0] - 1, -1):
        combos = [c for c in itertools.combinations(pool, n) if sum(len(w) for w in c) == need]
        if combos:
            return list(rng.choice(combos))
    return None


def build(mod, ym, strict=True):
    themes = importlib.import_module(mod).DAYS
    old_words, old_clues, old_spans, number = past(skip=ym, before=ym + "-01")
    rng = random.Random(hash(ym) & 0xffff)
    y, m = int(ym[:4]), int(ym[5:7])
    day = datetime.date(y, m, 1)
    rows_out, problems = [], []
    while day.month == m:
        k = day.isoformat()
        t = themes.get(k)
        if not t:
            problems.append("%s: no theme" % k); day += datetime.timedelta(days=1); continue
        long_day = day.weekday() == 5
        R, C = (10, 7) if long_day else (8, 6)
        sp = t["spangram"]
        if sp in old_spans:
            problems.append("%s: spangram already used: %s" % (k, sp))
        if t["clue"].lower() in old_clues:
            problems.append("%s: clue already used: %s" % (k, t["clue"]))
        words = choose(t["pool"], sp, R * C, rng)
        if not words:
            problems.append("%s: no subset of the pool fills %d letters (pool %s)" % (k, R * C, sum(len(w) for w in t["pool"])))
            day += datetime.timedelta(days=1); continue
        got = None
        for seed in range(1, 9):
            got = pack(words, sp, R, C, seed=seed, tries=900)
            if got:
                break
        if not got:
            problems.append("%s: could not pack %s" % (k, sp))
            day += datetime.timedelta(days=1); continue
        why = verify(got[0], got[1], sp)
        if why:
            problems.append("%s: %s" % (k, why)); day += datetime.timedelta(days=1); continue
        number += 1
        e = {"date": k, "number": number, "difficulty": DIFF[day.weekday()], "clue": t["clue"],
             "rows": got[0], "spangram": sp, "words": got[1]}
        if long_day:
            e["long"] = True
        rows_out.append(e)
        old_spans.add(sp); old_clues.add(t["clue"].lower())
        day += datetime.timedelta(days=1)
    if problems:
        for p in problems:
            print("  FAIL", p)
        if strict:
            raise SystemExit("%d day(s) rejected; nothing written" % len(problems))
    p = os.path.join(ROOT, "suturix/puzzles/%s.json" % ym)
    io.open(p, "w", encoding="utf-8").write(json.dumps(rows_out, ensure_ascii=False, indent=1) + "\n")
    print("%s: %d days, #%d-#%d" % (ym, len(rows_out), rows_out[0]["number"], rows_out[-1]["number"]))


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(2)
    build(sys.argv[1], sys.argv[2])
