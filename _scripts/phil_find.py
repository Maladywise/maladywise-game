#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Harvest clinical-photo candidates from the CDC Public Health Image Library.

2 Jan 2027. Wikimedia has been refusing image downloads from this workspace since 29 Dec
(HTTP 429 on Special:FilePath, 400 on upload.wikimedia.org), which stopped Glimpsis and
Opacitis being written. wwwn.cdc.gov still answers, and PHIL is public domain and was always
Glimpsis's first-choice source, so the game is writable from here after all.

PHIL's own search pages (quicksearch.asp, results.asp) now error, and search.cdc.gov and
tools.cdc.gov are not reachable from this workspace, so this walks Details.aspx by id instead
and keeps what looks like a photograph of a clinical sign.

    python3 _scripts/phil_find.py 1 6000                 scan that id range
    python3 _scripts/phil_find.py 1 6000 --out cand.json

Writes {pid: {caption, credit, provider, date, copyright}} for the keepers. It does NOT judge
whether an image is usable: every candidate still has to be looked at before it ships.
Ids already used by Glimpsis, Opacitis or the X-ray quiz are skipped.
"""
import concurrent.futures as cf
import glob
import html
import io
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {"User-Agent": "MaladyWiseBot/1.0 (https://www.maladywise.com; maladywise@gmail.com)"}
URL = "https://wwwn.cdc.gov/phil/Details.aspx?pid=%d"

# A caption has to mention a body part or a lesion word to be worth a look.
WANT = re.compile(r"\b(rash|lesion|lesions|skin|cutaneous|eruption|papule|macule|vesicle|pustule|"
                  r"ulcer|ulceration|nodule|plaque|blister|bulla|erythema|oral|mouth|tongue|lip|"
                  r"gingiv|conjunctiv|eye|eyelid|cornea|sclera|nail|finger|toe|hand|foot|feet|leg|"
                  r"arm|face|facial|scalp|neck|trunk|abdomen|back|chest|ear|nose|genital|patient|"
                  r"forearm|thigh|knee|elbow|wrist|ankle|shoulder|buttock)\b", re.I)
# Things that are not a clinical sign.
SKIP = re.compile(r"\b(laboratory|lab technician|microscope|micrograph|culture|petri|agar|colonies|"
                  r"photomicrograph|electron|mosquito|tick|fly|larva|specimen|vial|syringe|poster|"
                  r"illustration|diagram|map|chart|building|conference|meeting|exercise|drill|"
                  r"equipment|vaccine vial|scientist|laboratorian|epidemiologist|emblem|logo)\b", re.I)
OK_COPY = re.compile(r"public domain|no.{0,20}restrict|free of any copyright", re.I)


def used_ids():
    s = set()
    for pat in ("glimpsis/puzzles/**/*.json", "opacitis/puzzles/**/*.json"):
        for f in glob.glob(os.path.join(ROOT, pat), recursive=True):
            try:
                data = json.load(io.open(f, encoding="utf-8"))
            except Exception:
                continue
            # Some files are a list of days, some a dict keyed by date; a day may hold one
            # "img" or a list of "imgs". Just look for pids anywhere in the file.
            s |= {int(x) for x in re.findall(r"pid=(\d+)", json.dumps(data))}
    xq = os.path.join(ROOT, "x-ray-quiz", "index.html")
    if os.path.exists(xq):
        s |= {int(x) for x in re.findall(r"pid=(\d+)", io.open(xq, encoding="utf-8").read())}
    return s


def field(text, name, stop):
    m = re.search(re.escape(name) + r"\s*:?\s*(.*?)(?=" + stop + ")", text, re.S)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""


def fetch(pid, tries=3):
    for i in range(tries):
        try:
            r = urllib.request.Request(URL % pid, headers=UA)
            return urllib.request.urlopen(r, timeout=40).read().decode("utf8", "replace")
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return ""
            time.sleep(1.5 * (i + 1))
        except Exception:
            time.sleep(1.5 * (i + 1))
    return ""


def one(pid):
    raw = fetch(pid)
    if not raw or "ID#" not in raw:
        return None
    t = re.sub(r"<script.*?</script>", " ", raw, flags=re.S)
    t = re.sub(r"<style.*?</style>", " ", t, flags=re.S)
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))
    cap = field(t, "Caption", r"High Resolution|Content Provider")
    if not cap or len(cap) < 40:
        return None
    if SKIP.search(cap) or not WANT.search(cap):
        return None
    cop = field(t, "Copyright Restrictions", r"Links:|Categories|$")
    if cop and not OK_COPY.search(cop):
        return None
    return pid, {"caption": cap[:600],
                 "credit": field(t, "Photo Credit", r"Links:|Categories|Copyright"),
                 "provider": field(t, "Content Provider\\(s\\)", r"Creation Date|Photo Credit"),
                 "date": field(t, "Creation Date", r"Photo Credit|Links:|Categories"),
                 "copyright": cop[:160]}


def main():
    a, b = int(sys.argv[1]), int(sys.argv[2])
    out = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else "/tmp/phil_cands.json"
    skip = used_ids()
    ids = [p for p in range(a, b + 1) if p not in skip]
    print("scanning %d ids (%d already used), writing %s" % (len(ids), (b - a + 1) - len(ids), out))
    keep = {}
    done = 0
    with cf.ThreadPoolExecutor(max_workers=12) as ex:
        for r in ex.map(one, ids):
            done += 1
            if r:
                keep[r[0]] = r[1]
            if done % 250 == 0:
                print("  %d/%d scanned, %d kept" % (done, len(ids), len(keep)), flush=True)
                io.open(out, "w", encoding="utf-8").write(json.dumps(keep, ensure_ascii=False, indent=1))
    io.open(out, "w", encoding="utf-8").write(json.dumps(keep, ensure_ascii=False, indent=1))
    print("done: %d candidates -> %s" % (len(keep), out))


main()
