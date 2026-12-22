#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cryptoplexy mini: a weekly 5x5 cryptic, ten clues, every clue machine-checked.

22 Dec 2026 (owner). The 13x13 needed 28 clues a week, sixteen of them 6-8 letters, and there
is no sound way to source those at that rate: hand-drafting produced clues whose fodder was not
even a word. A smaller grid was the answer, and 5x5 is the size that actually works. A 9x9 does
not: every line of nine must split as 4+block+4 or 3+block+5, which puts exactly one block in
each row and each column, and those blocks can only sit in columns 3-5. Nine blocks in three
columns is a contradiction, so no 9x9 with short entries exists at all.

5x5 gives ten entries of four and five letters, which is exactly where the verifiable wordplay
is: answers that are anagrams of a real word, or hidden across a word break, and that we already
have a plain definition for from the Gridectomy clue bank.

WHAT THIS ESTABLISHED, so nobody repeats it:

  * A 9x9 with entries of 3-5 letters does not exist. Every line of nine must split as 4+block+4
    or 3+block+5, which puts exactly one block in each row and each column, and those blocks can
    only sit in columns 3-5. Nine blocks in three columns is a contradiction. 7x7 and 11x11 fail
    the same way. 5x5 is the only small grid that works.
  * At 5x5 the ten entries all have to come from the words we can clue soundly, which is 2557
    four and five letter words with a real-word anagram partner. Grids do build from that, and
    each needs about eight short definitions written by hand -- very manageable.
  * But requiring even three medical answers in the same grid collapses it: 3000 attempts found
    none. Two medical answers found five grids in 3000. So a 5x5 Cryptoplexy would be a cryptic
    with a couple of medical answers in it, not a medical cryptic, which is a different game.
  * Auto-written hidden-word clues read as gibberish ("Aardvarks hind partly front of the tibia")
    because the generator picks whichever two words happen to contain the answer. Only anagram
    clues survive machine composition.

So this is a working generator for a general mini cryptic, not a medical one. Left here because
the pieces are sound and reusable, not because the format was adopted.

  python3 _scripts/cry_mini.py 20     # 20 weeks from the first free Saturday
"""
import io, json, os, re, sys, random, datetime, collections

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gridgen import load, index, fill, slots, allowed

ROOT = os.path.dirname(HERE)
PAT = ["#....", ".....", ".....", ".....", "....#"]
ANAG_SIG = ["confused", "shaken", "rearranged", "badly", "in a mess", "broken", "operated on",
            "dislocated", "out of order", "treated", "upset", "reworked"]
HIDDEN_SIG = ["hiding", "concealing", "holding", "partly", "some of"]


def defs():
    """Plain definitions harvested from the Gridectomy clue bank: answer -> clue text."""
    out = {}
    for f in sorted(os.listdir(os.path.join(ROOT, "gridectomy", "puzzles"))):
        if not f.endswith(".json"):
            continue
        for x in json.load(io.open(os.path.join(ROOT, "gridectomy", "puzzles", f), encoding="utf-8")):
            rows = x.get("rows") or []
            for k in ("across", "down"):
                for e in x.get(k, []):
                    if "clue" not in e:
                        continue
                    r, c, n = e["r"], e["c"], e["len"]
                    try:
                        w = "".join(rows[r][c + i] if k == "across" else rows[r + i][c] for i in range(n))
                    except IndexError:
                        continue
                    cl = e["clue"].strip()
                    # fill-in-the-blank clues read as nonsense inside a cryptic
                    if not w.isalpha() or "_" in cl or len(cl) < 8:
                        continue
                    out.setdefault(w.upper(), cl)
    # Acrostasis clues are plain definitions too, and there are a couple of hundred of them.
    # The definition bank is what limits how many answers can be clued at all, so use every source.
    ad = os.path.join(ROOT, "acrostasis", "puzzles")
    if os.path.isdir(ad):
        for f in sorted(os.listdir(ad)):
            if not f.endswith(".json"):
                continue
            for x in json.load(io.open(os.path.join(ad, f), encoding="utf-8")):
                for row in x.get("rows", []):
                    a, cl = row.get("a", ""), row.get("clue", "").strip()
                    if a.isalpha() and "_" not in cl and len(cl) >= 8:
                        out.setdefault(a.upper(), cl)
    return out


def pools(W, D):
    allw = set()
    for n, lst in W.items():
        allw |= set(lst)
    by = collections.defaultdict(set)
    for w in allw:
        by["".join(sorted(w))].add(w)
    anag = collections.defaultdict(list)
    for k, ws in by.items():
        for a in ws:
            if len(a) < 4 or a not in D:
                continue
            for b in ws:
                if b != a:
                    anag[a].append(b)
    hid = {}
    pool = sorted(allw)
    starts = collections.defaultdict(list)
    ends = collections.defaultdict(list)
    for w in pool:
        for i in range(1, min(len(w), 7)):
            starts[w[:i]].append(w)
            ends[w[-i:]].append(w)
    for a in sorted(D):
        if len(a) < 4:
            continue
        for sp in range(1, len(a)):
            head, tail = a[:sp], a[sp:]
            w1 = [w for w in ends.get(head, []) if len(w) > len(head)]
            w2 = [w for w in starts.get(tail, []) if len(w) > len(tail)]
            if w1 and w2:
                hid[a] = (w1[0], w2[0])
                break
    return anag, hid


# 22 Dec 2026: hidden-word clues are generated anagram-style from whatever two words happen to
# contain the answer, and the surfaces came out as "Aardvarks hind partly front of the tibia" --
# gibberish. A hidden clue has to read as a plausible phrase, and that is a judgement a generator
# cannot make. Anagrams read fine ("Cars badly, mark left by healing"), so the generator writes
# only those; hidden clues can be added by hand later.
def clue_for(ans, anag, hid, D, rng):
    d = D[ans]
    d = d[0].lower() + d[1:] if not d[:2].isupper() else d
    if ans in anag:
        fod = rng.choice(anag[ans])
        return ("%s %s, %s" % (fod.capitalize(), rng.choice(ANAG_SIG), d), "anag", fod)
    return None


def check(ans, dev, fod, words):
    if dev == "anag":
        f = "".join(ch for ch in fod.upper() if ch.isalpha())
        if sorted(f) != sorted(ans):
            return "fodder letters wrong"
        for part in fod.upper().split():
            if len(part) > 1 and part not in words:
                return "fodder %r is not a word" % part
    elif dev == "hidden":
        f = "".join(ch for ch in fod.upper() if ch.isalpha())
        if ans not in f:
            return "not hidden"
        if any(ans in p for p in fod.upper().split()):
            return "sits inside one word"
    return None


def build(weeks, first_num, first_sat, seed=0):
    W = load()
    D = defs()
    words = set()
    for n, lst in W.items():
        words |= set(lst)
    anag, hid = pools(W, D)
    cluable = set(anag)
    med = set(w.upper() for w in io.open(os.path.join(ROOT, "morphemia", "medical-words.txt"), encoding="utf-8").read().split() if w.isalpha() and allowed(w))
    # the filler prefers answers we can actually clue
    WC = {n: [w for w in lst if w in cluable] or lst for n, lst in W.items()}
    idx = index(WC)
    out, rng, seen = [], random.Random(seed or 11), set()
    d = first_sat
    for i in range(weeks):
        got = None
        for attempt in range(400):
            g = fill(PAT, WC, rng=rng, idx=idx, tries=60000)
            if not g:
                continue
            ws = ["".join(g[r][c] for r, c in cells) for k, cells in slots(g)]
            if tuple(g) in seen or any(w not in cluable for w in ws):
                continue
            # 22 Dec 2026: the filler happily returns a symmetric word square, where every down
            # entry is the same word as the across entry above it. Half the clues are then
            # duplicates and the puzzle solves itself. Reject anything equal to its transpose,
            # and any grid that repeats an answer.
            if [ "".join(col) for col in zip(*g) ] == list(g):
                continue
            if len(set(ws)) != len(ws):
                continue
            if sum(1 for w in ws if w in med) < 2:
                continue
            cl, bad = [], False
            for kind, cells in slots(g):
                w = "".join(g[r][c] for r, c in cells)
                made = clue_for(w, anag, hid, D, rng)
                if not made:
                    bad = True; break
                text, dev, fod = made
                err = check(w, dev, fod, words)
                if err:
                    bad = True; break
                cl.append({"dir": kind, "r": cells[0][0], "c": cells[0][1], "len": len(cells),
                           "answer": w, "clue": text, "device": dev, "fodder": fod})
            if bad:
                continue
            got = (g, cl, ws); break
        if not got:
            print("  week %s: could not build a mini" % d, file=sys.stderr)
            return None
        g, cl, ws = got
        seen.add(tuple(g))
        out.append({"date": d.isoformat(), "number": first_num + i, "rows": g, "entries": cl,
                    "med": sum(1 for w in ws if w in med)})
        d += datetime.timedelta(days=7)
    return out


if __name__ == "__main__":
    weeks = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    pz = build(weeks, 11, datetime.date(2027, 1, 2))
    if not pz:
        sys.exit(1)
    print("built %d minis, #%d-%d, %s to %s" % (len(pz), pz[0]["number"], pz[-1]["number"], pz[0]["date"], pz[-1]["date"]))
    print("medical entries per grid: min %d, mean %.1f" % (min(x["med"] for x in pz), sum(x["med"] for x in pz) / len(pz)))
    x = pz[0]
    for r in x["rows"]:
        print("   ", r)
    for e in x["entries"]:
        print("   %s %d,%d (%d) %-6s %s" % (e["dir"], e["r"], e["c"], e["len"], e["answer"], e["clue"]))
