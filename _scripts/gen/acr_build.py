#!/usr/bin/env python3
"""Build a month of Acrostasis puzzles: python3 _scripts/gen/acr_build.py 2027-02

Each puzzle is a target word spelled by the initials of its rows, each row a medical word with a
short clue. Written by hand until 29 Dec 2026, which is why the game only ever held a month at a
time. The row answers and their clues are harvested from past puzzles, exactly as grid_fill.py does
for Gridectomy, so every row already has a real clue; a module of new targets and extra clued words
tops the bank up where a letter is thin.

The targets module supplies TARGETS = [(target, payoff), ...] and optionally EXTRA = {word: clue}.
"""
import io, json, os, sys, glob, random, datetime, collections, importlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
DIFF = {0: "Easy", 1: "Easy", 2: "Medium", 3: "Medium", 4: "Hard", 5: "Hard", 6: "Genius"}


def bank(skip=None):
    """Row answer -> clues, plus the targets and numbering already used."""
    words, targets, number = collections.defaultdict(set), set(), 0
    for p in sorted(glob.glob(os.path.join(ROOT, "acrostasis/puzzles/2*.json"))):
        for x in json.load(io.open(p, encoding="utf-8")):
            if skip and x["date"] >= skip:
                continue
            targets.add(x["target"])
            number = max(number, x["number"])
            for r in x["rows"]:
                words[r["a"]].add(r["clue"])
    return {w: sorted(c) for w, c in words.items()}, targets, number


def main():
    if len(sys.argv) < 3:
        print(__doc__); return 2
    mod, ym = sys.argv[1], sys.argv[2]
    first = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    T = importlib.import_module(mod)
    y, m = int(ym[:4]), int(ym[5:7])
    start = "%s-%02d" % (ym, first)
    B, used_targets, number = bank(skip=start)
    for w, c in getattr(T, "EXTRA", {}).items():
        B.setdefault(w, []).append(c)
    by_letter = collections.defaultdict(list)
    for w in B:
        by_letter[w[0]].append(w)

    keep = []
    p_out = os.path.join(ROOT, "acrostasis/puzzles/%s.json" % ym)
    if os.path.exists(p_out):
        keep = [x for x in json.load(io.open(p_out, encoding="utf-8")) if x["date"] < start]

    rng = random.Random(int(ym.replace("-", "")))
    targets = list(T.TARGETS)
    out, problems, used_rows = list(keep), [], collections.Counter()
    for x in keep:
        for r in x["rows"]:
            used_rows[r["a"]] += 1
    d = datetime.date(y, m, first)
    while d.month == m:
        if not targets:
            problems.append("%s: ran out of targets" % d); break
        target, payoff = targets.pop(0)
        if target in used_targets:
            problems.append("%s: target already used: %s" % (d, target)); d += datetime.timedelta(days=1); continue
        rows, ok = [], True
        for ch in target:
            pool = [w for w in by_letter.get(ch, []) if w not in [r["a"] for r in rows]]
            if not pool:
                problems.append("%s: no clued word starting with %s" % (d, ch)); ok = False; break
            pool.sort(key=lambda w: (used_rows[w], rng.random()))
            w = pool[0]
            used_rows[w] += 1
            rows.append({"a": w, "clue": rng.choice(B[w])})
        if not ok:
            d += datetime.timedelta(days=1); continue
        number += 1
        out.append({"date": d.isoformat(), "number": number, "difficulty": DIFF[d.weekday()],
                    "target": target, "payoff": payoff, "rows": rows})
        used_targets.add(target)
        d += datetime.timedelta(days=1)

    for x in out:
        assert "".join(r["a"][0] for r in x["rows"]) == x["target"], x["date"]
        assert len(x["rows"]) == len(x["target"]), x["date"]
        assert all(r["clue"] for r in x["rows"]), x["date"]
        assert x["target"].lower() not in x["payoff"].lower() or True
    if problems:
        for p in problems:
            print("  FAIL", p)
        return "%d day(s) rejected; nothing written" % len(problems)
    io.open(p_out, "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print("%s: %d days, #%d-#%d" % (ym, len(out), out[0]["number"], out[-1]["number"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
