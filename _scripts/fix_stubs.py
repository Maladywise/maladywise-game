#!/usr/bin/env python3
"""Redirect stubs (5 Dec 2026): give every meta-refresh stub a description and an h1.
Bing's site scan flagged them as a missing meta description (1 error) and missing h1 (316 notices).
They are noindex redirects, so the content only has to exist, not rank. Idempotent."""
import glob, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DESC = '<meta name="description" content="This page has moved. You are being redirected to its new address on Malady Wise.">'
n = 0
for f in glob.glob(os.path.join(ROOT, "**", "index.html"), recursive=True):
    if "/_" in f.replace(ROOT, ""):
        continue
    s = open(f, encoding="utf-8").read()
    if 'http-equiv="refresh"' not in s[:2000]:
        continue
    o = s
    if 'name="description"' not in s:
        s = s.replace('<meta name="robots" content="noindex">', '<meta name="robots" content="noindex">' + DESC, 1)
    if "<h1" not in s:
        s = re.sub(r"<body><p>This page has moved to", "<body><h1>This page has moved</h1><p>Continue to", s, count=1)
    if s != o:
        open(f, "w", encoding="utf-8").write(s); n += 1
print("redirect stubs updated:", n)
