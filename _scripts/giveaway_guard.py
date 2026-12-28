#!/usr/bin/env python3
"""Count answers that give themselves away by being far longer than every distractor.

WHY (29 Dec 2026, owner): STYLE.md has said since 26 Nov 2026 that the right answer must not be
the longest or most detailed option. An audit found 847 quiz questions breaking it, some with the
answer 68 characters longer than every wrong option -- a player can score without reading the
question. Fixing them all is weeks of judgement work, so this is a RATCHET: site_check records the
count and fails if it ever rises. The number can only go down.

    python3 _scripts/giveaway_guard.py            report the count and the worst offenders
    python3 _scripts/giveaway_guard.py --record   re-record the baseline after fixing some

A question counts as a giveaway when the answer has at least two more WORDS than every wrong
option, or is at least 15 CHARACTERS longer than all of them. Small differences are not a tell,
especially between one-word anatomical terms, so they are left out.
"""
import glob
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASELINE = os.path.join(ROOT, "data", "quizbank", "_giveaway.json")


def is_giveaway(a, w):
    """True when the answer stands out by length enough to be guessable without the question."""
    if not isinstance(a, str) or not w or not all(isinstance(x, str) and x for x in w):
        return False
    if len(a.split()) - max(len(x.split()) for x in w) >= 2:
        return True
    return len(a) - max(len(x) for x in w) >= 15


def _mc(node):
    """Yield (answer, wrongs) from a {"options": [...], "answer": <index>} block."""
    opts, ans = node.get("options"), node.get("answer")
    if not isinstance(opts, list) or not isinstance(ans, int) or not 0 <= ans < len(opts):
        return
    a = opts[ans]
    w = [o for i, o in enumerate(opts) if i != ans]
    if len(w) >= 2:
        yield a, w


def walk(node, out):
    if isinstance(node, dict):
        for a, w in _mc(node):
            out.append((a, w))
        if isinstance(node.get("w"), list) and isinstance(node.get("a"), str):
            out.append((node["a"], node["w"]))
        for v in node.values():
            walk(v, out)
    elif isinstance(node, list):
        for v in node:
            walk(v, out)


def scan():
    """(total questions, list of (source, answer)) for everything that breaks the rule."""
    files = sorted(glob.glob(os.path.join(ROOT, "data", "quizbank", "*.json")))
    files += sorted(glob.glob(os.path.join(ROOT, "unspecialist", "data", "*.json")))
    total, hits = 0, []
    for f in files:
        base = os.path.basename(f)
        if base.startswith("_"):
            continue
        try:
            d = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        pairs = []
        walk(d, pairs)
        for a, w in pairs:
            if not isinstance(a, str) or not all(isinstance(x, str) for x in w):
                continue
            total += 1
            if is_giveaway(a, w):
                hits.append((base[:-5], a))
    return total, hits


def load_baseline():
    try:
        return json.load(open(BASELINE, encoding="utf-8")).get("max")
    except Exception:
        return None


def main(argv):
    total, hits = scan()
    n = len(hits)
    if "--record" in argv:
        os.makedirs(os.path.dirname(BASELINE), exist_ok=True)
        json.dump({"_about": "Ratchet for STYLE.md's option rule: the right answer must not be the "
                             "longest or most detailed. site_check fails if this count rises. "
                             "Re-record with _scripts/giveaway_guard.py --record after fixing some.",
                   "max": n}, open(BASELINE, "w", encoding="utf-8"), indent=1)
        print("recorded baseline: %d giveaways out of %d questions" % (n, total))
        return 0
    base = load_baseline()
    print("%d of %d questions give the answer away by length%s"
          % (n, total, "" if base is None else " (baseline %d)" % base))
    worst = sorted(hits, key=lambda h: -len(h[1]))[:10]
    for src, a in worst:
        print("   %-24s %s" % (src, a[:70]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
