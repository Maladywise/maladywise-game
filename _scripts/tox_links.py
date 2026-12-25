# -*- coding: utf-8 -*-
"""Give every Toxiquest answer an onward link, and report what is still generic.

25 Dec 2026 (owner): "for all toxiquest answers, create a fact sheet and link, include litfl
or similar tox resource". There are 175 unique answers and only 13 have a Malady Wise page,
so the fact sheets are a long job. This builds the link layer now so every answer is useful
today, and is the place to upgrade each entry as sheets get written.

Link precedence per answer:
  1. a Malady Wise fact sheet, matched the same way Dxtective answers are matched
  2. a LITFL page listed in SPECIFIC below
  3. the LITFL Toxicology Library section for that kind of agent

Only URLs that have been confirmed to exist go in SPECIFIC. This session could not reach
litfl.com to check candidates (the workspace allowlist refuses it) and guessed slugs would
mostly 404, so SPECIFIC starts small and deliberately. Run with --report to see coverage.
"""
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import answer_links as al  # noqa: E402

LIB = "https://litfl.com/tox-library/"
TOXICANTS = LIB + "toxicants/"   # drugs, chemicals, gases, metals
TOXINS = LIB + "toxins/"         # envenoming: snakes, spiders, marine, plants, fungi

# Confirmed to exist. Add to this as links are checked, one at a time.
SPECIFIC = {}

# 25 Dec 2026: answers whose subject we already cover under another name. Checked that each
# target exists and genuinely covers the agent, so these need an alias rather than a new sheet.
OURS = {
    "Irukandji": "/irukandji-syndrome/",
    "Box jellyfish": "/marine-stings/",
    "Bluebottle": "/marine-stings/",
    "Blue-ringed octopus": "/marine-stings/",
    "Stonefish": "/marine-stings/",
    "Lionfish": "/marine-stings/",
    "Sea urchin": "/marine-stings/",
    "Stingray": "/marine-stings/",
    "Cone snail": "/marine-stings/",
    "Fentanyl patch": "/medicines/opioids/",
    "Long-acting oxycodone": "/medicines/opioids/",
    "Redback spider": "/bites-and-stings/",
    "White-tailed spider": "/bites-and-stings/",
    "Funnel-web spider": "/bites-and-stings/",
    "Jack jumper ant": "/bites-and-stings/",
    "Paralysis tick": "/bites-and-stings/",
    # 25 Dec 2026: ten new tox sheets, each written to cover a cluster of answers
    # rather than one case, so the sheet earns its keep across the bank.
    "Eastern brown snake": "/snake-bite/",
    "Mulga (king brown) snake": "/snake-bite/",
    "Mulga snake": "/snake-bite/",
    "Red-bellied black": "/snake-bite/",
    "Taipan": "/snake-bite/",
    "Tiger snake": "/snake-bite/",
    "Sea snake": "/snake-bite/",
    "Death cap": "/mushroom-poisoning/",
    "Fly agaric": "/mushroom-poisoning/",
    "False morel": "/mushroom-poisoning/",
    "Webcap": "/mushroom-poisoning/",
    "Common ink cap": "/mushroom-poisoning/",
    "Oleander": "/cardiac-glycoside-poisoning/",
    "Foxglove": "/cardiac-glycoside-poisoning/",
    "Lily of the valley": "/cardiac-glycoside-poisoning/",
    "Cane toad": "/cardiac-glycoside-poisoning/",
    "Digoxin": "/cardiac-glycoside-poisoning/",
    "Antifreeze": "/toxic-alcohol-poisoning/",
    "Cheap cocktails": "/toxic-alcohol-poisoning/",
    "Hand sanitiser": "/toxic-alcohol-poisoning/",
    "Camp stove": "/toxic-alcohol-poisoning/",
    "Lemonade bottle": "/toxic-alcohol-poisoning/",
    "Drain cleaner": "/caustic-ingestion/",
    "Rust remover": "/caustic-ingestion/",
    "Wheel cleaner": "/caustic-ingestion/",
    "Button battery": "/caustic-ingestion/",
    "Iodine": "/caustic-ingestion/",
    "Angel\u2019s trumpet": "/anticholinergic-syndrome/",
    "Deadly nightshade": "/anticholinergic-syndrome/",
    "Thornapple": "/anticholinergic-syndrome/",
    "Diphenhydramine": "/anticholinergic-syndrome/",
    "Organophosphate": "/organophosphate-poisoning/",
    "Organophosphate insecticide": "/organophosphate-poisoning/",
    "Insecticide concentrate": "/organophosphate-poisoning/",
    "Bitter cassava": "/cyanide-poisoning/",
    "Apricot kernels": "/cyanide-poisoning/",
    "Smoke inhalation": "/cyanide-poisoning/",
    "Exhaust fumes": "/carbon-monoxide-poisoning/",
    "Carbon monoxide": "/carbon-monoxide-poisoning/",
    "Serotonin toxicity": "/serotonin-toxicity/",
    "Tramadol": "/serotonin-toxicity/",
    "Nerve block catheter": "/local-anaesthetic-toxicity/",
    "Benzocaine or prilocaine spray": "/local-anaesthetic-toxicity/",
}

# Answers that are envenoming or a natural toxin rather than a drug or chemical.
NATURAL = re.compile(
    r"snake|spider|taipan|adder|octopus|jellyfish|bluebottle|irukandji|stonefish|lionfish|"
    r"stingray|sea urchin|cone snail|scorpion|ant|tick|platypus|toad|pufferfish|shellfish|"
    r"coral trout|tuna|scombroid|mushroom|morel|ink cap|fly agaric|death cap|webcap|"
    r"foxglove|oleander|hemlock|monkshood|aconite|nightshade|yew|crocus|daffodil|lily|"
    r"castor|cassava|ackee|elderberr|rhubarb|potato|kidney bean|apricot kernel|nutmeg|"
    r"cycad|hogweed|dieffenbachia|thornapple|angel|comfrey|liquorice|star anise|honey|"
    r"wintergreen|eucalyptus|seal|polar bear|star fruit|mulga|brown|tiger|redback|funnel-web|"
    r"white-tailed|jack jumper", re.I)


def answers():
    o = json.load(io.open(os.path.join(ROOT, "toxiquest", "bank.json"), encoding="utf-8"))
    return sorted(set(v.get("answer", "") for v in o["cases"].values() if v.get("answer")))


def link_for(a, pages):
    url = OURS.get(a) or al.ALIAS.get(a) or pages.get(al.norm(a))
    if url:
        return url, "sheet"
    if a in SPECIFIC:
        return SPECIFIC[a], "litfl"
    return (TOXINS if NATURAL.search(a) else TOXICANTS), "library"


def main():
    pages = al.page_names()
    out, kinds = {}, {"sheet": 0, "litfl": 0, "library": 0}
    for a in answers():
        url, kind = link_for(a, pages)
        out[a] = {"u": url, "k": kind}
        kinds[kind] += 1

    p = os.path.join(ROOT, "toxiquest", "links.json")
    io.open(p, "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, indent=0, sort_keys=True))
    print("tox_links: %d answers | own fact sheet %d | named LITFL page %d | library section %d"
          % (len(out), kinds["sheet"], kinds["litfl"], kinds["library"]))
    if "--report" in sys.argv:
        print("\nstill on a generic library link (need a fact sheet or a checked LITFL URL):")
        for a, v in sorted(out.items()):
            if v["k"] == "library":
                print("  ", a)


if __name__ == "__main__":
    main()
