#!/usr/bin/env python3
"""Mascots for the quiz pages (18 Dec 2026, owner).

One 120x120 SVG per quiz topic, drawn in the same flat style as the game mascots in
assets/mascots/: a ground shadow, a body in the topic colour, a lighter inner shape,
two eyes with highlights, blush and a smile. Every drawing is original.

  python3 _scripts/quiz_mascots.py          # write any missing files
  python3 _scripts/quiz_mascots.py --force  # redraw them all
"""
import os
import sys

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "mascots", "quiz")

INK = "#2B2340"
BLUSH = "#FF8FAE"


def shadow():
    return '<ellipse cx="60" cy="110" rx="30" ry="6" fill="#000" opacity=".08"/>'


def face(lx, rx, y, mouth_y=None, r=4.5, blush_dy=14, blush_dx=10, smile=12):
    """Two eyes with highlights, blush below them, and a smile."""
    my = mouth_y if mouth_y is not None else y + 13
    cx = (lx + rx) / 2.0
    return (
        f'<circle cx="{lx}" cy="{y}" r="{r}" fill="{INK}"/>'
        f'<circle cx="{rx}" cy="{y}" r="{r}" fill="{INK}"/>'
        f'<circle cx="{lx - 1.3}" cy="{y - 1.5}" r="{r / 2.8:.1f}" fill="#fff"/>'
        f'<circle cx="{rx - 1.3}" cy="{y - 1.5}" r="{r / 2.8:.1f}" fill="#fff"/>'
        f'<ellipse cx="{lx - blush_dx}" cy="{y + blush_dy}" rx="5" ry="3" fill="{BLUSH}" opacity=".5"/>'
        f'<ellipse cx="{rx + blush_dx}" cy="{y + blush_dy}" rx="5" ry="3" fill="{BLUSH}" opacity=".5"/>'
        f'<path d="M{cx - smile / 2} {my}q{smile / 2} {smile * 0.42:.1f} {smile} 0" '
        f'stroke="{INK}" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
    )


def svg(body):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120">' + shadow() + body + "</svg>")


# ---------- one drawing per topic ----------

def brain():
    return (
        '<path d="M60 20q-26 0-34 18t2 34q6 16 32 18 26-2 32-18 10-16 2-34T60 20z" fill="#E59BB8"/>'
        '<path d="M60 22v70" stroke="#C9779A" stroke-width="2.4" fill="none"/>'
        '<path d="M44 34q-10 6-4 14t-2 14M76 34q10 6 4 14t2 14" stroke="#C9779A" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
        '<path d="M32 52q8-4 12 2M88 52q-8-4-12 2" stroke="#C9779A" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
        + face(48, 72, 62, blush_dx=12)
    )


def skull():
    return (
        '<path d="M60 22q-26 0-26 28 0 14 6 20v12q0 8 8 8h24q8 0 8-8V70q6-6 6-20 0-28-26-28z" fill="#F0E7DA"/>'
        '<path d="M48 84v8M60 84v8M72 84v8" stroke="#D9CCB9" stroke-width="2.4" stroke-linecap="round"/>'
        '<ellipse cx="48" cy="54" rx="9" ry="10" fill="#F6F1E9"/>'
        '<ellipse cx="72" cy="54" rx="9" ry="10" fill="#F6F1E9"/>'
        '<path d="M60 64l-4 7h8z" fill="#D9CCB9"/>'
        + face(48, 72, 54, mouth_y=78, blush_dy=20, blush_dx=14)
    )


def muscles():
    return (
        '<path d="M26 72q0-22 20-26 14-3 22 6 14-6 24 6t-2 26q-10 10-28 10-36 0-36-22z" fill="#E0756B"/>'
        '<path d="M46 50q10-2 14 6" stroke="#C25A51" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
        '<path d="M88 72q10 2 12-6" stroke="#C25A51" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
        '<path d="M30 84q14 8 34 6" stroke="#C25A51" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
        + face(50, 70, 68, blush_dy=12, blush_dx=11)
    )


def heart():
    return (
        '<path d="M60 96S24 74 24 50q0-16 15-16 12 0 21 12 9-12 21-12 15 0 15 16 0 24-36 46z" fill="#D9536B"/>'
        '<path d="M60 46v42" stroke="#B23A52" stroke-width="2.2" fill="none" opacity=".6"/>'
        '<path d="M42 30q-2-10 6-12M78 30q2-10-6-12" stroke="#B23A52" stroke-width="3" fill="none" stroke-linecap="round"/>'
        + face(48, 72, 56, mouth_y=70, blush_dy=12, blush_dx=11)
    )


def lungs():
    return (
        '<path d="M58 26h4v20h-4z" fill="#8FA3B5"/>'
        '<path d="M58 44h4q0 8-8 10v-6q4-1 4-4z" fill="#8FA3B5"/>'
        '<path d="M62 44h-4q0 8 8 10v-6q-4-1-4-4z" fill="#8FA3B5"/>'
        '<path d="M50 50q-18 4-20 26t12 26q10 2 12-8V54q0-5-4-4z" fill="#9EC6D8"/>'
        '<path d="M70 50q18 4 20 26t-12 26q-10 2-12-8V54q0-5 4-4z" fill="#9EC6D8"/>'
        '<path d="M40 66q8 2 10 8M80 66q-8 2-10 8" stroke="#79A9BE" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
        + face(44, 76, 72, mouth_y=86, r=4, blush_dy=10, blush_dx=8, smile=10)
    )


def eye():
    return (
        '<ellipse cx="60" cy="62" rx="40" ry="28" fill="#F3F6F9"/>'
        '<ellipse cx="60" cy="62" rx="40" ry="28" fill="none" stroke="#9FB4C6" stroke-width="3"/>'
        '<circle cx="60" cy="62" r="18" fill="#5E97C4"/>'
        '<circle cx="60" cy="62" r="8" fill="#23324A"/>'
        '<circle cx="54" cy="56" r="4" fill="#fff"/>'
        '<path d="M26 42q14-14 34-14t34 14" stroke="#7E93A6" stroke-width="3" fill="none" stroke-linecap="round"/>'
        '<path d="M24 34l-6-6M60 26v-8M96 34l6-6" stroke="#7E93A6" stroke-width="3" fill="none" stroke-linecap="round"/>'
        '<ellipse cx="26" cy="80" rx="5" ry="3" fill="' + BLUSH + '" opacity=".5"/>'
        '<ellipse cx="94" cy="80" rx="5" ry="3" fill="' + BLUSH + '" opacity=".5"/>'
        '<path d="M50 86q10 8 20 0" stroke="' + INK + '" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
    )


def ear():
    return (
        '<path d="M44 24q28-8 36 16t-8 40q-8 10-8 20t-12 8-12-14q0-16-8-26t-4-32q2-8 16-12z" fill="#EFC3AE"/>'
        '<path d="M56 44q14-4 16 10t-12 18q-6 4-6 12" stroke="#D39A82" stroke-width="3" fill="none" stroke-linecap="round"/>'
        '<path d="M58 58q8-2 8 6" stroke="#D39A82" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
        + face(38, 52, 50, mouth_y=66, r=4, blush_dy=12, blush_dx=8, smile=10)
    )


def spine():
    out = ['<path d="M60 34v62" stroke="#CFC2AE" stroke-width="7" stroke-linecap="round"/>']
    for i, y in enumerate((48, 62, 76, 90)):
        w = 26 + i * 3
        out.append(f'<rect x="{60 - w / 2:.0f}" y="{y - 7}" width="{w:.0f}" height="14" rx="6" fill="#E6DAC6"/>')
        out.append(f'<path d="M{60 - w / 2 - 7:.0f} {y}h7M{60 + w / 2:.0f} {y}h7" stroke="#CFC2AE" stroke-width="3" stroke-linecap="round"/>')
    out.append('<ellipse cx="60" cy="32" rx="22" ry="19" fill="#F0E7DA"/>')
    return "".join(out) + face(52, 68, 30, mouth_y=40, r=4, blush_dy=9, blush_dx=10, smile=11)


def bones():
    return (
        '<g transform="rotate(-18 60 60)">'
        '<rect x="42" y="36" width="16" height="48" rx="7" fill="#F0E7DA"/>'
        '<circle cx="40" cy="34" r="10" fill="#F0E7DA"/><circle cx="60" cy="34" r="10" fill="#F0E7DA"/>'
        '<circle cx="40" cy="86" r="10" fill="#F0E7DA"/><circle cx="60" cy="86" r="10" fill="#F0E7DA"/>'
        '</g>'
        '<path d="M52 62h16" stroke="#DCCFBB" stroke-width="2.4" stroke-linecap="round"/>'
        + face(48, 68, 46, mouth_y=58, r=4, blush_dy=10, blush_dx=9, smile=10)
    )


def cranial_nerves():
    out = ['<path d="M60 26q-22 0-28 16t4 28q6 10 24 10t24-10q10-12 4-28t-28-16z" fill="#C9A7D6"/>']
    out.append('<rect x="52" y="76" width="16" height="22" rx="7" fill="#B290C2"/>')
    for dx in (-30, -20, -10, 10, 20, 30):
        out.append(f'<path d="M{60 + dx / 2:.0f} 80q{dx / 2:.0f} 8 {dx} 14" stroke="#B290C2" stroke-width="2.6" fill="none" stroke-linecap="round"/>')
    return "".join(out) + face(48, 72, 50, mouth_y=64, blush_dx=12)


def circle_of_willis():
    return (
        '<circle cx="60" cy="60" r="28" fill="none" stroke="#D9536B" stroke-width="9" stroke-linecap="round"/>'
        '<path d="M60 32V18M36 44L24 32M84 44l12-12M44 86l-8 14M76 86l8 14" stroke="#D9536B" stroke-width="7" stroke-linecap="round" fill="none"/>'
        '<circle cx="60" cy="60" r="19" fill="#FBEEF1"/>'
        + face(52, 68, 56, mouth_y=68, r=4, blush_dy=10, blush_dx=8, smile=10)
    )


def coronary_arteries():
    return (
        '<path d="M60 98S26 76 26 52q0-16 15-16 12 0 19 12 7-12 19-12 15 0 15 16 0 24-34 46z" fill="#F2CFD3"/>'
        '<path d="M60 34v10" stroke="#C03A52" stroke-width="5" stroke-linecap="round"/>'
        '<path d="M60 44q-16 2-20 16t4 26" stroke="#C03A52" stroke-width="5" fill="none" stroke-linecap="round"/>'
        '<path d="M60 44q16 2 20 16t-4 26" stroke="#C03A52" stroke-width="5" fill="none" stroke-linecap="round"/>'
        '<path d="M42 62l-10-4M78 62l10-4M46 80l-8 6M74 80l8 6" stroke="#C03A52" stroke-width="3.4" stroke-linecap="round"/>'
        + face(50, 70, 60, mouth_y=74, r=4, blush_dy=10, blush_dx=10, smile=10)
    )


def dermatomes():
    out = ['<path d="M44 40h32q9 0 9 9v38q0 9-9 9H44q-9 0-9-9V49q0-9 9-9z" fill="#EAD9A6"/>',
           '<ellipse cx="60" cy="28" rx="15" ry="14" fill="#E8BFA6"/>',
           '<rect x="52" y="36" width="16" height="10" rx="5" fill="#E8BFA6"/>',
           '<rect x="23" y="48" width="11" height="30" rx="5.5" fill="#EAD9A6"/>',
           '<rect x="86" y="48" width="11" height="30" rx="5.5" fill="#EAD9A6"/>']
    for y, col in ((58, "#CDB97E"), (70, "#D7C58D"), (82, "#CDB97E")):
        out.append(f'<path d="M35 {y}h50" stroke="{col}" stroke-width="5" stroke-linecap="round"/>')
        out.append(f'<path d="M23 {y}h11M86 {y}h11" stroke="{col}" stroke-width="5" stroke-linecap="round"/>')
    return "".join(out) + face(54, 66, 26, mouth_y=34, r=3.6, blush_dy=7, blush_dx=8, smile=9)


def digestive_system():
    return (
        '<path d="M50 24q0 14 10 18 18 6 18 24 0 16-16 16-12 0-12-10t12-10" fill="none" stroke="#C98F62" stroke-width="9" stroke-linecap="round"/>'
        '<path d="M40 74q-8 10 0 18t22 4" fill="none" stroke="#C98F62" stroke-width="9" stroke-linecap="round"/>'
        '<ellipse cx="46" cy="44" rx="18" ry="16" fill="#E0AD80"/>'
        + face(40, 54, 42, mouth_y=54, r=4, blush_dy=10, blush_dx=8, smile=10)
    )


def head_and_neck():
    return (
        '<rect x="50" y="76" width="20" height="18" rx="8" fill="#E8BFA6"/>'
        '<path d="M60 22q-24 0-24 26 0 20 24 32 24-12 24-32 0-26-24-26z" fill="#F0CDB4"/>'
        '<path d="M36 50q-8 0-8 8t8 8M84 50q8 0 8 8t-8 8" fill="#F0CDB4"/>'
        '<path d="M38 88q10-8 22-8t22 8" stroke="#D9A98C" stroke-width="3" fill="none" stroke-linecap="round"/>'
        + face(50, 70, 50, mouth_y=64, blush_dy=12, blush_dx=10)
    )


def lower_limb():
    return (
        '<path d="M52 20h16v30l10 28q4 12-4 20l-6 6" fill="none" stroke="#E6DAC6" stroke-width="16" stroke-linecap="round"/>'
        '<path d="M68 104h18" stroke="#E6DAC6" stroke-width="12" stroke-linecap="round"/>'
        '<circle cx="60" cy="52" r="11" fill="#F0E7DA"/>'
        '<circle cx="60" cy="52" r="5" fill="#DCCFBB"/>'
        + face(52, 68, 28, mouth_y=36, r=3.4, blush_dy=8, blush_dx=8, smile=9)
    )


def upper_limb():
    return (
        '<path d="M38 30l10 26 26 10" fill="none" stroke="#E6DAC6" stroke-width="15" stroke-linecap="round"/>'
        '<path d="M74 66l14 10" fill="none" stroke="#E6DAC6" stroke-width="13" stroke-linecap="round"/>'
        '<path d="M88 76l6 8M94 74l4 10M98 70l2 10" stroke="#E6DAC6" stroke-width="6" stroke-linecap="round"/>'
        '<circle cx="50" cy="58" r="11" fill="#F0E7DA"/>'
        '<circle cx="50" cy="58" r="5" fill="#DCCFBB"/>'
        + face(32, 46, 30, mouth_y=38, r=3.4, blush_dy=8, blush_dx=8, smile=9)
    )


def anatomy():
    """The hub's own mascot: a friendly anatomy model."""
    return (
        '<path d="M60 22q-14 0-14 14 0 8 6 11-16 3-16 16v18q0 6 6 6h4l2 21h24l2-21h4q6 0 6-6V63q0-13-16-16 6-3 6-11 0-14-14-14z" fill="#F0E7DA"/>'
        '<path d="M46 66h28M50 76h20M52 86h16" stroke="#D9CCB9" stroke-width="2.6" stroke-linecap="round"/>'
        '<path d="M60 62v30" stroke="#D9CCB9" stroke-width="2.2"/>'
        + face(54, 66, 34, mouth_y=42, r=3.6, blush_dy=8, blush_dx=8, smile=9)
    )


# slug -> (drawing, alt text)
QUIZZES = {
    "anatomy": (anatomy, "a friendly anatomy model"),
    "brain": (brain, "a smiling brain"),
    "skull": (skull, "a cheerful skull"),
    "muscles": (muscles, "a flexing muscle"),
    "heart": (heart, "a smiling heart"),
    "lungs": (lungs, "a pair of smiling lungs"),
    "eye": (eye, "a friendly eye"),
    "ear": (ear, "a smiling ear"),
    "spine": (spine, "a stack of smiling vertebrae"),
    "bones": (bones, "a cheerful bone"),
    "cranial-nerves": (cranial_nerves, "a brain with nerve threads"),
    "circle-of-willis": (circle_of_willis, "a ring of smiling arteries"),
    "coronary-arteries": (coronary_arteries, "a heart with its coronary arteries"),
    "dermatomes": (dermatomes, "a striped torso"),
    "digestive-system": (digestive_system, "a smiling stomach and gut"),
    "head-and-neck": (head_and_neck, "a friendly head and neck"),
    "lower-limb": (lower_limb, "a smiling leg bone"),
    "upper-limb": (upper_limb, "a smiling arm bone"),
}


def main():
    force = "--force" in sys.argv
    os.makedirs(OUT, exist_ok=True)
    made = kept = 0
    for slug, (draw, _alt) in sorted(QUIZZES.items()):
        path = os.path.join(OUT, slug + ".svg")
        if os.path.exists(path) and not force:
            kept += 1
            continue
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(svg(draw()))
        made += 1
    print(f"quiz_mascots: {made} drawn, {kept} already there, {len(QUIZZES)} in total")
    if "--pages" in sys.argv:
        pages()




# ---------- putting them on the pages ----------
# A quiz hub gets its mascot beside the h1, and each card gets the mascot for its own quiz.
# Each quiz page gets its own mascot beside its h1. Run with --pages.

import re  # noqa: E402

ROOT = os.path.dirname(OUT.rsplit(os.sep + "assets", 1)[0] + os.sep)


def _img(slug, cls, size):
    alt = QUIZZES[slug][1]
    return (f'<img class="{cls}" src="/assets/mascots/quiz/{slug}.svg" width="{size}" height="{size}" '
            f'alt="{alt}" loading="lazy" decoding="async">')


def _hero(html, slug):
    """Put the mascot beside the page's h1, in the same shape the other hubs use."""
    if "mw-sec-hero" in html or "/assets/mascots/quiz/" in html:
        return html, False
    m = re.search(r"<h1([^>]*)>(.*?)</h1>", html, re.S)
    if not m:
        return html, False
    hero = ('<div class="mw-sec-hero" style="display:flex;align-items:center;gap:12px;margin:8px 0 4px">'
            + _img(slug, "mw-qm-hero", 64)
            + f'<h1{m.group(1)} style="margin:0">{m.group(2)}</h1></div>')
    return html[:m.start()] + hero + html[m.end():], True


def pages():
    hub = os.path.join(ROOT, "anatomy-quiz", "index.html")
    html = open(hub, encoding="utf-8").read()
    html, hero_done = _hero(html, "anatomy")
    n = 0

    def card(m):
        nonlocal n
        slug = m.group(1).strip("/").split("/")[-1]
        if slug not in QUIZZES:
            return m.group(0)
        n += 1
        return f'<li><a href="{m.group(1)}">' + _img(slug, "qk-cm", 44) + "<b>"

    html = re.sub(r'<li><a href="(/anatomy-quiz/[a-z-]+/)"><b>', card, html)
    open(hub, "w", encoding="utf-8").write(html)
    print(f"quiz_mascots: hub hero {'added' if hero_done else 'already there'}, {n} card mascot(s)")

    done = 0
    for slug in QUIZZES:
        if slug == "anatomy":
            continue
        p = os.path.join(ROOT, "anatomy-quiz", slug, "index.html")
        if not os.path.exists(p):
            continue
        html = open(p, encoding="utf-8").read()
        html, ok = _hero(html, slug)
        if ok:
            open(p, "w", encoding="utf-8").write(html)
            done += 1
    print(f"quiz_mascots: {done} quiz page(s) given a mascot")


if __name__ == "__main__":
    main()
