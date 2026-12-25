#!/usr/bin/env python3
"""Record how many hand-written questions each quiz bank holds (26 Dec 2026).

The build has twice deleted hand-written bank questions and nobody noticed,
because a thinner quiz looks exactly like a working one. A harvested question
carries a date; a hand-written or harvested-with-image one does not, so the
undated count is the thing worth guarding.

This writes the baseline. site_check compares against it and reports any bank
that has lost questions or disappeared.

Re-record deliberately, after adding or removing questions on purpose:
    python3 _scripts/bank_guard.py
"""
import glob, io, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "quizbank")
GUARD = os.path.join(OUT, "_guard.json")


def counts():
    out = {}
    for f in sorted(glob.glob(os.path.join(OUT, "*.json"))):
        name = os.path.basename(f)[:-5]
        if name.startswith("_"):
            continue
        try:
            extra = json.load(io.open(f, encoding="utf-8")).get("extra", [])
        except Exception:
            continue
        n = sum(1 for q in extra if not q.get("d"))
        if n:
            out[name] = n
    return out


def main():
    c = counts()
    io.open(GUARD, "w", encoding="utf-8").write(json.dumps(
        {"_about": "Expected count of hand-written (undated) questions per quiz bank. "
                   "site_check fails if a bank drops below these. Re-record with "
                   "_scripts/bank_guard.py after deliberate changes.",
         "banks": c}, ensure_ascii=False, indent=1, sort_keys=True))
    print("bank_guard: recorded %d banks, %d hand-written questions"
          % (len(c), sum(c.values())))


if __name__ == "__main__":
    main()
