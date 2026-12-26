"""Cross-page consistency check.

The currency check asks whether a page matches current guidance. This asks a
different question: does the site agree with itself?

Both real misses in the December 2026 currency sweep were inconsistencies,
not ignorance. The health check tool and the prostate cancer deep dive already
carried the rewritten 2026 PSA guideline while the prostate cancer fact sheet
and the cancer screening hub still carried the old one. Nothing was unknown;
the update just hadn't reached every page that states the fact.

So this script doesn't hold a list of right answers, which would only be a
second thing to keep up to date. It extracts the same fact from every page
that states it and reports where the pages disagree with each other. A human
decides which one is right.

Usage:
  python3 _scripts/consistency.py           # report disagreements
  python3 _scripts/consistency.py --all     # also show facts that agree
  python3 _scripts/consistency.py --fact K  # show every page stating fact K
"""
import argparse
import glob
import html
import io
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Each rule is matched inside a SINGLE SENTENCE, not across a page. Matching
# page-wide was the first version's mistake: the cancer screening hub
# deliberately lists several countries' programmes, so any "aged 50 to 74"
# anywhere on it attached itself to whichever fact had a context word
# somewhere else on the page.
#
# key:     the fact
# pattern: must match one sentence; first non-empty group is the value
# needs:   all of these must also appear in that sentence (case-insensitive)
# skips:   none of these may appear in that sentence
#
# "needs" is how a fact is pinned to one country's programme. Without
# "Australia" or the programme's name, a sentence about England is read as a
# contradiction of one about Australia.
RULES = [
    ('pbs-copay-general', r'\$(\d{2}(?:\.\d{2})?)(?:\s*PBS|\s*co-?payment|\s*(?:a |per )?script)', [], ['concession']),
    ('pbs-copay-concession', r'\$(\d{1,2}\.\d{2})', ['concession'], []),
    ('psa-start-age-average-risk', r'(\d{2})\s*to\s*69', ['psa|prostate'], ['higher risk', 'family history', 'brca']),
    ('psa-start-age-higher-risk', r'from (?:age )?(\d{2})', ['psa'], ['50 to 69']),
    ('psa-action-threshold', r'(?:above|greater than|over|\u2265)\s*(\d\.\d)', ['psa'], ['density', 'ratio']),
    ('bowel-screen-auto-range', r'aged?\s*(\d{2} to \d{2})', ['bowel', 'australia|national bowel'], ['request', 'england', 'us ']),
    ('bowel-screen-request-range', r'aged?\s*(\d{2} to \d{2})', ['bowel', 'request'], ['england']),
    ('breast-screen-range', r'(\d{2} to \d{2})', ['breastscreen'], ['england', 'us ']),
    ('lung-screen-range', r'aged?\s*(\d{2} to \d{2})', ['lung', 'australia|low-dose ct'], ['england', 'us ', 'bowel', 'breast']),
    ('lung-screen-pack-years', r'(\d{2}) pack-years', ['lung'], []),
    ('cvd-risk-start-age', r'(?:from|recommended from) (?:age )?(\d{2})', ['cvd risk|heart health check|heart attack or stroke'], ['first nations', 'aboriginal', 'diabetes']),
    ('covid-booster-75-plus', r'(two doses a year|every 6 months)', ['75'], []),
    ('thrombolysis-window', r'within ([\d.]+) hours?', ['thrombolysis'], ['thrombectomy']),
    ('thrombectomy-window', r'(?:within|up to) (\d{1,2}) hours?', ['thrombectomy'], ['thrombolysis']),
    ('status-epilepticus-minutes', r'(\w+) minutes? or (?:more|longer)', ['seizure|status epilepticus'], []),
    ('hba1c-diabetes-cutoff', r'hba1c[^.]{0,40}?(\d\.\d)\s*%\s*(?:\(48|or more|or above)', ['hba1c'], ['prediabetes', '6.0 to 6.4']),
    ('ferritin-deficiency-cutoff', r'ferritin (?:of |is |level )?(?:under|below) (\d{2,3})\s*(?:\u00b5g/L|ug/L|micrograms)', ['ferritin', 'low iron stores|deficien'], ['inflammation', 'heart failure', 'almost empty', 'saturation', 'about 100']),
]

WORDS = {'two': '2', 'three': '3', 'four': '4', 'five': '5', 'six': '6'}


def pages():
    out = []
    for f in glob.glob(os.path.join(ROOT, '**', 'index.html'), recursive=True):
        rel = os.path.relpath(f, ROOT)
        top = rel.split(os.sep)[0]
        if top in ('archive', 'node_modules') or '/archive/' in rel.replace(os.sep, '/'):
            continue
        out.append((rel, f))
    return sorted(out)


def text_of(path):
    s = io.open(path, encoding='utf-8', errors='replace').read()
    s = re.sub(r'<script.*?</script>', ' ', s, flags=re.S)
    s = re.sub(r'<style.*?</style>', ' ', s, flags=re.S)
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', html.unescape(s))


def norm(v):
    v = (v or '').strip().lower()
    return WORDS.get(v, v)


def sentences(t):
    return re.split(r'(?<=[.!?])\s+|\s*\|\s*', t)


def collect():
    found = {}
    for rel, path in pages():
        for sent in sentences(text_of(path)):
            if len(sent) > 400:
                continue
            low = sent.lower()
            for key, pat, needs, skips in RULES:
                if any(re.search(n, low) is None for n in needs):
                    continue
                if any(sk in low for sk in skips):
                    continue
                for m in re.finditer(pat, sent, re.I):
                    val = norm(next((g for g in m.groups() if g), None))
                    if not val:
                        continue
                    found.setdefault(key, {}).setdefault(val, set()).add(rel)
    return found


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--all', action='store_true')
    ap.add_argument('--fact')
    a = ap.parse_args()
    found = collect()

    if a.fact:
        for val, pgs in sorted(found.get(a.fact, {}).items()):
            print('  %-24s %s' % (val, ', '.join(sorted(pgs))))
        return

    bad = 0
    for key in sorted(found):
        vals = found[key]
        if len(vals) > 1:
            bad += 1
            print('DISAGREEMENT  %s' % key)
            for val, pgs in sorted(vals.items(), key=lambda kv: -len(kv[1])):
                shown = sorted(pgs)
                print('   %-22s %d page(s): %s%s'
                      % (val, len(shown), ', '.join(shown[:4]),
                         ' ...' if len(shown) > 4 else ''))
            print()
        elif a.all:
            val, pgs = list(vals.items())[0]
            print('agree         %-32s %-10s %d page(s)' % (key, val, len(pgs)))

    print('%d fact(s) checked, %d disagreement(s).' % (len(found), bad))
    print('A disagreement is not automatically an error: pages can describe '
          'different countries or risk groups. Read before changing.')


if __name__ == '__main__':
    main()
