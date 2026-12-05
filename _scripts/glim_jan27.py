#!/usr/bin/env python3
"""Build glimpsis/puzzles/2027-01.json from CASES plus the fetched image blocks.

Run _scripts/glim_fetch.py first (it writes /tmp/claude-0/glim_img.json), then
    python3 _scripts/glim_jan27.py
Idempotent: rewrites the month file from scratch each time.
Difficulty follows the weekday, as every other Glimpsis month does."""
import json, os, datetime, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = os.path.join(ROOT, "glimpsis")
IMGS = "/tmp/claude-0/glim_img.json"
DIFF = {0: "Easy", 1: "Easy", 2: "Medium", 3: "Medium", 4: "Hard", 5: "Hard", 6: "Genius"}

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from glim_jan27_cases import CASES  # noqa: E402


def main():
    imgs = json.load(open(IMGS, encoding="utf-8"))
    dec = json.load(open(os.path.join(G, "puzzles", "2026-12.json"), encoding="utf-8"))
    n = max(x["number"] for x in dec)
    days, missing = [], []
    d = datetime.date(2027, 1, 1)
    i = 0
    while d.month == 1:
        iso = d.isoformat()
        c = CASES[i]
        n += 1
        if iso not in imgs:
            missing.append(iso)
        else:
            days.append({
                "date": iso, "number": n, "difficulty": DIFF[d.weekday()],
                "title": c["title"], "context": c["context"], "question": c.get("question", "What's the sign?"),
                "img": imgs[iso], "answer": c["answer"], "wrong": c["wrong"], "hints": c["hints"],
                "why": c["why"], "assoc": c["assoc"], "pearl": c["pearl"],
            })
        d += datetime.timedelta(days=1)
        i += 1
    if missing:
        print("NO IMAGE for:", ", ".join(missing))
        return 1
    json.dump(days, open(os.path.join(G, "puzzles", "2027-01.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print("January: %d days, #%d to #%d" % (len(days), days[0]["number"], days[-1]["number"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
