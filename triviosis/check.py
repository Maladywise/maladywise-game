#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validate the Triviosis quizzes: python3 triviosis/check.py

Triviosis was the busiest daily game with no checker of its own (29.8 opens a day).
Rules checked:
  structure   ten questions a day, one answer and three wrong options each, no duplicate
              options within a question, an explanation on every question
  dates       valid, unique, contiguous numbering, no gap in the run of days
  difficulty  the pattern actually shipped since the weekend rule of 25 Dec 2026:
              Mon Easy, Tue Easy, Wed Hard, Thu Medium, Fri Hard, Sat and Sun Mixed.
              From SWAP_FROM the owner swapped Wednesday and Thursday (29 Dec 2026), so
              difficulty climbs steadily: Mon Easy, Tue Easy, Wed Medium, Thu Hard, Fri
              Hard. Before that date it shipped the other way round, Hard then Medium, and
              those days are left as played.
              "Einstein" is a deliberate one-off special and is allowed any day.
              Days before PATTERN_FROM predate the rule and are not checked for it.
  repeats     the same question text must not appear twice, and a theme must not repeat
              within 120 days
  giveaway    the answer must not appear inside the question text

Weekend quizzes are generated (_scripts/triv_weekend.py, _scripts/trv_weekin.py) from the
week just gone, so their questions deliberately repeat that week's weekday questions.
Weekend days are therefore exempt from the repeat rule, not from anything else.
"""
import datetime
import glob
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Mon=0. Medical and Normie shipped different Wednesdays and Thursdays. Normie is frozen,
# so its own pattern is recorded rather than aligned to Medical's.
WEEKDAY = {
    "Medical": ["Easy", "Easy", "Hard", "Medium", "Hard", "Mixed", "Mixed"],
    "Normie": ["Easy", "Easy", "Medium", "Medium", "Hard", "Mixed", "Mixed"],
}
# Owner, 29 Dec 2026: swap Wednesday and Thursday from March, so the week climbs.
SWAP_FROM = "2027-03-01"
SWAPPED = {
    "Medical": ["Easy", "Easy", "Medium", "Hard", "Hard", "Mixed", "Mixed"],
    "Normie": WEEKDAY["Normie"],   # Normie is frozen; nothing new is written for it
}
PATTERN_FROM = "2026-12-25"
ALL_DIFF = {"Easy", "Medium", "Hard", "Genius", "Mixed", "Einstein"}
# Themes the weekend generators reuse every week by design.
GEN_THEMES = {"the week you just played", "the week's mix", "the week\u2019s mix"}
# Answers too generic for the giveaway rule: the word is bound to be in the stem.
GENERIC = {"myth", "fact", "true", "false", "yes", "no", "both", "neither", "all of these", "none of these"}
bad = []


def err(m):
    bad.append(m)


def check(path, label):
    days = json.load(io.open(path, encoding="utf-8"))
    seen_q, themes, nums, dates = {}, {}, [], []
    for d in sorted(days, key=lambda x: x.get("date") or ""):
        w = "%s %s:" % (label, d.get("date", "?"))
        try:
            dd = datetime.date.fromisoformat(d["date"])
        except Exception:
            err("%s bad or missing date" % w)
            continue
        dates.append(dd)
        nums.append(d.get("number"))
        weekend = dd.weekday() >= 5
        want = (SWAPPED if d["date"] >= SWAP_FROM else WEEKDAY)[label][dd.weekday()]
        got = d.get("difficulty")
        if got not in ALL_DIFF:
            err("%s unknown difficulty %r" % (w, got))
        elif got != want and got != "Einstein" and d["date"] >= PATTERN_FROM:
            err("%s difficulty %r should be %r" % (w, got, want))
        if not d.get("theme"):
            err("%s no theme" % w)
        else:
            t = d["theme"].strip().lower()
            if t in themes and (dd - themes[t]).days < 120 and not weekend and t not in GEN_THEMES:
                err("%s theme repeats within 120 days (also %s): %s" % (w, themes[t], d["theme"]))
            themes[t] = dd
        qs = d.get("questions") or []
        if len(qs) != 10:
            err("%s %d questions, should be 10" % (w, len(qs)))
        for q in qs:
            text = (q.get("q") or "").strip()
            ans = (q.get("a") or "").strip()
            wrong = q.get("w") or []
            if not text or not ans:
                err("%s question or answer missing" % w)
                continue
            if len(wrong) != 3:
                err("%s %d wrong options, should be 3: %s" % (w, len(wrong), text[:50]))
            opts = [ans] + list(wrong)
            if len(set(o.strip().lower() for o in opts if o)) != len(opts):
                err("%s duplicate options: %s" % (w, text[:50]))
            if not q.get("e"):
                err("%s no explanation: %s" % (w, text[:50]))
            # An answer of one or two words inside the question gives it away. Longer
            # answers often legitimately echo a phrase from the stem.
            if (ans and len(ans.split()) <= 2 and ans.lower() not in GENERIC
                    and not re.fullmatch(r"[\d\s.,%/-]+\w*", ans)
                    and re.search(r"\b%s\b" % re.escape(ans), text, re.I)):
                err("%s answer appears in the question: %s" % (w, text[:50]))
            k = text.lower()
            if k in seen_q and not weekend:
                err("%s question also used on %s: %s" % (w, seen_q[k], text[:50]))
            seen_q.setdefault(k, d["date"])
    if len(set(dates)) != len(dates):
        err("%s duplicate dates" % label)
    if dates:
        span = (max(dates) - min(dates)).days + 1
        if span != len(dates):
            err("%s %d days across a %d-day span: there is a gap" % (label, len(dates), span))
    ns = [n for n in nums if isinstance(n, int)]
    if len(ns) != len(nums):
        err("%s a day has no number" % label)
    elif ns and sorted(ns) != list(range(min(ns), min(ns) + len(ns))):
        err("%s puzzle numbers are not contiguous" % label)
    return len(days)


n = check(os.path.join(ROOT, "triviosis", "quizzes.json"), "Medical")
nn = 0
nor = os.path.join(ROOT, "triviosis", "normie.json")
if os.path.exists(nor):
    nn = check(nor, "Normie")
for m in bad[:40]:
    print("  " + m)
if len(bad) > 40:
    print("  ... and %d more" % (len(bad) - 40))
print("Medical %d, Normie %d." % (n, nn), "OK" if not bad else "%d problem(s)" % len(bad))
sys.exit(1 if bad else 0)
