#!/usr/bin/env python3
"""Pack a Suturix board: lay a themed word set into the grid so every letter belongs to exactly one word.

Written 29 Dec 2026, because Suturix is a live counted daily and its puzzles ran out on 31 Dec. Boards had
been laid out by hand, which is why only six weeks ever existed at a time.

A board is rows x cols of letters. Each word is a self-avoiding path of adjacent cells (8-way, as adj() in
suturix.js); together the words cover every cell exactly once. The spangram must touch two opposite sides.

pack(words, spangram, rows, cols, seed) -> (rows_of_letters, [{"w":..., "p":[[r,c],...]}, ...]) or None.
The letters of spangram + words must total rows*cols exactly, or there is nothing to pack.
"""
import random, sys

NB = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]


def _neighbours(r, c, R, C):
    for dr, dc in NB:
        a, b = r + dr, c + dc
        if 0 <= a < R and 0 <= b < C:
            yield a, b


def _reachable_ok(filled, R, C, need):
    """No empty region smaller than the shortest word still to place: those can never be filled."""
    seen = set()
    smallest = min(need) if need else 0
    for r in range(R):
        for c in range(C):
            if filled[r][c] or (r, c) in seen:
                continue
            stack, size = [(r, c)], 0
            seen.add((r, c))
            while stack:
                x, y = stack.pop(); size += 1
                for a, b in _neighbours(x, y, R, C):
                    if not filled[a][b] and (a, b) not in seen:
                        seen.add((a, b)); stack.append((a, b))
            if size < smallest:
                return False
    return True


def _paths_from(word, start, filled, R, C, rng, cap):
    """Every self-avoiding path spelling `word` from `start`, capped so one word cannot eat the search.

    The path is kept as a list, not a set: a set loses the order, which silently produced boards whose
    letters were all in the right places but whose paths jumped about the grid.
    """
    out = []
    if filled[start[0]][start[1]]:
        return out

    def walk(i, r, c, path, used):
        if len(out) >= cap:
            return
        if i == len(word):
            out.append(list(path)); return
        nbs = list(_neighbours(r, c, R, C)); rng.shuffle(nbs)
        for a, b in nbs:
            if filled[a][b] or (a, b) in used:
                continue
            path.append((a, b)); used.add((a, b))
            walk(i + 1, a, b, path, used)
            path.pop(); used.discard((a, b))

    walk(1, start[0], start[1], [start], {start})
    return out


def _touches_two_sides(path, R, C):
    sides = set()
    for r, c in path:
        if r == 0: sides.add("T")
        if r == R - 1: sides.add("B")
        if c == 0: sides.add("L")
        if c == C - 1: sides.add("R")
    return ("T" in sides and "B" in sides) or ("L" in sides and "R" in sides)


def pack(words, spangram, R=8, C=6, seed=0, tries=4000):
    """words: the non-spangram theme words. Returns (rows, placed) or None."""
    total = len(spangram) + sum(len(w) for w in words)
    if total != R * C:
        raise ValueError("letters total %d, need %d" % (total, R * C))
    rng = random.Random(seed)
    order = sorted(words, key=len, reverse=True)

    for _ in range(tries):
        grid = [[None] * C for _ in range(R)]
        filled = [[False] * C for _ in range(R)]
        placed = []

        # the spangram first: it is the only word with a shape constraint
        starts = [(r, c) for r in range(R) for c in range(C)]
        rng.shuffle(starts)
        span_path = None
        for st in starts:
            for p in _paths_from(spangram, st, filled, R, C, rng, 60):
                if _touches_two_sides(p, R, C):
                    span_path = p; break
            if span_path:
                break
        if not span_path:
            continue
        for (r, c), ch in zip(span_path, spangram):
            grid[r][c] = ch; filled[r][c] = True
        placed.append({"w": spangram, "p": [[r, c] for r, c in span_path]})

        def place(idx):
            if idx == len(order):
                return True
            remaining = [len(w) for w in order[idx:]]
            if not _reachable_ok(filled, R, C, remaining):
                return False
            # always start from the first empty cell, so the board fills without stranding holes
            first = next(((r, c) for r in range(R) for c in range(C) if not filled[r][c]), None)
            if first is None:
                return False
            # any remaining word may take that cell; try them in a shuffled order
            cand = list(range(idx, len(order))); rng.shuffle(cand)
            for j in cand:
                w = order[j]
                for p in _paths_from(w, first, filled, R, C, rng, 40):
                    for (r, c), ch in zip(p, w):
                        grid[r][c] = ch; filled[r][c] = True
                    order[idx], order[j] = order[j], order[idx]
                    placed.append({"w": w, "p": [[r, c] for r, c in p]})
                    if place(idx + 1):
                        return True
                    placed.pop()
                    order[idx], order[j] = order[j], order[idx]
                    for r, c in p:
                        grid[r][c] = None; filled[r][c] = False
            return False

        if place(0):
            return ["".join(row) for row in grid], placed
    return None


def verify(rows, placed, spangram):
    """Same rules the game relies on: full cover, no overlap, adjacency, spangram across the board."""
    R, C = len(rows), len(rows[0])
    seen = {}
    for item in placed:
        p = [tuple(x) for x in item["p"]]
        if len(p) != len(item["w"]):
            return "path length != word length: " + item["w"]
        for i, (r, c) in enumerate(p):
            if not (0 <= r < R and 0 <= c < C):
                return "off grid: " + item["w"]
            if (r, c) in seen:
                return "cell reused by %s and %s" % (seen[(r, c)], item["w"])
            seen[(r, c)] = item["w"]
            if rows[r][c] != item["w"][i]:
                return "letter mismatch in " + item["w"]
            if i and max(abs(r - p[i - 1][0]), abs(c - p[i - 1][1])) != 1:
                return "not adjacent in " + item["w"]
    if len(seen) != R * C:
        return "grid not covered: %d of %d" % (len(seen), R * C)
    sp = [tuple(x) for x in next(i for i in placed if i["w"] == spangram)["p"]]
    if not _touches_two_sides(sp, R, C):
        return "spangram does not touch two opposite sides"
    return None


if __name__ == "__main__":
    # smoke test on a real past board's word set
    import io, json
    d = json.load(io.open("suturix/puzzles/2026-12.json", encoding="utf-8"))
    x = d[-1]
    ws = [w["w"] for w in x["words"] if w["w"] != x["spangram"]]
    got = pack(ws, x["spangram"], len(x["rows"]), len(x["rows"][0]), seed=1)
    print("repacked", x["clue"], ":", "ok" if got else "FAILED")
    if got:
        print("\n".join(got[0]))
        print("verify:", verify(got[0], got[1], x["spangram"]) or "clean")
