#!/usr/bin/env python3
"""Find quiz questions a player can answer without knowing anything.

13 Dec 2026 (owner, from playing the fatty liver quiz): some questions gave themselves away --
three "no" options and one "yes", a throwaway distractor nobody would pick, or one answer visibly
longer and more specific than the rest. A good distractor is something a reasonable person could
believe, from the same category as the answer, and about the same length.

Checks both the questions written into each quiz page and the shared banks in data/quizbank/.

Run: python3 _scripts/quiz_check.py [--limit 20] [--only answer-longest]
"""
import collections
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NEG = re.compile(r"^(no\b|none\b|never\b|not\b|nothing\b|only\b|doesn.t\b|don.t\b|can.t\b)", re.I)
ABSURD = re.compile(r"(doesn.t help|does nothing|no treatment|nothing at all|never happens|always fatal|"
                    r"needs no treatment|100%, always)", re.I)


def strip(t):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", t or "")).strip()


def page_questions(path):
    t = open(path, encoding="utf-8", errors="ignore").read()
    for q in re.findall(r'<li class="qk-q".*?(?=<li class="qk-q"|$)', t, re.S):
        st = re.search(r'<h3 class="qk-p">(.*?)</h3>', q, re.S)
        ai = re.search(r'data-a="(\d+)"', q)
        ol = re.search(r'<ol class="qk-opts"[^>]*>(.*?)</ol>', q, re.S)
        if not (st and ai and ol):
            continue
        opts = [strip(x) for x in re.findall(r"<li>(.*?)</li>", ol.group(1), re.S)]
        yield strip(st.group(1)), opts, int(ai.group(1))


def faults(stem, opts, ai):
    """Which giveaways this question has. Each is a reason a player could guess it blind."""
    out = []
    if ai >= len(opts) or len(opts) < 3:
        return out
    ans, others = opts[ai], [o for j, o in enumerate(opts) if j != ai]
    neg_ans, neg_others = bool(NEG.match(ans)), [bool(NEG.match(o)) for o in others]
    if not neg_ans and all(neg_others):
        out.append(("only-affirmative", ans))
    if neg_ans and not any(neg_others):
        out.append(("only-negative", ans))
    if len(ans) > 1.6 * max(len(o) for o in others) and len(ans) > 28:
        out.append(("answer-longest", ans))
    for o in others:
        if ABSURD.search(o):
            out.append(("absurd-distractor", o))
            break
    return out


def main():
    limit = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else 12
    only = sys.argv[sys.argv.index("--only") + 1] if "--only" in sys.argv else None
    counts, examples, total = collections.Counter(), collections.defaultdict(list), 0

    def take(src, stem, opts, ai):
        nonlocal total
        total += 1
        for kind, text in faults(stem, opts, ai):
            counts[kind] += 1
            examples[kind].append((src, stem, text))

    for d in sorted(glob.glob(os.path.join(ROOT, "*-quiz"))):
        name = os.path.basename(d)
        for stem, opts, ai in page_questions(os.path.join(d, "index.html")):
            take(name, stem, opts, ai)
    for f in sorted(glob.glob(os.path.join(ROOT, "data", "quizbank", "*.json"))):
        b = json.load(open(f, encoding="utf-8"))
        name = os.path.basename(f)[:-5] + " (bank)"
        for q in b.get("extra", []):
            take(name, q.get("q", ""), [q.get("a", "")] + list(q.get("w", [])), 0)

    print("%d questions checked" % total)
    for kind, n in counts.most_common():
        print("  %-20s %d" % (kind, n))
    for kind in counts:
        if only and kind != only:
            continue
        print("\n%s:" % kind)
        for src, stem, text in examples[kind][:limit]:
            print("  %s" % src)
            print("    %s" % stem[:88])
            print("    -> %s" % text[:88])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
