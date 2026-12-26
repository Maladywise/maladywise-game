"""Write Quantosis monthly puzzle files.

Five questions a day. Spreads categories within a day and keeps a question
from coming back for as long as the bank allows.

  python3 quantosis/gen.py 2026-12-27 2027-01-31
"""
import json, io, os, sys, hashlib, random
from collections import defaultdict
from datetime import date, timedelta

ROOT = os.path.dirname(os.path.abspath(__file__))
N = 5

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
    last, out = {}, defaultdict(list)
    d, end = date.fromisoformat(a), date.fromisoformat(b)
    n = 1
    while d <= end:
        iso, r = d.isoformat(), seeded('quantosis|' + d.isoformat())
        day, used = [], set()
        # one from each category first, rarest category first, so a day is never all one kind
        for c in sorted(cats, key=lambda c: len(by[c])):
            pool = [i for i in by[c] if i not in used and (iso_days(last.get(i), d) is None or iso_days(last[i], d) > gap)]
            if not pool:
                pool = [i for i in by[c] if i not in used]
            if pool and len(day) < N:
                p = r.choice(sorted(pool)); day.append(p); used.add(p)
        rest = [i for i in sorted(q) if i not in used]
        rest.sort(key=lambda i: (iso_days(last.get(i), d) is not None and iso_days(last[i], d) <= gap, r.random()))
        while len(day) < N and rest:
            day.append(rest.pop(0))
        r.shuffle(day)
        for i in day:
            last[i] = d
        out[iso[:7]].append({'date': iso, 'number': n, 'difficulty': '', 'ids': day})
        n += 1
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
