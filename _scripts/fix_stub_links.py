#!/usr/bin/env python3
"""Internal links pointing at redirect stubs (5 Dec 2026): every one costs the visitor a second request
and tells search engines the site relies on its own legacy URLs. Point them at the real page instead.
The stubs stay for outside links. Idempotent."""
import glob, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
stub = {}
for f in glob.glob("**/index.html", recursive=True):
    if f.startswith("_"):
        continue
    s = open(f, encoding="utf-8").read(2500)
    if 'http-equiv="refresh"' in s:
        m = re.search(r'url=([^"]+)"', s)
        if m:
            stub["/" + f[:-10]] = m.group(1)
files = sorted(set(glob.glob("**/*.html", recursive=True) + glob.glob("**/*.js", recursive=True)))
n = hits = 0
for f in files:
    if f.startswith("_") or "node_modules" in f:
        continue
    try:
        s = open(f, encoding="utf-8").read()
    except Exception:
        continue
    if 'http-equiv="refresh"' in s[:2500]:
        continue
    o = s
    for src, tgt in stub.items():
        if src in s:
            s = s.replace('"' + src + '"', '"' + tgt + '"')
    if s != o:
        hits += sum(1 for _ in re.finditer("", ""))
        open(f, "w", encoding="utf-8").write(s); n += 1
print("files with internal links repointed past a redirect:", n)
