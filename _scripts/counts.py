#!/usr/bin/env python3
"""Count what the site actually holds and bake it into games.js as window.MW_COUNTS.

24 Dec 2026 (owner): the home page now shows how much is on the site -- "457 conditions",
"95 quizzes" and so on. Those numbers are the reason someone clicks, so they must not be
hand-typed: they rot the moment a fact sheet is added. This writes them from the files
themselves, between the COUNTS markers in assets/games.js, the same way popularity.py
writes MW_POPULAR.

The condition count comes from the links on /conditions/, not from counting top-level
folders: every game, hub and about page is a top-level folder too, which is how a draft
of the home page came to claim 621 fact sheets when there are 457.

    python3 _scripts/counts.py
"""

import io
import os
import re
import json
import glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAMES = os.path.join(ROOT, "assets", "games.js")
BEGIN, END = "/* COUNTS:BEGIN */", "/* COUNTS:END */"

# folders that are hubs or sections, not fact sheets
NOT_A_SHEET = {
    "conditions", "medicines", "blood-tests", "tools", "printables", "signs",
    "exercises", "deep-dives", "quizzes", "about", "labs", "days", "research",
    "rare-conditions", "compare", "specialists", "gp-school", "zebra-mail",
}


def dirs(pattern):
    return [p for p in glob.glob(os.path.join(ROOT, pattern)) if os.path.isfile(os.path.join(p, "index.html"))]


def conditions():
    p = os.path.join(ROOT, "conditions", "index.html")
    if not os.path.exists(p):
        return 0
    s = io.open(p, encoding="utf-8").read()
    m = re.search(r"<main.*</main>", s, re.S)
    body = m.group(0) if m else s
    found = set(re.findall(r'href="/([a-z0-9][a-z0-9-]*)/"', body)) - NOT_A_SHEET
    # only count ones that really exist, so a stale link never inflates the figure
    return sum(1 for d in found if os.path.exists(os.path.join(ROOT, d, "index.html")))


def quizzes():
    top = [d for d in dirs("*-quiz") if os.path.basename(d) != "anatomy-quiz"]
    return len(top) + len(dirs("anatomy-quiz/*"))


def main():
    counts = {
        "conditions": conditions(),
        "medicines": len(dirs("medicines/*")),
        "bloodtests": len(dirs("blood-tests/*")),
        "quizzes": quizzes(),
        "deepdives": len(dirs("deep-dives/*")),
        "tools": len(dirs("tools/*")),
        "printables": len(dirs("printables/*")),
        "signs": len(dirs("signs/*")),
    }
    for k, v in counts.items():
        if v < 1:
            raise SystemExit("counts.py: %s came out as %d -- refusing to write a zero" % (k, v))

    s = io.open(GAMES, encoding="utf-8").read()
    block = BEGIN + "\n  window.MW_COUNTS = " + json.dumps(counts, sort_keys=True) + ";\n  " + END
    if BEGIN in s and END in s:
        s = re.sub(re.escape(BEGIN) + r".*?" + re.escape(END), lambda _: block, s, flags=re.S)
    else:
        raise SystemExit("counts.py: COUNTS markers missing from assets/games.js")
    io.open(GAMES, "w", encoding="utf-8").write(s)
    print("counts:", json.dumps(counts, sort_keys=True))


if __name__ == "__main__":
    main()
