#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Guideline currency rotation for the site's clinical pages.

Why: the site has over 200 clinical pages. Guidance moves under them silently,
as it did when the 2025 Heart Foundation and CSANZ guideline adopted ACOMI and
the heart attack page kept teaching the old STEMI and NSTEMI split as the whole
framework. Nobody notices until a reader does.

This picks what to re-check, oldest and most overdue first, and records the
result. It does not do the checking: a scheduled task reads this, researches,
and reports back.

Tiers are by how fast guidance actually moves, not by how interesting the
condition is. A rare genetic syndrome page can sit for two years; the asthma
page cannot.

    python3 _scripts/currency.py --pick 8
    python3 _scripts/currency.py --record asthma ok "No change; handbook v2.3"
    python3 _scripts/currency.py --record heart-attack changed "ACOMI adopted"
    python3 _scripts/currency.py --status
"""
import argparse
import datetime as dt
import glob
import io
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = os.path.join(ROOT, 'data', 'currency.json')

# Months between checks, by tier.
INTERVAL = {1: 6, 2: 12, 3: 24}

# A 'triaged' page was machine-screened, not read: the script searched it for
# funding claims, vaccine schedules, screening intervals, numeric thresholds
# and 'no longer / now recommended' wording, and either found none or found
# some and had them read. That is weaker than a real check, so it buys less
# time than one, whatever the tier.
TRIAGED_INTERVAL = 6

# ok      = a person read the page against current guidance and it was right.
# changed = the same, and something had moved, so the page was corrected.
# triaged = machine-screened only. See TRIAGED_INTERVAL.
RESULTS = ('ok', 'changed', 'triaged')

# Tier 1: common, and the guidance genuinely moves.
TIER1 = {
    'asthma', 'copd', 'heart-attack', 'atrial-fibrillation', 'stroke', 'sepsis',
    'cholesterol', 'type-2-diabetes', 'prediabetes', 'diabetic-ketoacidosis',
    'hypothyroidism', 'chronic-pain', 'dementia', 'coeliac-disease',
    'iron-deficiency-anaemia', 'epilepsy', 'covid', 'long-covid', 'influenza',
    'rheumatoid-arthritis', 'cellulitis', 'prostate-cancer',
    'diabetic-foot-infection', 'infective-endocarditis', 'septic-arthritis',
}

# Tier 3: rare, or stable for years. Everything else falls to tier 2.
TIER3_HINTS = (
    'syndrome', 'disease-rare', 'deficiency-rare', 'dissection', 'chagas',
    'brucellosis', 'cholera', 'buruli', 'alport', 'adpkd', 'acromegaly',
    'blue-rubber', 'autoimmune-polyendocrine', 'alpha-1', 'leprosy',
    'scleroderma', 'sarcoidosis', 'marfan', 'wilson', 'huntingtons',
    'guillain-barre', 'myasthenia', 'kawasaki', 'haemochromatosis',
)

# Where to look first, by topic keyword. The task still searches; this just
# stops it starting from nothing.
SOURCE_HINTS = [
    (r'asthma|copd|bronchiectasis|lung|respir|spiromet', 'National Asthma Council / Lung Foundation Australia'),
    (r'heart|cardiac|chest-pain|cholesterol|blood-pressure|hypertension|atrial|stroke', 'Heart Foundation / CSANZ / Stroke Foundation'),
    (r'diabet|thyroid|adrenal|pituitary|obesity|osteoporosis', 'Diabetes Australia / ESA / Healthy Bones Australia'),
    (r'kidney|renal|urin', 'Kidney Health Australia'),
    (r'cancer|tumour|melanoma|screening|bowel|cervical|breast|prostate', 'Cancer Council Australia clinical guidelines'),
    (r'preg|menopause|contracept|endometrio|pcos|gyn|menstrual', 'RANZCOG / Australasian Menopause Society'),
    (r'child|paediatr|infant|baby|bronchiolitis|croup|kawasaki', 'Royal Children\'s Hospital clinical practice guidelines'),
    (r'depress|anxiety|adhd|autism|psych|mental|suicide|bipolar', 'RACGP / headspace / Orygen'),
    (r'allerg|anaphylax|eczema|urticaria', 'ASCIA'),
    (r'infect|sepsis|antibiotic|covid|influenza|tubercul|hiv|sti', 'Therapeutic Guidelines / ASID / Australian STI Guidelines'),
    (r'immunis|vaccin', 'Australian Immunisation Handbook'),
    (r'alcohol|smoking|vaping|opioid|drug', 'NHMRC / RACGP drugs of dependence'),
    (r'skin|derm|rash|acne|psoriasis', 'Australasian College of Dermatologists'),
]


def tier(slug):
    if slug in TIER1:
        return 1
    if any(h in slug for h in TIER3_HINTS):
        return 3
    return 2


def source_hint(slug):
    for pat, src in SOURCE_HINTS:
        if re.search(pat, slug):
            return src
    return 'RACGP / Therapeutic Guidelines / healthdirect'


def clinical_pages():
    out = []
    for f in sorted(glob.glob(os.path.join(ROOT, '*', 'index.html'))):
        slug = os.path.basename(os.path.dirname(f))
        if slug.endswith('quiz') or slug in ('conditions', 'medicines', 'tools', 'quizzes'):
            continue
        try:
            s = io.open(f, encoding='utf-8').read()
        except Exception:
            continue
        if re.search(r'<h2>(Treatment|What happens|Diagnosis|Management|Symptoms)', s):
            out.append(slug)
    return out


def load():
    if os.path.exists(STORE):
        return json.load(io.open(STORE, encoding='utf-8'))
    return {}


def save(d):
    os.makedirs(os.path.dirname(STORE), exist_ok=True)
    io.open(STORE, 'w', encoding='utf-8').write(
        json.dumps(d, ensure_ascii=False, indent=1, sort_keys=True))


def interval(slug, rec):
    if rec.get('result') == 'triaged':
        return min(TRIAGED_INTERVAL, INTERVAL[tier(slug)])
    return INTERVAL[tier(slug)]


def months_since(iso, today):
    if not iso:
        return 999
    y, m, _ = (int(x) for x in iso.split('-'))
    return (today.year - y) * 12 + (today.month - m)


def pick(n, today):
    d = load()
    rows = []
    for slug in clinical_pages():
        rec = d.get(slug, {})
        t = tier(slug)
        due = months_since(rec.get('checked'), today) - interval(slug, rec)
        rows.append((due, t, slug, rec.get('checked'), rec.get('result')))
    # most overdue first; within that, highest-churn tier first
    rows.sort(key=lambda r: (-r[0], r[1], r[2]))
    return [r for r in rows if r[0] >= 0][:n]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pick', type=int, metavar='N')
    ap.add_argument('--record', nargs='+', metavar='ARG')
    ap.add_argument('--status', action='store_true')
    ap.add_argument('--unread', type=int, nargs='?', const=10, metavar='N',
                    help='pages never properly read, triaged ones included, '
                         'highest-churn tier first')
    a = ap.parse_args()
    today = dt.date.today()

    if a.record:
        slug = a.record[0]
        result = a.record[1] if len(a.record) > 1 else 'ok'
        if result not in RESULTS:
            raise SystemExit('result must be one of: %s' % ', '.join(RESULTS))
        note = ' '.join(a.record[2:]) if len(a.record) > 2 else ''
        d = load()
        d[slug] = {'checked': today.isoformat(), 'result': result, 'note': note,
                   'tier': tier(slug)}
        save(d)
        print('recorded %s: %s %s' % (slug, result, note))
        return

    if a.status:
        d = load()
        pages = clinical_pages()
        never = [p for p in pages if p not in d]
        changed = [k for k, v in d.items() if v.get('result') == 'changed']
        triaged = [p for p in pages if d.get(p, {}).get('result') == 'triaged']
        read = len(pages) - len(never) - len(triaged)
        print('clinical pages: %d | read: %d | triaged only: %d | never: %d'
              % (len(pages), read, len(triaged), len(never)))
        print('tier 1: %d, tier 2: %d, tier 3: %d'
              % (sum(1 for p in pages if tier(p) == 1),
                 sum(1 for p in pages if tier(p) == 2),
                 sum(1 for p in pages if tier(p) == 3)))
        print('found out of date at some point: %d' % len(changed))
        if triaged:
            print('triaged pages are machine-screened, not read: they come '
                  'back round after %d months' % TRIAGED_INTERVAL)
        due = pick(9999, today)
        print('due now: %d' % len(due))
        return

    if a.unread is not None:
        d = load()
        rows = [(tier(p), p, d.get(p, {}).get('result'))
                for p in clinical_pages()
                if d.get(p, {}).get('result') in (None, 'triaged')]
        rows.sort()
        print('%d of %d clinical pages have never been read against current '
              'guidance.\n' % (len(rows), len(clinical_pages())))
        for t, slug, result in rows[:a.unread]:
            print('  %-34s tier %d  %-14s look at: %s'
                  % (slug, t, result or 'never checked', source_hint(slug)))
        return

    n = a.pick or 8
    rows = pick(n, today)
    if not rows:
        print('NOTHING DUE')
        return
    print('%d pages due for a guideline currency check:\n' % len(rows))
    for due, t, slug, checked, result in rows:
        print('  %-34s tier %d  last: %-10s %-9s look at: %s'
              % (slug, t, checked or 'never',
                 '(triaged)' if result == 'triaged' else '', source_hint(slug)))


if __name__ == '__main__':
    main()
