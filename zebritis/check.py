#!/usr/bin/env python3
"""Checks every shipped Zebritis month. Run from the repo root.

Two tiers of rule. STRUCTURE is checked on every day ever shipped: dates, numbering,
answer shape, duplicate answers, duplicate questions, known difficulty label.
The STYLE rules - a note on every prompt, exactly one unicorn, at least six answers,
rarity on the 1/3/6/10/20 ladder, and no prompt repeating 75% of an earlier prompt's
answers - are enforced by the generator (_scripts/gen/zeb_build.py) and only apply
from STRICT_FROM, the first month it built. Everything before that was hand-written
without them. The game handles off-ladder rarities (see BANDK in zebritis.js) and
extra unicorns, so rewriting history would be churn rather than a fix.

Two of the style rules are deliberately wrong for closed-list prompts - "name one of
the five EEG bands" has five answers and no rarest one - which is why the generator
only writes open-ended prompts. If a closed-list prompt is ever added after
STRICT_FROM, exempt that date rather than padding it with invented answers.

EXEMPT lists defects that already shipped and are not worth rewriting. Adding to it
is a decision, not a convenience: a new failure should be fixed, not exempted.
"""
import io, json, os, sys, glob, datetime

DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "puzzles")
RAR = {1, 3, 6, 10, 20}
DIFF = {"Easy", "Medium", "Hard", "Genius", "Einstein"}
# (label, question) pairs already shipped. The Life's Essential 8 prompt ran twice,
# on 26 Nov and 28 Dec 2026, 32 days apart. Both are in the past.
EXEMPT = {("Medical", "name one of the american heart association's 'life's essential 8' for heart health")}
STRICT_FROM = "2027-02-01"


def load(folder):
    days = []
    for f in sorted(glob.glob(os.path.join(folder, "*.json"))):
        days += json.load(io.open(f, encoding="utf-8"))
    return days


def overlap(a, b):
    if not a or not b:
        return 0
    return 100 * len(a & b) // min(len(a), len(b))


def check(days, label):
    errs = []
    seen_q, seen_sets, nums, dates = {}, [], [], set()
    for d in sorted(days, key=lambda x: x["date"]):
        where = "%s %s" % (label, d["date"])
        strict = d["date"] >= STRICT_FROM
        try:
            datetime.date.fromisoformat(d["date"])
        except Exception:
            errs.append("%s: bad date" % where)
        if d["date"] in dates:
            errs.append("%s: duplicate date" % where)
        dates.add(d["date"])
        nums.append(d["number"])
        if d.get("difficulty") not in DIFF:
            errs.append("%s: bad difficulty %r" % (where, d.get("difficulty")))
        if not d.get("prompts"):
            errs.append("%s: no prompts" % where)
        qs = set()
        for p in d.get("prompts", []):
            q = p["q"].strip().lower()
            if q in qs:
                errs.append("%s: question twice in the day: %s" % (where, p["q"]))
            qs.add(q)
            if q in seen_q and (label, q) not in EXEMPT:
                errs.append("%s: duplicate question (also %s): %s" % (where, seen_q[q], p["q"]))
            seen_q[q] = d["date"]
            answers = p.get("a") or []
            if len(answers) < (6 if strict else 4):
                errs.append("%s: only %d answers: %s" % (where, len(answers), p["q"]))
            names, rar = set(), []
            for a in answers:
                if not isinstance(a, list) or len(a) < 2:
                    errs.append("%s: bad answer shape in %s" % (where, p["q"]))
                    continue
                n = str(a[0]).strip().lower()
                if n in names:
                    errs.append("%s: duplicate answer %r in %s" % (where, a[0], p["q"]))
                names.add(n)
                if a[1] not in RAR and strict:
                    errs.append("%s: rarity %r not in %s: %s" % (where, a[1], sorted(RAR), p["q"]))
                rar.append(a[1])
            if rar.count(20) != 1 and strict:
                errs.append("%s: %d unicorns (need exactly 1): %s" % (where, rar.count(20), p["q"]))
            if not p.get("note") and strict:
                errs.append("%s: no note: %s" % (where, p["q"]))
            for od, oq, os_ in seen_sets:
                v = overlap(names, os_)
                if v >= 75 and strict:
                    errs.append("%s: %d%% same answers as %s %r <- %s" % (where, v, od, oq, p["q"]))
            seen_sets.append((d["date"], p["q"], names))
    # Numbering is only contiguous for Medical. Normie is frozen (owner decision) and its
    # numbers were left aligned to the Medical run, so it has a gap from #70 to #89 where
    # no Normie days were written. That gap is history, not a defect.
    if label == "Medical" and nums and sorted(nums) != list(range(min(nums), min(nums) + len(nums))):
        errs.append("%s: puzzle numbers are not contiguous" % label)
    if len(set(nums)) != len(nums):
        errs.append("%s: duplicate puzzle numbers" % label)
    return errs


def main():
    out = []
    med = load(DIR)
    out.append(("Medical", med, check(med, "Medical")))
    nor_dir = os.path.join(DIR, "normie")
    if os.path.isdir(nor_dir):
        nor = load(nor_dir)
        out.append(("Normie", nor, check(nor, "Normie")))
    errs = [e for _, _, es in out for e in es]
    for e in errs[:40]:
        print("  " + e)
    if len(errs) > 40:
        print("  ... and %d more" % (len(errs) - 40))
    print(", ".join("%s %d" % (n, len(d)) for n, d, _ in out) + (". OK" if not errs else ". %d PROBLEMS" % len(errs)))
    sys.exit(1 if errs else 0)


main()
