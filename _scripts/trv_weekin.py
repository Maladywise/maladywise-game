#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds a Triviosis "week you just played" quiz from the past week's puzzles.

Ten questions drawn from the seven days ending on the given Sunday: two Dxtective cases, two
Toxiquest poisonings, and one each from Arrhythmix, Anatomegaly, Panelysis, Opacitis, Glimpsis and
Comorbix. Every question stands on its own, so someone who missed the week can still answer it.

    python3 _scripts/trv_weekin.py 2027-01-03            print the quiz
    python3 _scripts/trv_weekin.py 2027-01-03 --write    write it into triviosis/quizzes.json
"""
import os, re, sys, json, glob, random, datetime, io

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DAY = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def load(pattern):
    out = []
    for f in sorted(glob.glob(os.path.join(ROOT, pattern))):
        try:
            d = json.load(open(f, encoding="utf-8"))
        except ValueError:
            continue
        out.extend(d if isinstance(d, list) else list(d.values()))
    return [x for x in out if isinstance(x, dict) and x.get("date")]


def week(entries, start, end):
    return sorted([x for x in entries if start <= x["date"] <= end], key=lambda x: x["date"])


def spread(rng, entries, n=1):
    """Pick n of the week's puzzles at random, so a recap is not all from the same day."""
    e = list(entries)
    rng.shuffle(e)
    return sorted(e[:n], key=lambda x: x["date"])


def dayname(date):
    return DAY[datetime.date.fromisoformat(date).weekday()]


def trim(s, n=150):
    s = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s or "")).strip()
    return s if len(s) <= n else s[:n - 1].rsplit(" ", 1)[0] + "\u2026"


def pick(rng, pool, not_, n=3):
    pool = [p for p in dict.fromkeys(pool) if p and p != not_]
    rng.shuffle(pool)
    return pool[:n]


def q(text, a, w, e):
    return {"q": text, "a": a, "w": w, "e": e}


def build(sunday, rng):
    # the seven days BEFORE this quiz: today's puzzles are not spoiled for anyone who has not played
    d0 = datetime.date.fromisoformat(sunday)
    end = (d0 - datetime.timedelta(days=1)).isoformat()
    start = (d0 - datetime.timedelta(days=7)).isoformat()
    qs = []

    cases = week(load("cases/*.json"), start, end)
    allcases = [c["answer"] for c in load("cases/*.json")]
    for c in spread(rng, cases, 2):
        clue = c["clues"][0]["t"] if c.get("clues") else c.get("title", "")
        qs.append(q("%s\u2019s Dxtective: %s What was it?" % (dayname(c["date"]), trim(clue)),
                    c["answer"], pick(rng, allcases, c["answer"]),
                    trim(c.get("pearl") or "", 220) or "Six clues, one diagnosis."))

    bank = json.load(open(os.path.join(ROOT, "toxiquest/bank.json"), encoding="utf-8"))["cases"]
    tox = week([dict(x, **bank.get(x["case"], {})) for x in load("toxiquest/puzzles/*.json")
                if x.get("case") in bank], start, end)
    for t in spread(rng, tox, 2):
        susp = [s["name"] for s in t["suspects"]]
        qs.append(q("%s\u2019s Toxiquest: %s Which was it?" % (dayname(t["date"]), trim(t["note"])),
                    t["answer"], pick(rng, susp, t["answer"]), trim(t.get("tip") or t.get("win") or "", 220)))

    for a in spread(rng, week(load("arrhythmix/puzzles/puzzles.json"), start, end)):
        qs.append(q("This week\u2019s Arrhythmix: %s What was the rhythm?" % trim(a["vignette"]),
                    a["answer"], pick(rng, a.get("options") or [], a["answer"]),
                    trim(a.get("pearl") or a.get("explanation") or "", 220)))

    for p in spread(rng, week(load("panelysis/puzzles/*.json"), start, end)):
        qs.append(q("%s\u2019s Panelysis: %s \u2014 %s What did the bloods show?"
                    % (dayname(p["date"]), p.get("patient", ""), trim(p.get("story", ""), 130)),
                    p["answer"], pick(rng, p.get("wrong") or [], p["answer"]),
                    trim(p.get("pearl") or p.get("why") or "", 220)))

    for g, label in (("opacitis", "Opacitis"), ("glimpsis", "Glimpsis")):
        for x in spread(rng, week(load("%s/puzzles/*.json" % g), start, end)):
            qs.append(q("%s\u2019s %s: %s What was the diagnosis?"
                        % (dayname(x["date"]), label, trim(x.get("context", ""), 150)),
                        x["answer"], pick(rng, x.get("wrong") or [], x["answer"]),
                        trim(x.get("pearl") or x.get("why") or "", 220)))

    for l in spread(rng, week(load("anatomegaly/puzzles/*.json"), start, end)):
        rounds = [r for r in l.get("rounds", []) if r.get("answer") and r.get("wrong")]
        if rounds:
            r = rng.choice(rounds)
            qs.append(q("%s\u2019s Anatomegaly asked: %s" % (dayname(l["date"]), r["q"]),
                        r["answer"], pick(rng, r["wrong"], r["answer"]), trim(r.get("why") or "", 220)))

    for cb in spread(rng, week(load("comorbix/puzzles/*.json"), start, end)):
        groups = [g for g in cb.get("groups", []) if g.get("words") and g.get("label")]
        if len(groups) >= 2:
            g0 = rng.choice(groups)
            word = rng.choice(g0["words"])
            qs.append(q("%s\u2019s Comorbix: which group did %s belong to?" % (dayname(cb["date"]), word),
                        g0["label"], pick(rng, [x["label"] for x in groups], g0["label"]),
                        trim(g0.get("info") or "", 220)))

    return qs


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    sunday = argv[0]
    rng = random.Random(sunday)
    qs = build(sunday, rng)
    if len(qs) < 10:
        print("only %d questions \u2014 a game may have no puzzle that week" % len(qs))
    quiz = {"date": sunday, "number": 0, "difficulty": "Medium",
            "theme": "The week you just played", "questions": qs[:10]}
    if "--write" in argv:
        p = os.path.join(ROOT, "triviosis", "quizzes.json")
        d = json.load(open(p, encoding="utf-8"))
        nums = [x["number"] for x in d if isinstance(x.get("number"), int)]
        old = [x for x in d if x["date"] == sunday]
        quiz["number"] = old[0]["number"] if old else (max(nums) + 1 if nums else 1)
        quiz["difficulty"] = old[0]["difficulty"] if old else "Medium"
        d = [x for x in d if x["date"] != sunday] + [quiz]
        d.sort(key=lambda x: x["date"])
        json.dump(d, io.open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("written: %s, %d questions" % (sunday, len(quiz["questions"])))
    else:
        for i, x in enumerate(quiz["questions"], 1):
            print("%2d %s\n    -> %s | %s" % (i, x["q"], x["a"], " / ".join(x["w"])))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
