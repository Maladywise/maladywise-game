#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fill a 5x5 (or 7x7) crossword pattern so every across and down run is a real word.

22 Dec 2026 (owner): written for the themed Gridectomy week and reused by Fittula. Hand-filling
a grid where both directions have to work is where mistakes creep in, so the machine does it.

Seed words are tried first in each slot, so a themed week can insist on the words it wants and
let the filler find the rest. Returns None rather than a half-grid if the pattern cannot be filled.
"""
import io, os, random, sys, collections

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# Nothing in the repo carries three-letter words, and a 5x5 with blocks needs them.
W3 = """ace ach add ade aft age ago aid ail aim air ale all amp and ant any ape apt arc are arm art ash ask asp ate awe axe aye
bad bag ban bar bat bay bed bee beg bet bib bid big bin bit boa bob bog bone bow box boy bra bud bug bum bun bus but buy bye
cab cad cam can cap car cat caw cob cod cog con cop cot cow coy cry cub cue cup cur cut
dab dad dam day den dew did die dig dim din dip doe dog don dot dry dub dud due dug duo dye
ear eat ebb eel egg ego eke elf elk elm emu end eon era err eve ewe eye
fad fan far fat fax fed fee fen few fib fig fin fir fit fix flu fly foe fog for fox fry fun fur
gag gap gas gel gem get gig gin gnu goa god goo got gum gun gut guy gym
had hag ham has hat hay hem hen her hew hex hey hid him hip his hit hob hoe hog hop hot how hub hue hug hum hut
ice icy ilk ill imp ink inn ion ire irk its ivy
jab jam jar jaw jay jet jib jig job jog jot joy jug jut
keg key kid kin kit
lab lac lad lag lap law lax lay led leg let lid lie lip lit lob log lop lot low lug lye
mad man map mar mat maw may men mew mid mix mob mop mow mud mug mum
nab nag nap nay net new nib nil nip nit nod nor not now nub nun nut
oak oar oat odd ode off oft oil old one opt orb ore our out owe owl own
pad pal pan par pat paw pay pea peg pen per pet pew pie pig pin pip pit ply pod pop pot pry pub pug pun pup pus put
rag raj ram ran rap rat raw ray red rib rid rig rim rip rob rod roe rot row rub rue rug rum run rut rye
sac sad sag sap sat saw say sea sen set sew she shy sic sin sip sir sit six ski sky sly sob sod son sop sow soy spa spy sty sub sue sum sun sup
tab tag tan tap tar tax tea ted tee ten the thy tic tie tin tip toe tog ton too top tot tow toy try tub tug tun two
ugh urn use
van vat vet vex via vie vim vow
wad wag wan war was wax way web wed wee wet who why wig win wit woe wok won woo wry
yak yam yap yaw yen yes yet yew yip you
zap zip zoo""".split()



# 22 Dec 2026 (owner): a generated grid pulls straight from a dictionary, and the first run put
# INCEST in a puzzle for a medical education site. Anything a parent, student or patient should
# not meet in a coffee-break puzzle is excluded here. This list is not exhaustive and never will
# be: anything generated is still eyeballed before it ships. Clinical terms are fine -- the point
# is tone, not squeamishness.
BLOCK = set("""
incest rape raped rapes rapist molest molested molester nonce paedo pedo
whore whores slut sluts tart tarts hooker hookers pimp pimps
semen sperm orgasm orgasms erotic porn porno nude nudes naked arouse aroused
suicide suicides hang hanged hanging noose gallows
nazi nazis hitler gestapo slave slaves slavery lynch lynched
kill killed killer killing murder murders murdered slay slain stab stabbed
shit shat crap piss pissed fuck fucks damn damned hell bugger wanker tosser
bitch bitches bastard bastards idiot idiots moron morons cretin cretins
spastic spaz lunatic lunatics insane madman nutter nutters retard
drunk drunks junkie junkies addict addicts
weenie weenies wench wenches harlot harlots
fart farts turd turds snot bogey bogeys arse arses bum bums
corpse corpses dead death dying die died dies coffin morgue
""".split())


def allowed(w):
    return w.lower() not in BLOCK

def load():
    by = collections.defaultdict(set)
    for w in W3:
        if allowed(w):
            by[3].add(w.upper())
    for p in ("suturix/words.txt",):
        f = os.path.join(ROOT, p)
        if not os.path.isfile(f):
            continue
        for line in io.open(f, encoding="utf-8"):
            w = line.strip().upper()
            if w.isalpha() and 3 <= len(w) <= 13 and allowed(w):
                by[len(w)].add(w)
    return {k: sorted(v) for k, v in by.items()}


def slots(rows):
    """Every across and down run of 3 or more, as (cells, length)."""
    n, out = len(rows), []
    for r in range(n):
        c = 0
        while c < n:
            if rows[r][c] == "#":
                c += 1; continue
            s = c
            while c < n and rows[r][c] != "#":
                c += 1
            if c - s >= 3:
                out.append(("a", [(r, x) for x in range(s, c)]))
    for c in range(n):
        r = 0
        while r < n:
            if rows[r][c] == "#":
                r += 1; continue
            s = r
            while r < n and rows[r][c] != "#":
                r += 1
            if r - s >= 3:
                out.append(("d", [(x, c) for x in range(s, r)]))
    return out


def index(words):
    """length -> list, plus (length, pos, char) -> set of indices, so a slot narrows fast."""
    idx = {}
    for n, lst in words.items():
        by = {}
        for i, w in enumerate(lst):
            for pos, ch in enumerate(w):
                by.setdefault((pos, ch), set()).add(i)
        idx[n] = by
    return idx


def fill(pattern, words, seeds=(), tries=200000, rng=None, idx=None):
    """pattern: list of strings, '#' block and '.' blank. Returns filled rows, or None.

    Picks the most constrained slot each step and narrows candidates by set intersection on the
    letters already placed, which is what makes this finish in well under a second rather than
    grinding through thousands of words per slot.
    """
    rng = rng or random.Random(7)
    idx = idx or index(words)
    grid = [list(row) for row in pattern]
    sl = slots(pattern)
    seedset = [w.upper() for w in seeds]
    budget = [tries]
    done = [False] * len(sl)
    wordset = {n: set(lst) for n, lst in words.items()}

    def read(cells):
        return "".join(grid[r][c] for r, c in cells)

    def cands(cells):
        n = len(cells)
        pool, by = words.get(n, []), idx.get(n, {})
        if not pool:
            return []
        known = [(i, grid[r][c]) for i, (r, c) in enumerate(cells) if grid[r][c] != "."]
        if not known:
            ids = range(len(pool))
        else:
            sets = [by.get((i, ch)) for i, ch in known]
            if any(s is None for s in sets):
                return []
            sets.sort(key=len)
            ids = set(sets[0])
            for s in sets[1:]:
                ids &= s
                if not ids:
                    return []
        out = [pool[i] for i in ids]
        rng.shuffle(out)
        seeded = [w for w in seedset if len(w) == n and w in out]
        return seeded + [w for w in out if w not in seeded]

    def go():
        if budget[0] <= 0:
            return False
        best, bestc = -1, None
        for i, (kind, cells) in enumerate(sl):
            if done[i]:
                continue
            w = read(cells)
            if "." not in w:
                # A slot finished by its crossings still has to be a real word, or the search
                # happily "succeeds" on a grid that final validation then throws away.
                if w not in wordset.get(len(w), ()):
                    return False
                done[i] = True
                continue
            c = cands(cells)
            if not c:
                return False
            if bestc is None or len(c) < len(bestc):
                best, bestc = i, c
                if len(c) == 1:
                    break
        if bestc is None:
            return True
        kind, cells = sl[best]
        for w in bestc[:120]:
            budget[0] -= 1
            if budget[0] <= 0:
                return False
            old = [grid[r][c] for r, c in cells]
            for (r, c), ch in zip(cells, w):
                grid[r][c] = ch
            mark = done[:]
            done[best] = True
            if go():
                return True
            for (r, c), ch in zip(cells, old):
                grid[r][c] = ch
            done[:] = mark
        return False

    if not go():
        return None
    rows = ["".join(r) for r in grid]
    for kind, cells in slots(pattern):
        w = "".join(rows[r][c] for r, c in cells)
        if w not in wordset.get(len(w), ()):
            return None
    return rows


if __name__ == "__main__":
    W = load()
    print("words loaded:", {k: len(v) for k, v in sorted(W.items())})
    pat = ["#....", ".....", ".....", ".....", "....#"]
    g = fill(pat, W, seeds=["FEVER", "CORAL"], rng=random.Random(3))
    print(g)
