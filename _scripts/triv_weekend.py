# -*- coding: utf-8 -*-
"""Weekend Triviosis: ten questions drawn from that week's themes.

25 Dec 2026 (owner): "Forget twenty at weekends. Just make the weekend triviosis 10 questions
but make it a collection of all the weekly themes that week."

Twenty-question weekends needed eighty questions written for January alone. This builds the
weekend quiz from the Monday-to-Friday quizzes of the week just gone instead: two questions
from each weekday, ten in all. Saturday takes the first two of each, Sunday the next two, so
the two days never repeat a question and the whole thing is reproducible.

Only future dates are touched; past weekends are left as they were played.
Run again after new weekday quizzes land and the weekends follow them.

The themed weekend quizzes this displaces are written content, so they are not thrown away:
each one is appended to triviosis/parked-<file> with its theme and questions, ready to be
dropped into a future weekday slot. Parking is keyed by theme, so re-running does not
duplicate them.
"""
import datetime
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PER_DAY = 2
THEME = "The week's mix"


def weekdays_before(day, by_date):
    """The Mon-Fri entries of the week this weekend day closes."""
    monday = day - datetime.timedelta(days=day.weekday())
    out = []
    for i in range(5):
        e = by_date.get(monday + datetime.timedelta(days=i))
        if e:
            out.append(e)
    return out


def park(path, e):
    """Keep a displaced themed quiz so it can be scheduled again later."""
    if e.get("theme") == THEME:
        return
    p = os.path.join(os.path.dirname(path), "parked-" + os.path.basename(path))
    out = json.load(io.open(p, encoding="utf-8")) if os.path.exists(p) else []
    if any(x["theme"] == e["theme"] for x in out):
        return
    out.append({"theme": e["theme"], "difficulty": e["difficulty"],
                "was": e["date"], "questions": e["questions"]})
    io.open(p, "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, indent=1) + "\n")


def build(path, today, quiet=False):
    if not os.path.exists(path):
        return 0
    data = json.load(io.open(path, encoding="utf-8"))
    by_date = {}
    for e in data:
        by_date[datetime.date(*map(int, e["date"].split("-")))] = e

    n = 0
    for e in data:
        day = datetime.date(*map(int, e["date"].split("-")))
        if day < today or day.weekday() < 5:
            continue
        week = weekdays_before(day, by_date)
        if len(week) < 5:
            if not quiet:
                print("  skipped %s: only %d weekday quizzes that week" % (e["date"], len(week)))
            continue
        off = 0 if day.weekday() == 5 else PER_DAY
        qs = []
        for w in week:
            qs.extend(w["questions"][off:off + PER_DAY])
        if len(qs) != PER_DAY * 5:
            if not quiet:
                print("  skipped %s: a weekday quiz is too short" % e["date"])
            continue
        if e["questions"] == qs and e["theme"] == THEME:
            continue
        park(path, e)
        e["questions"] = [dict(q) for q in qs]
        e["theme"] = THEME
        e["difficulty"] = "Mixed"
        n += 1

    if n:
        io.open(path, "w", encoding="utf-8").write(
            json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    if not quiet:
        print("%s: %d weekend quiz(zes) rebuilt" % (os.path.basename(path), n))
    return n


def main():
    today = datetime.date.today()
    for f in ("quizzes.json", "normie.json"):
        build(os.path.join(ROOT, "triviosis", f), today)


if __name__ == "__main__":
    main()
