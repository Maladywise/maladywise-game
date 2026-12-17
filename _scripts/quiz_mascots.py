#!/usr/bin/env python3
"""Mascots for the quiz pages (18 Dec 2026, owner).

Drawn in the Mergeon house style: a 108x108 box, a bold shape in a strong colour with a
#3A2A55 outline, a lighter highlight stroke, and the same little face every Mergeon piece
wears. Where Mergeon already draws the organ, its own art is read straight out of
mergeon/mergeon.js so the two never drift apart; where the site already has a mascot that
fits, that one is used; the rest are drawn here to match.

  python3 _scripts/quiz_mascots.py           # write any missing files
  python3 _scripts/quiz_mascots.py --force   # redraw them all
  python3 _scripts/quiz_mascots.py --pages   # also put them on the quiz pages
"""
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "mascots", "quiz")

OUTLINE = "#3A2A55"
RND = 'stroke-linejoin="round" stroke-linecap="round"'
BONE = "#F2EAD8"
BONE_HI = "#FFFDF6"


def face(x, y, k=1.0):
    """The face every Mergeon piece wears."""
    return (
        '<g transform="translate(' + str(x) + ' ' + str(y) + ') scale(' + str(k) + ')">'
        '<circle cx="-9" cy="0" r="3.6" fill="#2A1E3D"/><circle cx="9" cy="0" r="3.6" fill="#2A1E3D"/>'
        '<circle cx="-7.8" cy="-1.2" r="1.2" fill="#fff"/><circle cx="10.2" cy="-1.2" r="1.2" fill="#fff"/>'
        '<path d="M-5 6 Q0 10.5 5 6" stroke="#2A1E3D" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
        '<ellipse cx="-15" cy="6" rx="4" ry="2.4" fill="#FF7A9A" opacity=".45"/>'
        '<ellipse cx="15" cy="6" rx="4" ry="2.4" fill="#FF7A9A" opacity=".45"/></g>'
    )


def body(d, fill, w=3):
    return '<path d="' + d + '" fill="' + fill + '" stroke="' + OUTLINE + '" stroke-width="' + str(w) + '" ' + RND + '/>'


def shine(d, colour, w=5):
    return '<path d="' + d + '" stroke="' + colour + '" stroke-width="' + str(w) + '" fill="none" ' + RND + '/>'


def thick(d, colour, outer, inner):
    """A limb or vessel: the outline stroke, then the colour on top."""
    return ('<path d="' + d + '" stroke="' + OUTLINE + '" stroke-width="' + str(outer) + '" fill="none" ' + RND + '/>'
            '<path d="' + d + '" stroke="' + colour + '" stroke-width="' + str(inner) + '" fill="none" ' + RND + '/>')


def svg(inner):
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4 -4 108 108">' + inner + "</svg>"


# ---------- Mergeon's own organs, read out of the game ----------
MERGEON_ORDER = ["microbe", "blood-drop", "eye", "gallbladder", "kidney", "bladder",
                 "stomach", "heart", "lungs", "liver", "brain"]


def from_mergeon():
    js = open(os.path.join(ROOT, "mergeon", "mergeon.js"), encoding="utf-8").read()
    i = js.find("ART: [")
    arr = js[i + 5:js.find("],", i) + 1]
    found = re.findall(r'"(<svg.*?</svg>)"', arr, re.S)
    if len(found) != len(MERGEON_ORDER):
        raise SystemExit("mergeon.js has %d drawings, expected %d - check its MED art first"
                         % (len(found), len(MERGEON_ORDER)))
    return dict(zip(MERGEON_ORDER, [f.replace('\\"', '"') for f in found]))


# ---------- the rest, drawn to match ----------

def skull():
    return svg(
        body("M50 10 Q84 10 84 46 Q84 60 76 68 L76 80 Q76 90 64 90 L36 90 Q24 90 24 80 L24 68 "
             "Q16 60 16 46 Q16 10 50 10Z", BONE)
        + '<ellipse cx="34" cy="48" rx="11" ry="12" fill="#3A2A55"/>'
        + '<ellipse cx="66" cy="48" rx="11" ry="12" fill="#3A2A55"/>'
        + '<circle cx="31" cy="44" r="3.4" fill="#fff"/><circle cx="63" cy="44" r="3.4" fill="#fff"/>'
        + body("M50 60 L44 72 L56 72Z", BONE, 2.5)
        + '<path d="M38 80v10M50 80v10M62 80v10" stroke="' + OUTLINE + '" stroke-width="2.6" stroke-linecap="round"/>'
        + shine("M26 36 Q30 22 44 18", BONE_HI)
        + '<ellipse cx="16" cy="62" rx="4" ry="2.4" fill="#FF7A9A" opacity=".45"/>'
        + '<ellipse cx="84" cy="62" rx="4" ry="2.4" fill="#FF7A9A" opacity=".45"/>'
        + '<path d="M40 76 Q50 82 60 76" stroke="#2A1E3D" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
    )


def muscles():
    return svg(
        thick("M18 76 L30 44", "#E8604F", 26, 20)
        + thick("M66 40 L80 72", "#E8604F", 24, 18)
        + body("M26 46 Q30 18 52 16 Q74 16 76 40 Q78 58 56 60 Q32 62 26 46Z", "#E8604F")
        + shine("M34 34 Q38 24 50 22", "#FF9C8A")
        + '<path d="M44 46 Q52 52 62 48" stroke="#C0402F" stroke-width="3" fill="none" ' + RND + '/>'
        + face(50, 38, 0.9)
    )


def bones():
    return svg(
        '<g transform="rotate(14 50 50)">'
        + body("M50 6 Q36 6 34 16 Q24 18 26 30 Q28 38 38 38 L38 66 Q26 68 26 80 "
               "Q28 92 40 92 Q46 92 50 86 Q54 92 60 92 Q72 92 74 80 Q74 68 62 66 "
               "L62 38 Q72 38 74 30 Q76 18 66 16 Q64 6 50 6Z", BONE)
        + "</g>"
        + shine("M34 20 Q34 12 42 10", BONE_HI, 4)
        + face(52, 52, 0.95)
    )


def spine():
    out = [thick("M50 22v68", "#DCCFB4", 11, 6)]
    for i, y in enumerate((38, 56, 74, 90)):
        w = 30 + i * 4
        out.append(body("M%d %d h%d a8 8 0 0 1 0 16 h-%d a8 8 0 0 1 0-16Z" % (50 - w // 2, y - 8, w, w), BONE))
    out.append(body("M50 2 Q74 2 74 22 Q74 38 50 38 Q26 38 26 22 Q26 2 50 2Z", BONE))
    out.append(shine("M34 16 Q38 8 48 7", BONE_HI, 4))
    return svg("".join(out) + face(50, 20, 0.9))


def cranial_nerves():
    legs = "".join(
        thick("M%d 70 Q%d %d %d 96" % (50 + int(dx * 0.45), 50 + dx, 82 + abs(dx) // 10, 50 + int(dx * 1.3)),
              "#B48CF0", 8, 4.5)
        for dx in (-34, -20, -7, 7, 20, 34))
    return svg(
        legs
        + body("M50 8 Q88 8 88 44 Q88 72 50 72 Q12 72 12 44 Q12 8 50 8Z", "#B48CF0")
        + '<path d="M50 10v58M32 18 Q24 32 30 44M68 18 Q76 32 70 44" stroke="#8A5FD0" stroke-width="3.4" fill="none" ' + RND + '/>'
        + shine("M26 30 Q30 18 42 14", "#D9C4FA")
        + face(50, 46)
    )


def circle_of_willis():
    spokes = "".join(
        thick("M%d %d L%d %d" % (50 + dx, 50 + dy, 50 + int(dx * 2.1), 50 + int(dy * 2.1)), "#E0566B", 11, 6)
        for dx, dy in ((0, -22), (19, -11), (19, 11), (0, 22), (-19, 11), (-19, -11)))
    return svg(
        spokes
        + '<circle cx="50" cy="50" r="26" fill="none" stroke="' + OUTLINE + '" stroke-width="16"/>'
        + '<circle cx="50" cy="50" r="26" fill="none" stroke="#E0566B" stroke-width="11"/>'
        + '<circle cx="50" cy="50" r="19" fill="#FBEEF1" stroke="' + OUTLINE + '" stroke-width="3"/>'
        + shine("M34 40 Q36 32 44 29", "#FFB3BE", 4)
        + face(50, 50, 0.82)
    )


def coronary_arteries():
    return svg(
        body("M50 28 Q42 8 24 8 Q4 8 4 34 Q4 58 50 94 Q96 58 96 34 Q96 8 76 8 Q58 8 50 28Z", "#F3A8AE")
        + thick("M50 26 L50 38 M50 38 Q30 44 26 62 Q24 74 30 84 M50 38 Q70 44 74 62 Q76 74 70 84", "#C0263F", 8, 4.5)
        + thick("M30 58 L18 52M70 58 L82 52", "#C0263F", 6, 3)
        + shine("M22 28 Q26 16 38 14", "#FFD4D8")
        + face(50, 62, 0.9)
    )


def ear():
    return svg(
        body("M34 8 Q74 0 84 32 Q92 60 70 76 Q58 86 58 96 Q46 100 42 88 Q40 72 30 60 Q14 42 18 24 Q22 10 34 8Z",
             "#F0B493")
        + thick("M50 28 Q70 26 70 44 Q70 58 54 66 Q46 70 46 80", "#D08F6C", 7, 4)
        + shine("M30 24 Q34 14 44 12", "#FFD9C6", 4)
        + face(36, 46, 0.78)
    )


def head_and_neck():
    return svg(
        body("M38 72 h24 v16 q0 8-12 8 t-12-8Z", "#E8A77F")
        + body("M50 6 Q84 6 84 42 Q84 70 50 82 Q16 70 16 42 Q16 6 50 6Z", "#F3BE97")
        + body("M16 38 Q4 38 4 48 Q4 58 16 58Z", "#F3BE97", 2.6)
        + body("M84 38 Q96 38 96 48 Q96 58 84 58Z", "#F3BE97", 2.6)
        + shine("M28 28 Q32 16 44 12", "#FFDCC2")
        + face(50, 44)
    )


def upper_limb():
    return svg(
        thick("M30 16 L40 46 L66 60", BONE, 21, 15)
        + thick("M66 60 L84 72", BONE, 19, 13)
        + thick("M84 72 L90 84M90 70 L96 82M95 66 L99 78", BONE, 9, 5)
        + body("M40 46 m-13 0 a13 13 0 1 0 26 0 a13 13 0 1 0-26 0", BONE)
        + shine("M26 24 Q28 16 36 14", BONE_HI, 4)
        + face(32, 24, 0.72)
    )


def lower_limb():
    return svg(
        thick("M40 16 L42 44", BONE, 25, 19)
        + thick("M50 56 L56 84", BONE, 22, 16)
        + body("M50 84 q-6 10 4 12 h22 q9 0 9-7 t-11-7Z", BONE)
        + body("M46 50 m-16 0 a16 16 0 1 0 32 0 a16 16 0 1 0-32 0", BONE)
        + '<ellipse cx="46" cy="50" rx="7" ry="5" fill="#DCCFB4"/>'
        + shine("M30 22 Q32 14 40 12", BONE_HI, 4)
        + face(41, 22, 0.74)
    )


def dermatomes():
    return svg(
        body("M34 32 h32 q13 0 13 13 v39 q0 13-13 13 h-32 q-13 0-13-13 v-39 q0-13 13-13Z", "#F7D7A8")
        + body("M8 42 q-6 0-6 8 v20 q0 8 8 8 h11 v-36Z", "#F7D7A8", 2.6)
        + body("M92 42 q6 0 6 8 v20 q0 8-8 8 h-11 v-36Z", "#F7D7A8", 2.6)
        + '<path d="M23 54 h54M23 68 h54M23 82 h54" stroke="#D9913F" stroke-width="4" stroke-linecap="round"/>'
        + '<path d="M3 54 h16M3 68 h16M3 82 h16M81 54 h16M81 68 h16M81 82 h16" '
          'stroke="#D9913F" stroke-width="4" stroke-linecap="round"/>'
        + body("M50 2 Q72 2 72 22 Q72 38 50 38 Q28 38 28 22 Q28 2 50 2Z", "#F3BE97")
        + shine("M36 14 Q38 7 46 6", "#FFDCC2", 4)
        + face(50, 22, 0.86)
    )


def anatomy():
    """The hub's own mascot: a friendly anatomy model."""
    return svg(
        body("M50 4 Q68 4 68 20 Q68 30 60 34 Q86 38 86 58 v18 q0 8-10 8 h-4 L70 96 H30 L28 84 h-4 "
             "q-10 0-10-8 V58 Q14 38 40 34 Q32 30 32 20 Q32 4 50 4Z", BONE)
        + '<path d="M34 50 h32M30 62 h40M34 74 h32M50 44 v40" stroke="' + OUTLINE
        + '" stroke-width="3" stroke-linecap="round" opacity=".5"/>'
        + shine("M30 44 Q30 36 38 34", BONE_HI, 4)
        + face(50, 18, 0.82)
    )


# ---------- more organs and objects, for the condition quizzes ----------

def thyroid():
    return svg(
        body("M50 30 Q44 20 30 20 Q10 20 10 44 Q10 66 30 72 Q46 76 48 56 L48 44 "
             "L52 44 L52 56 Q54 76 70 72 Q90 66 90 44 Q90 20 70 20 Q56 20 50 30Z", "#C57BD6")
        + shine("M20 38 Q24 28 34 26", "#E9C4F2")
        + '<path d="M48 44 h4" stroke="' + OUTLINE + '" stroke-width="3"/>'
        + face(50, 50, 0.9)
    )


def adrenal():
    return svg(
        body("M26 86 Q10 78 10 58 Q10 36 28 32 Q44 30 48 46 Q52 64 44 78 Q38 90 26 86Z", "#8E5FC0")
        + body("M24 34 Q18 18 34 14 Q50 12 54 24 Q56 32 46 34 Q34 36 24 34Z", "#F7C948")
        + shine("M18 52 Q20 42 28 38", "#C9A6E8")
        + face(30, 62, 0.86)
    )


def pancreas():
    return svg(
        body("M12 56 Q10 38 30 36 Q52 34 70 44 Q90 54 94 68 Q96 80 84 80 Q70 80 58 72 "
             "Q44 64 30 66 Q14 68 12 56Z", "#F2A65A")
        + shine("M22 48 Q28 42 40 42", "#FFD9A8")
        + '<path d="M60 52 Q66 60 64 68" stroke="#C97A2E" stroke-width="3" fill="none" ' + RND + '/>'
        + face(32, 52, 0.82)
    )


def joint():
    return svg(
        thick("M40 4 L40 32", BONE, 24, 18)
        + thick("M50 70 L50 96", BONE, 22, 16)
        + body("M40 32 m-18 0 a18 18 0 1 0 36 0 a18 18 0 1 0-36 0", BONE)
        + body("M30 46 Q50 42 62 52 Q72 62 66 72 Q56 82 42 76 Q28 68 30 46Z", "#8FD9C4")
        + shine("M34 54 Q40 50 48 52", "#CFF2E7", 4)
        + face(48, 62, 0.82)
    )


def skin():
    return svg(
        body("M14 20 h72 q8 0 8 8 v44 q0 8-8 8 h-72 q-8 0-8-8 v-44 q0-8 8-8Z", "#F3BE97")
        + '<path d="M6 60 h88" stroke="' + OUTLINE + '" stroke-width="3"/>'
        + '<rect x="6" y="60" width="88" height="20" rx="0" fill="#F7D7A8" opacity=".0"/>'
        + '<path d="M18 68 q6-6 12 0 t12 0 t12 0 t12 0 t12 0" stroke="#D9915F" stroke-width="3" fill="none" ' + RND + '/>'
        + '<circle cx="26" cy="34" r="5" fill="#E8604F" stroke="' + OUTLINE + '" stroke-width="2.5"/>'
        + '<circle cx="76" cy="40" r="4" fill="#E8604F" stroke="' + OUTLINE + '" stroke-width="2.5"/>'
        + shine("M16 30 Q18 24 26 23", "#FFDCC2", 4)
        + face(50, 40, 0.9)
    )


def uterus():
    return svg(
        thick("M28 34 Q12 26 6 12", "#E07FA8", 9, 5)
        + thick("M72 34 Q88 26 94 12", "#E07FA8", 9, 5)
        + body("M6 12 m-8 0 a8 8 0 1 0 16 0 a8 8 0 1 0-16 0", "#F5A9C8", 2.6)
        + body("M94 12 m-8 0 a8 8 0 1 0 16 0 a8 8 0 1 0-16 0", "#F5A9C8", 2.6)
        + body("M30 30 Q50 22 70 30 Q82 44 78 64 Q72 86 50 90 Q28 86 22 64 Q18 44 30 30Z", "#F07FA8")
        + body("M42 88 h16 v8 h-16Z", "#F07FA8", 2.6)
        + shine("M32 44 Q34 34 44 31", "#FFC2D6")
        + face(50, 56)
    )


def nerve():
    return svg(
        thick("M62 50 L96 50", "#7FC4E8", 9, 5)
        + "".join(thick("M%d %d L%d %d" % (34 + int(12 * math.cos(a)), 50 + int(12 * math.sin(a)),
                                           34 + int(30 * math.cos(a)), 50 + int(30 * math.sin(a))),
                        "#7FC4E8", 8, 4.5)
                 for a in (2.1, 2.6, 3.14, 3.7, 4.2))
        + '<circle cx="78" cy="50" r="9" fill="#F7C948" stroke="' + OUTLINE + '" stroke-width="3"/>'
        + body("M34 50 m-22 0 a22 22 0 1 0 44 0 a22 22 0 1 0-44 0", "#7FC4E8")
        + shine("M22 40 Q24 30 34 28", "#CDEBFA")
        + face(34, 50, 0.92)
    )


def scanner():
    return svg(
        body("M8 20 h84 q8 0 8 8 v44 q0 8-8 8 h-84 q-8 0-8-8 v-44 q0-8 8-8Z", "#9FB6CC")
        + '<circle cx="50" cy="50" r="26" fill="#2F3B4A" stroke="' + OUTLINE + '" stroke-width="3"/>'
        + '<circle cx="50" cy="50" r="17" fill="#EAF2F8" stroke="' + OUTLINE + '" stroke-width="2.6"/>'
        + body("M22 84 h56 v10 h-56Z", "#E6ECF2", 2.6)
        + shine("M12 32 Q14 26 22 25", "#D4E2EE", 4)
        + face(50, 50, 0.78)
    )


def xray_film():
    return svg(
        body("M14 8 h72 q8 0 8 8 v68 q0 8-8 8 h-72 q-8 0-8-8 v-68 q0-8 8-8Z", "#2F3B5A")
        + '<path d="M50 24 v46M34 34 q16 10 32 0M30 48 q20 12 40 0M34 62 q16 10 32 0" '
          'stroke="#8FB6E0" stroke-width="3.4" fill="none" ' + RND + '/>'
        + '<path d="M24 28 q-6 22 2 42M76 28 q6 22-2 42" stroke="#8FB6E0" stroke-width="3.4" fill="none" ' + RND + '/>'
        + shine("M16 20 Q18 14 26 13", "#5E7FA8", 4)
        + face(50, 50, 0.82)
    )


def probe():
    return svg(
        body("M18 86 Q6 86 6 72 Q6 56 24 40 Q42 24 56 24 Q70 24 70 38 Q70 54 52 70 Q34 86 18 86Z",
             "#7FB8E8")
        + body("M60 20 L84 6 Q92 14 86 24 L68 36Z", "#4E7FB8")
        + '<path d="M20 70 q10 2 14 10M34 56 q10 2 14 10" stroke="#4E7FB8" stroke-width="3" fill="none" ' + RND + '/>'
        + shine("M20 62 Q24 52 34 48", "#C7E2FA")
        + face(36, 58, 0.82)
    )


# slug -> (how it is drawn, alt text). A string means "take Mergeon's own drawing".
QUIZZES = {
    "anatomy": (anatomy, "a friendly anatomy model"),
    "brain": ("brain", "a smiling brain"),
    "eye": ("eye", "a friendly eye"),
    "heart": ("heart", "a smiling heart"),
    "lungs": ("lungs", "a pair of smiling lungs"),
    "digestive-system": ("stomach", "a smiling stomach"),
    "skull": (skull, "a cheerful skull"),
    "muscles": (muscles, "a flexing muscle"),
    "bones": (bones, "a cheerful bone"),
    "spine": (spine, "a smiling spine"),
    "cranial-nerves": (cranial_nerves, "a brain trailing its nerves"),
    "circle-of-willis": (circle_of_willis, "a ring of arteries"),
    "coronary-arteries": (coronary_arteries, "a heart with its coronary arteries"),
    "ear": (ear, "a smiling ear"),
    "head-and-neck": (head_and_neck, "a friendly head and neck"),
    "upper-limb": (upper_limb, "a smiling arm"),
    "lower-limb": (lower_limb, "a smiling leg"),
    "dermatomes": (dermatomes, "a torso in dermatome bands"),
    # the condition and skill quizzes (18 Dec 2026, owner)
    "thyroid": (thyroid, "a smiling thyroid gland"),
    "adrenal": (adrenal, "an adrenal gland on its kidney"),
    "pancreas": (pancreas, "a smiling pancreas"),
    "joint": (joint, "a smiling joint"),
    "skin": (skin, "a patch of skin"),
    "uterus": (uterus, "a smiling uterus"),
    "nerve": (nerve, "a smiling nerve cell"),
    "scanner": (scanner, "a friendly scanner"),
    "xray-film": (xray_film, "a chest X-ray"),
    "probe": (probe, "an ultrasound probe"),
    "microbe": ("microbe", "a smiling microbe"),
    "blood-drop": ("blood-drop", "a smiling blood drop"),
    "liver": ("liver", "a smiling liver"),
    "kidney": ("kidney", "a smiling kidney"),
    "bladder": ("bladder", "a smiling bladder"),
    "gallbladder": ("gallbladder", "a smiling gallbladder"),
    "stomach": ("stomach", "a smiling stomach"),
}


# ---------- which mascot each quiz page gets (18 Dec 2026, owner) ----------
# Mergeon's own organ first, then one of the site's traditional mascots where it fits,
# then one of the drawings above. A traditional mascot is given as "site:<name>".
QUIZ_PAGES = {
    # --- the organ or structure is the subject: use the drawing ---
    "high-alt-quiz": "liver", "fatty-liver-quiz": "liver", "haemochromatosis-quiz": "liver",
    "wilson-disease-quiz": "liver",
    "kidney-function-quiz": "kidney", "kidney-stones-quiz": "kidney", "uti-quiz": "bladder",
    "ibs-quiz": "stomach", "coeliac-disease-quiz": "stomach",
    "heart-attack-quiz": "heart", "atrial-fibrillation-quiz": "heart",
    "high-blood-pressure-quiz": "heart",
    "asthma-quiz": "lungs", "copd-quiz": "lungs", "sarcoidosis-quiz": "lungs",
    "hypothyroidism-quiz": "thyroid", "high-tsh-quiz": "thyroid",
    "addisons-disease-quiz": "adrenal", "cushings-syndrome-quiz": "adrenal",
    "type-2-diabetes-quiz": "pancreas",
    "eczema-quiz": "skin", "psoriasis-quiz": "skin", "shingles-quiz": "skin",
    "pcos-quiz": "uterus", "endometriosis-quiz": "uterus", "perimenopause-quiz": "uterus",
    "infectious-diseases-quiz": "microbe",
    "x-ray-quiz": "xray-film", "ultrasound-quiz": "probe",
    "ct-quiz": "scanner", "nuclear-medicine-quiz": "scanner",
    "ehlers-danlos-syndrome-quiz": "joint",
    # --- a whole field or kind of work is the subject: the cast member who hosts it ---
    "stroke-quiz": "site:neurology",              # Nalu, neurology
    "migraine-quiz": "site:neurology",
    "multiple-sclerosis-quiz": "site:neurology",
    "huntingtons-disease-quiz": "site:neurology",
    "guillain-barre-syndrome-quiz": "site:neurology",
    "myasthenia-gravis-quiz": "site:neurology",
    "gout-quiz": "site:ortho",                    # Hugo, orthopaedics and bone
    "osteoporosis-quiz": "site:ortho",
    "adhd-quiz": "site:mentalhealth",             # Otto, mental health
    "sleep-apnoea-quiz": "site:sleep",            # Kip, sleep
    "first-aid-quiz": "site:emergency",           # Zola, emergency and first aid
    "vitamin-d-quiz": "site:nutrition",           # Fig, nutrition and diet
    "pots-quiz": "site:layla",                    # Layla, pacing and fatigue
    "pharmacology-quiz": "site:medicines",        # Yuki, medicines
    "off-label-medicines-quiz": "site:medicines",
    "dosage-calculation-quiz": "site:medicines",
    "mri-quiz": "site:opacitis",                  # Lumo, reading scans
    "ecg-quiz": "site:arrhythmix",                # Riff, the ECG heart
    "medical-terminology-quiz": "site:morphemia",  # Bea, word building
    "medical-abbreviations-quiz": "site:wordemic",  # Vira, the word germ
    "atypical-presentations-quiz": "site:dx",     # Dex, GP diagnostician
    "physiology-quiz": "anatomy",
    "lupus-quiz": "site:zebritis",                # Ziggy, the rare ones
    "marfan-syndrome-quiz": "site:zebritis",
    "kawasaki-disease-quiz": "site:zebritis",
    # --- blood tests are Ruby's beat ---
    "anaemia-quiz": "site:panelysis", "low-ferritin-quiz": "site:panelysis",
    "low-b12-quiz": "site:panelysis", "high-cholesterol-quiz": "site:panelysis",
    "high-potassium-quiz": "site:panelysis",
}

# the cast, as the mascots page introduces them
SITE_ALT = {
    "neurology": "Nalu, the neurology hammerhead", "ortho": "Hugo, the orthopaedics dog",
    "mentalhealth": "Otto, the mental health mascot", "sleep": "Kip, the sleep koala",
    "emergency": "Zola, the emergency mascot", "nutrition": "Fig, the nutrition hedgehog",
    "layla": "Layla, the pacing and fatigue sloth", "medicines": "Yuki, the medicines mascot",
    "opacitis": "Lumo, the see-through jellyfish", "arrhythmix": "Riff, a heart with headphones",
    "morphemia": "Bea, the nurse bee", "wordemic": "Vira, the word germ",
    "dx": "Dex, the fox detective", "zebritis": "Ziggy, the rare-diagnosis zebra",
    "panelysis": "Ruby, the blood-drop vampire", "dental": "Kiri, the dental shark",
    "exercises": "Jett, the exercise kangaroo", "research": "Mei, the lab mouse",
}


def draw_all(force):
    borrowed = from_mergeon()
    os.makedirs(OUT, exist_ok=True)
    made = kept = 0
    for slug in sorted(QUIZZES):
        how = QUIZZES[slug][0]
        path = os.path.join(OUT, slug + ".svg")
        if os.path.exists(path) and not force:
            kept += 1
            continue
        art = borrowed[how] if isinstance(how, str) else how()
        open(path, "w", encoding="utf-8").write(art)
        made += 1
    n_b = sum(1 for v in QUIZZES.values() if isinstance(v[0], str))
    print("quiz_mascots: %d written, %d already there (%d of Mergeon's own, %d drawn to match)"
          % (made, kept, n_b, len(QUIZZES) - n_b))


# ---------- putting them on the pages ----------

def _img(slug, cls, size):
    return ('<img class="%s" src="/assets/mascots/quiz/%s.svg" width="%d" height="%d" '
            'alt="%s" loading="lazy" decoding="async">' % (cls, slug, size, size, QUIZZES[slug][1]))


def _hero(html, slug):
    if "mw-sec-hero" in html:
        return html, False
    m = re.search(r"<h1([^>]*)>(.*?)</h1>", html, re.S)
    if not m:
        return html, False
    hero = ('<div class="mw-sec-hero" style="display:flex;align-items:center;gap:12px;margin:8px 0 4px">'
            + _img(slug, "mw-qm-hero", 64)
            + '<h1%s style="margin:0">%s</h1></div>' % (m.group(1), m.group(2)))
    return html[:m.start()] + hero + html[m.end():], True


def pages():
    hub = os.path.join(ROOT, "anatomy-quiz", "index.html")
    html = open(hub, encoding="utf-8").read()
    html, hero_done = _hero(html, "anatomy")
    n = [0]

    def card(m):
        slug = m.group(1).strip("/").split("/")[-1]
        if slug not in QUIZZES:
            return m.group(0)
        n[0] += 1
        return '<li><a href="%s">%s<b>' % (m.group(1), _img(slug, "qk-cm", 44))

    html = re.sub(r'<li><a href="(/anatomy-quiz/[a-z-]+/)"><b>', card, html)
    open(hub, "w", encoding="utf-8").write(html)
    print("quiz_mascots: hub hero %s, %d card mascot(s)"
          % ("added" if hero_done else "already there", n[0]))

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
    print("quiz_mascots: %d anatomy page(s) given a mascot" % done)

    # every other quiz page
    done = skipped = 0
    for slug, who in sorted(QUIZ_PAGES.items()):
        f = os.path.join(ROOT, slug, "index.html")
        if not os.path.exists(f):
            print("  no page for " + slug)
            continue
        html = open(f, encoding="utf-8").read()
        if "mw-sec-hero" in html:
            skipped += 1
            continue
        m = re.search(r"<h1([^>]*)>(.*?)</h1>", html, re.S)
        if not m:
            skipped += 1
            continue
        if who.startswith("site:"):
            name = who[5:]
            img = ('<img class="mw-qm-hero" src="/assets/mascots/%s.svg" width="64" height="64" '
                   'alt="%s" loading="lazy" decoding="async">' % (name, SITE_ALT.get(name, "")))
        else:
            img = _img(who, "mw-qm-hero", 64)
        hero = ('<div class="mw-sec-hero" style="display:flex;align-items:center;gap:12px;margin:8px 0 4px">'
                + img + '<h1%s style="margin:0">%s</h1></div>' % (m.group(1), m.group(2)))
        open(f, "w", encoding="utf-8").write(html[:m.start()] + hero + html[m.end():])
        done += 1
    print("quiz_mascots: %d quiz page(s) given a mascot, %d already had one" % (done, skipped))

    # keep the cards on /quizzes/ showing the same mascot as the page they open
    f = os.path.join(ROOT, "quizzes", "index.html")
    html = open(f, encoding="utf-8").read()
    n = [0]

    def sync(m):
        slug = m.group(1).strip("/")
        if slug.startswith("anatomy-quiz/"):
            who = slug.split("/", 1)[1]
            if who not in QUIZZES:
                return m.group(0)
        else:
            who = "anatomy" if slug == "anatomy-quiz" else QUIZ_PAGES.get(slug)
        if not who:
            return m.group(0)
        if who.startswith("site:"):
            src, alt = "/assets/mascots/%s.svg" % who[5:], SITE_ALT.get(who[5:], "")
        else:
            src, alt = "/assets/mascots/quiz/%s.svg" % who, QUIZZES[who][1]
        if m.group(2) == src:
            return m.group(0)
        n[0] += 1
        return ('<a class="dh-c" href="%s"><img src="%s" width="48" height="48" alt="%s" loading="lazy">'
                % (m.group(1), src, alt))

    html = re.sub(r'<a class="dh-c" href="(/[a-z0-9-]+/(?:[a-z0-9-]+/)?)"><img src="(/assets/mascots/[a-z0-9/-]+\.svg)"[^>]*>',
                  sync, html)
    open(f, "w", encoding="utf-8").write(html)
    print("quiz_mascots: %d card(s) on /quizzes/ brought into line" % n[0])


def main():
    draw_all("--force" in sys.argv)
    if "--pages" in sys.argv:
        pages()


if __name__ == "__main__":
    main()
