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
    # 26 Dec 2026: the last answers that were falling through to a generic library link.
    # Four new cluster sheets, plus aliases where an existing page already covers it.
    "1080": "/agricultural-poisons/",
    "Paraquat": "/agricultural-poisons/",
    "Grapefruit juice": "/food-and-medicine-interactions/",
    "Star fruit juice": "/food-and-medicine-interactions/",
    "Cheese and salami board": "/food-and-medicine-interactions/",
    "Curing salt": "/food-and-medicine-interactions/",
    "Boric acid": "/home-remedy-poisoning/",
    "Colloidal silver": "/home-remedy-poisoning/",
    "Eucalyptus oil": "/home-remedy-poisoning/",
    "Platypus spur": "/bites-and-stings/",
    "Red scorpion": "/bites-and-stings/",
    "Fermented seal": "/botulism/",
    "Honey": "/botulism/",
    "Paralytic shellfish poisoning": "/seafood-toxins/",
    "Pufferfish": "/seafood-toxins/",
    "Altitude sickness": "/outdoor-exposure/",
    "Hypothermia": "/outdoor-exposure/",
    "Snow blindness": "/outdoor-exposure/",
    "Water bottles": "/outdoor-exposure/",
    "The sun": "/heatstroke/",
    "Satay skewers": "/anaphylaxis/",
    "Carprofen": "/veterinary-medicine-poisoning/",
    "Ivermectin": "/veterinary-medicine-poisoning/",
    "Tilmicosin": "/veterinary-medicine-poisoning/",
    "Permethrin": "/veterinary-medicine-poisoning/",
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
    # 25 Dec 2026: answers already covered by a page under another name. Each target was
    # checked for the toxin itself, not just the word, before being pointed here.
    "Coral trout": "/ciguatera-poisoning/",
    "Seared tuna": "/scombroid/",
    "Heat stroke": "/heatstroke/",
    "Polar bear liver": "/vitamin-a/",
    "Lead in turmeric": "/lead/",
    "Mercury cream": "/mercury/",
    "Mercury vapour": "/mercury/",
    "Nitrous oxide": "/medicines/nitrous-oxide/",
    "Paracetamol elixir": "/medicines/paracetamol/",
    "Propranolol": "/medicines/beta-blockers/",
    "Verapamil": "/medicines/calcium-channel-blockers/",
    "Warfarin plus a new antibiotic": "/medicines/blood-thinners/",
    "Rat bait": "/medicines/blood-thinners/",
    "Epsom salts": "/medicines/magnesium/",
    "Raw elderberries": "/medicines/elderberry/",
    "Soluble aspirin": "/medicines/antiplatelets/",
    # Three more cluster sheets (25 Dec 2026): plants, gases, stimulants.
    "Aconite": "/plant-poisoning/",
    "Monkshood": "/plant-poisoning/",
    "Hemlock": "/plant-poisoning/",
    "Water hemlock": "/plant-poisoning/",
    "Yew": "/plant-poisoning/",
    "Autumn crocus": "/plant-poisoning/",
    "Daffodil bulbs": "/plant-poisoning/",
    "Castor beans": "/plant-poisoning/",
    "Cycad seeds": "/plant-poisoning/",
    "Green potatoes": "/plant-poisoning/",
    "Red kidney beans": "/plant-poisoning/",
    "Unripe ackee": "/plant-poisoning/",
    "Rhubarb leaves": "/plant-poisoning/",
    "Comfrey tea": "/plant-poisoning/",
    "Japanese star anise": "/plant-poisoning/",
    "Liquorice root": "/plant-poisoning/",
    "Nutmeg": "/plant-poisoning/",
    "Strychnine": "/plant-poisoning/",
    "Wild honey": "/plant-poisoning/",
    "Giant hogweed": "/plant-poisoning/",
    "Dieffenbachia": "/plant-poisoning/",
    "Chlorine gas": "/toxic-gas-exposure/",
    "Chloramine gas": "/toxic-gas-exposure/",
    "Hydrogen sulfide": "/toxic-gas-exposure/",
    "Nitrogen dioxide": "/toxic-gas-exposure/",
    "Phosphine": "/toxic-gas-exposure/",
    "Toluene": "/toxic-gas-exposure/",
    "Zinc fume": "/toxic-gas-exposure/",
    "Cadmium fume": "/toxic-gas-exposure/",
    "Mothballs": "/toxic-gas-exposure/",
    "Lamp oil": "/toxic-gas-exposure/",
    "Cocaine": "/stimulant-toxicity/",
    "Ephedrine": "/stimulant-toxicity/",
    "Pseudoephedrine": "/stimulant-toxicity/",
    "Caffeine tablets": "/stimulant-toxicity/",
    "Pre-workout": "/stimulant-toxicity/",
    "Clenbuterol": "/stimulant-toxicity/",
    "DNP": "/stimulant-toxicity/",
    "Sibutramine": "/stimulant-toxicity/",
    "SARMs": "/stimulant-toxicity/",
    "Anabolic steroids": "/stimulant-toxicity/",
    "Adrenaline": "/stimulant-toxicity/",
    "Low sodium from water and MDMA": "/stimulant-toxicity/",
    # 26 Dec 2026: medicines and recreational sedatives.
    "Clozapine": "/medicine-overdose/",
    "Gliclazide": "/medicine-overdose/",
    "Insulin": "/medicine-overdose/",
    "Isoniazid": "/medicine-overdose/",
    "Lithium": "/medicine-overdose/",
    "Phenytoin": "/medicine-overdose/",
    "Theophylline": "/medicine-overdose/",
    "Vincristine": "/medicine-overdose/",
    "Senna": "/medicine-overdose/",
    "Potassium concentrate": "/medicine-overdose/",
    "Oil of wintergreen": "/medicine-overdose/",
    "Low-salt substitute plus medicines": "/medicine-overdose/",
    "GHB": "/recreational-sedative-toxicity/",
    "Ketamine": "/recreational-sedative-toxicity/",
    "Dextromethorphan": "/recreational-sedative-toxicity/",
    "Loperamide": "/recreational-sedative-toxicity/",
    "Nitazene": "/recreational-sedative-toxicity/",
    "Xylazine": "/recreational-sedative-toxicity/",
    "Vape liquid": "/recreational-sedative-toxicity/",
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
