#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate Fittula puzzles: a filled grid, no clues. The player gets the word bank and works
out where each word goes.

22 Dec 2026 (owner): the puzzle file holds only the solved grid. Everything else -- the slots,
the bank, the blanks -- the page derives from it, so there is nothing to keep in step.

  python3 _scripts/fittula_gen.py 2027-02 [first_number]
"""
import io, json, os, random, sys, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gridgen import load, index, fill, slots, allowed

MED = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "morphemia", "medical-words.txt")


def medical():
    """The clinical vocabulary Morphemia already ships. Seeded into every grid so a medical
    fill-in actually contains medicine rather than whatever the dictionary happened to fit."""
    if not os.path.isfile(MED):
        return []
    return sorted({w.upper() for w in io.open(MED, encoding="utf-8").read().split()
                   if w.isalpha() and 3 <= len(w) <= 7 and allowed(w)})

DIFF = ['Genius', 'Easy', 'Easy', 'Medium', 'Medium', 'Hard', 'Hard']

# Patterns are chosen so every run is 3 or more: a two-letter fragment is not a word and the
# player would be left staring at it. Easier grids have fewer, shorter words.
# Timed before choosing: a 6x6 with only two blocks fills about one try in six and takes 45
# seconds, so it is not used. A 6x6 with a heavier block pattern fills every time in about a
# second, and gives the harder days their longer words.
PATS = {
 'Easy':   [["#...#", ".....", ".....", ".....", "#...#"],
            ["#....", ".....", ".....", ".....", "....#"]],
 'Medium': [["#....", ".....", ".....", ".....", "....#"],
            ["....#", ".....", ".....", ".....", "#...."]],
 'Hard':   [["##....", "#.....", "......", "......", ".....#", "....##"],
            ["....##", ".....#", "......", "......", "#.....", "##...."]],
 'Genius': [["##....", "#.....", "......", "......", ".....#", "....##"]],
}
VOW = set("AEIOUY")


def runs_ok(pat):
    """Every run of open cells must be 3 or more. A two-letter fragment is not a word, belongs
    to no slot, and leaves the player staring at a square they can only reach sideways."""
    n = len(pat)
    for line in list(pat) + ["".join(pat[r][c] for r in range(n)) for c in range(len(pat[0]))]:
        for part in line.split("#"):
            if 0 < len(part) < 3:
                return False
    return True


def clean(rows):
    return all(allowed("".join(rows[r][c] for r, c in cells)) for kind, cells in slots(rows))


def wordy(rows):
    """Reject a grid with a vowel-less run: it reads as a typo, not a word."""
    for kind, cells in slots(rows):
        w = "".join(rows[r][c] for r, c in cells)
        if not (set(w) & VOW):
            return False
    return True


def bank(rows):
    return sorted({"".join(rows[r][c] for r, c in cells) for kind, cells in slots(rows)})


def month(ym, first, seed=0):
    W = load()
    med = medical()
    for w in med:                      # make sure the seeds are fillable at all
        W.setdefault(len(w), [])
        if w not in W[len(w)]:
            W[len(w)].append(w)
    for k in W:
        W[k] = sorted(set(W[k]))
    IDX = index(W)
    y, m = int(ym[:4]), int(ym[5:7])
    d = datetime.date(y, m, 1)
    medset = set(med)
    out, n, rng = [], first, random.Random(hash(ym) & 0xffff ^ seed)
    seen = set()
    while d.month == m:
        diff = DIFF[(d.weekday() + 1) % 7]
        g = None
        for attempt in range(60):
            pat = rng.choice(PATS[diff])
            assert runs_ok(pat), ("pattern leaves a run under 3", pat)
            # Seeding alone loses: the filler picks the most constrained slot first and a
            # medical word rarely wins there. So pre-place two of them into chosen slots and
            # let the filler work around them. That is what puts medicine in the grid.
            want = (3 if len(pat) > 5 else 2) if attempt < 20 else (2 if attempt < 40 else 1)
            grid = [list(r) for r in pat]
            sl = sorted(slots(pat), key=lambda x: -len(x[1]))
            rng.shuffle(sl)
            placed = 0
            for kind, cells in sl:
                if placed >= want:
                    break
                pool = [w for w in med if len(w) == len(cells)]
                if not pool:
                    continue
                w = rng.choice(pool)
                if any(grid[r][c] not in (".", ch) for (r, c), ch in zip(cells, w)):
                    continue
                for (r, c), ch in zip(cells, w):
                    grid[r][c] = ch
                placed += 1
            g = fill(["".join(r) for r in grid], W, rng=rng, idx=IDX, tries=120000)
            # A "medical fill-in" with one clinical word in it is not one. Insist on two,
            # and only drop to one if sixty attempts cannot manage it.
            need = 2 if attempt < 45 else 1
            if g and wordy(g) and clean(g) and tuple(g) not in seen \
               and sum(1 for w in bank(g) if w in medset) >= need:
                break
            g = None
        if not g:
            print("  %s: could not fill a %s grid" % (d, diff), file=sys.stderr)
            return None
        seen.add(tuple(g))
        bk = bank(g)
        nmed = sum(1 for w in bk if w in medset)
        out.append({"date": d.isoformat(), "number": n, "difficulty": diff,
                    "rows": g, "words": len(bk), "med": nmed})
        n += 1
        d += datetime.timedelta(days=1)
    return out


if __name__ == "__main__":
    ym = sys.argv[1]
    first = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    pz = month(ym, first)
    if not pz:
        sys.exit(1)
    os.makedirs("fittula/puzzles", exist_ok=True)
    p = "fittula/puzzles/%s.json" % ym
    io.open(p, "w", encoding="utf-8").write(json.dumps(pz, ensure_ascii=False, indent=1))
    import collections
    print("%s: %d puzzles, #%d-%d, %s" % (p, len(pz), pz[0]["number"], pz[-1]["number"],
          dict(collections.Counter(x["difficulty"] for x in pz))))
    print("  example", pz[0]["date"], pz[0]["rows"], bank(pz[0]["rows"]))
