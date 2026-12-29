#!/usr/bin/env python3
"""Write Sensitosis day files from the test bank: python3 _scripts/gen/sen_build.py 2027-01 2027-03

Sensitosis puzzles were hand-scheduled, which is why they ran out on 31 Dec 2026 with the game live.
Each day is five rounds drawn from sensitosis/tests.json (84 tests). The player sees the FIRST round
that has no twist, so round 0 is always a clean test, and the rest fill the day for the archive.

Scheduling rules, tighter than the hand-written months:
  - the shown test (round 0) never repeats within 60 days (the old files repeated one after 2)
  - no test appears twice in the same day
  - a test is reused only once every other test has had a turn
  - difficulty follows the weekday, as every other dated game does
Twists are hand-written content with their own sources, so nothing here invents one.
"""
import io, json, os, sys, glob, random, datetime, collections

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DIFF = {0: "Easy", 1: "Easy", 2: "Medium", 3: "Medium", 4: "Hard", 5: "Hard", 6: "Genius"}


def load_existing():
    days = []
    for p in sorted(glob.glob(os.path.join(ROOT, "sensitosis/puzzles/2*.json"))):
        days += json.load(io.open(p, encoding="utf-8"))
    days.sort(key=lambda x: x["date"])
    return days


def months(a, b):
    y, m = int(a[:4]), int(a[5:7]); out = []
    while "%04d-%02d" % (y, m) <= b:
        out.append("%04d-%02d" % (y, m))
        m += 1
        if m == 13: y, m = y + 1, 1
    return out


def main():
    if len(sys.argv) < 3:
        print(__doc__); return 2
    first, last = sys.argv[1], sys.argv[2]
    tests = json.load(io.open(os.path.join(ROOT, "sensitosis/tests.json"), encoding="utf-8"))["tests"]
    keys = sorted(tests)
    old = load_existing()
    number = max([d["number"] for d in old] or [0])
    shown_last = {}          # test -> last date it was the shown round
    used_count = collections.Counter()
    for d in old:
        used_count.update(r["test"] for r in d["rounds"])
        shown_last[d["rounds"][0]["test"]] = d["date"]

    rng = random.Random(20261229)
    written = {}
    for ym in months(first, last):
        y, m = int(ym[:4]), int(ym[5:7])
        day = datetime.date(y, m, 1)
        rows = []
        while day.month == m:
            k = day.isoformat()
            # round 0: least-used test that has not been shown in 60 days
            def ok_shown(t):
                p = shown_last.get(t)
                return not p or (day - datetime.date.fromisoformat(p)).days >= 60
            pool = [t for t in keys if ok_shown(t)]
            if not pool:
                pool = sorted(keys, key=lambda t: shown_last.get(t, ""))[:10]
            lead = min(sorted(pool, key=lambda t: (used_count[t], rng.random())), key=lambda t: (used_count[t], t))
            picks = [lead]
            # rounds 1-4: least-used tests not already in the day
            rest = sorted([t for t in keys if t not in picks], key=lambda t: (used_count[t], rng.random()))
            picks += rest[:4]
            for t in picks:
                used_count[t] += 1
            shown_last[lead] = k
            number += 1
            rows.append({"date": k, "number": number, "difficulty": DIFF[day.weekday()],
                         "rounds": [{"test": t} for t in picks]})
            day += datetime.timedelta(days=1)
        written[ym] = rows
        p = os.path.join(ROOT, "sensitosis/puzzles/%s.json" % ym)
        io.open(p, "w", encoding="utf-8").write(json.dumps(rows, ensure_ascii=False, indent=1) + "\n")
        print("%s: %d days, #%d-#%d" % (ym, len(rows), rows[0]["number"], rows[-1]["number"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
