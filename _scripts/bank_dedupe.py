#!/usr/bin/env python3
"""Remove duplicate questions from the quiz banks (26 Dec 2026).

Duplicates arrive two ways: a puzzle reused on a later date gets harvested twice,
and re-running a one-off builder script appends its questions again. quiz_banks
now dedupes the banks it owns, but not every bank passes through it, so this
sweeps the lot.

A question is the same question when its text, its answer and its image all
match. Image questions share a stem - "What does this X-ray show?" is the whole
question - so the text alone is not enough to judge by.

Safe to run any time:  python3 _scripts/bank_dedupe.py
"""
import glob, io, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "quizbank")


def norm(t):
    return re.sub(r"[^a-z0-9]+", "", (t or "").lower())


def key(q):
    return (norm(q.get("q")), norm(q.get("a")), (q.get("img") or {}).get("url", ""))


def run(quiet=False):
    total = 0
    for f in sorted(glob.glob(os.path.join(OUT, "*.json"))):
        if os.path.basename(f).startswith("_"):
            continue
        try:
            d = json.load(io.open(f, encoding="utf-8"))
        except Exception:
            continue
        extra = d.get("extra", [])
        seen, keep = set(), []
        for q in extra:
            k = key(q)
            if k in seen:
                continue
            seen.add(k)
            keep.append(q)
        n = len(extra) - len(keep)
        if n:
            d["extra"] = keep
            io.open(f, "w", encoding="utf-8").write(
                json.dumps(d, ensure_ascii=False, separators=(",", ":")))
            total += n
            if not quiet:
                print("bank_dedupe: %-28s -%d" % (os.path.basename(f)[:-5], n))
    if not quiet:
        print("bank_dedupe: removed %d duplicate questions" % total)
    return total


if __name__ == "__main__":
    run()
