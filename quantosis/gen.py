"""Write Quantosis monthly puzzle files.

One question a day. Rotates categories day to day and keeps a question from coming back for as
long as the bank allows.

  python3 quantosis/gen.py 2026-12-27 2027-01-31
"""
import json, io, os, sys, hashlib, random
from collections import defaultdict
from datetime import date, timedelta

ROOT = os.path.dirname(os.path.abspath(__file__))
N = 1

def load():
    return json.load(io.open(os.path.join(ROOT, 'questions.json'), encoding='utf-8'))['questions']

def seeded(s):
    return random.Random(int(hashlib.sha256(s.encode()).hexdigest()[:12], 16))

def main(a, b):
    q = load()
    by = defaultdict(list)
    for k, v in sorted(q.items()):
        by[v['cat']].append(k)
    cats = sorted(by)
    gap = max(1, len(q) // N - 1)          # days before a question may repeat
    # Category order, weighted by how many questions each holds and spread evenly
    # (Bresenham style). A flat rotation gave a two-question category the same
    # number of slots as a seventeen-question one, so the small ones recycled
    # every few days while most of the bank sat unused.
    # No category may take more than CAP of the days, however many questions it
    # holds. Without it, test accuracy (half the bank) landed every second day,
    # which is the thing the rebuild was meant to stop.
    CAP = 0.30
    w = {c: float(len(by[c])) for c in cats}
    for _ in range(20):                      # capping lowers the total, so repeat until stable
        total = sum(w.values())
        over = [c for c in cats if w[c] > CAP * total + 1e-9]
        if not over:
            break
        rest = sum(w[c] for c in cats if c not in over)
        for c in over:                       # solve w / (w + rest) = CAP
            w[c] = CAP * rest / (1 - CAP) / len(over)
    total = sum(w.values())
    L = max(len(q), 12)
    cycle, acc = [], {c: 0.0 for c in cats}
    for _ in range(L):
        for c in cats:
            acc[c] += w[c] / total
        lead = max(cats, key=lambda c: acc[c])
        cycle.append(lead); acc[lead] -= 1.0
    last, out = {}, defaultdict(list)
    d, end = date.fromisoformat(a), date.fromisoformat(b)
    n = idx = 1
    while d <= end:
        iso, r = d.isoformat(), seeded('quantosis|' + d.isoformat())
        day, used = [], set()
        # Rotate which category leads, by day, so consecutive days differ. Picking
        # "rarest category first" every day meant a one-a-day run served the
        # smallest category forever.
        lead = cycle[idx % len(cycle)]
        order = [lead] + [c for c in cats if c != lead]
        for c in order:
            if len(day) >= N:
                break
            pool = [i for i in by[c] if i not in used
                    and (iso_days(last.get(i), d) is None or iso_days(last[i], d) > gap)]
            if not pool:
                pool = [i for i in by[c] if i not in used]
            if pool:
                # within a category, the one left longest comes first
                pool.sort(key=lambda i: (last.get(i) or date.min, r.random()))
                day.append(pool[0]); used.add(pool[0])
        rest = [i for i in sorted(q) if i not in used]
        rest.sort(key=lambda i: (iso_days(last.get(i), d) is not None and iso_days(last[i], d) <= gap, r.random()))
        while len(day) < N and rest:
            day.append(rest.pop(0))
        r.shuffle(day)
        for i in day:
            last[i] = d
        out[iso[:7]].append({'date': iso, 'number': n, 'difficulty': '', 'ids': day})
        n += 1; idx += 1
        d += timedelta(days=1)
    os.makedirs(os.path.join(ROOT, 'puzzles'), exist_ok=True)
    for m, days in sorted(out.items()):
        p = os.path.join(ROOT, 'puzzles', m + '.json')
        json.dump(days, io.open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('%s: %d days' % (p, len(days)))
    print('bank %d questions, %d a day, so a question can rest %d days before it comes back'
          % (len(q), N, gap))

def iso_days(prev, d):
    return None if prev is None else (d - prev).days

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
