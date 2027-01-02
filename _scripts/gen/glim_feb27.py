#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Glimpsis, February 2027. Every image from the CDC Public Health Image Library.

2 Jan 2027. Wikimedia has refused image downloads from this workspace since 29 Dec (429 on
Special:FilePath, 400 on upload.wikimedia.org) and still does, which is why Glimpsis and
Opacitis were paused. wwwn.cdc.gov answers fine, and PHIL is public domain and was always
Glimpsis's first-choice source, so the month is written entirely from CDC.

Candidates were harvested with _scripts/phil_find.py, then every one was looked at before it
was chosen. Rejected on looking: mumps (PHIL 130) and an atretic ear (2636), both a child's
face that no crop saved; tetanus (1657), where the sign IS the face; inguinal lymphadenitis
(355), pubic area; a Chagas child (2617). Five more were cropped tighter after the first pass
still showed too much of an adult face.

    python3 _scripts/gen/glim_feb27.py          check only
    python3 _scripts/gen/glim_feb27.py --write  write glimpsis/puzzles/2027-02.json
"""
import datetime
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "glimpsis", "puzzles", "2027-02.json")
SRC = os.path.join(ROOT, "glimpsis", "img")
STAGE = "/tmp/phil/out"
START_NUMBER = 100
PHIL = "https://wwwn.cdc.gov/phil/Details.aspx?pid=%d"
DAYS = []


def day(date, pid, cropped, title, context, answer, wrong, hints, why, assoc, pearl, alt):
    DAYS.append({
        "date": date, "number": 0, "difficulty": "",
        "title": title, "context": context, "question": "What's the diagnosis?",
        "img": {"url": "img/%s.jpg" % date, "source": "CDC Public Health Image Library",
                "page": PHIL % pid, "author": "CDC" + (" (cropped)" if cropped else ""),
                "licence": "Public domain", "licence_url": "", "alt": alt},
        "answer": answer, "wrong": list(wrong), "hints": list(hints),
        "why": why, "assoc": list(assoc), "pearl": pearl})


day("2027-02-01", 1573, False, "Back again before the exam",
    "A 24-year-old woman with a tingling, burning patch on her lower lip that has flared three times this year, always when she is run down.",
    "Herpes labialis",
    ["Angular cheilitis", "Impetigo", "Aphthous ulcer", "Perioral dermatitis", "Squamous cell carcinoma of the lip"],
    ["A crop of small blisters on one spot of the lip, in the same place every time.",
     "Tingling comes first, hours before anything is visible."],
    "A tight cluster of small vesicles on a red base at the vermilion border of the lower lip, slightly off-centre.",
    ["Herpes simplex virus type 1", "Prodromal tingling", "Ultraviolet light as a trigger", "Eczema herpeticum"],
    "Around two-thirds of people under 50 carry HSV-1, most without ever getting a cold sore. Antiviral cream barely helps once blisters appear; oral antivirals shorten an attack by about a day, and only if started in the tingling stage. The useful advice is sunscreen on the lip for people whose attacks follow sun exposure.",
    "A close view of lips, with a cluster of small blisters on a reddened patch of the lower lip.")

day("2027-02-02", 2843, True, "The eye that would not open",
    "A 31-year-old woman with a red, swollen eyelid and fever, two days after what she thought was a blocked sinus.",
    "Orbital cellulitis",
    ["Preseptal cellulitis", "Allergic angio-oedema", "Acute dacryocystitis", "Herpes zoster ophthalmicus", "Chalazion"],
    ["Swelling and redness around one eye in someone who is systemically unwell.",
     "The sinus next door is the usual source, and the question that decides management is whether the eye itself moves."],
    "Marked periorbital swelling and erythema closing one eye, in a febrile patient.",
    ["Ethmoid sinusitis", "Painful or restricted eye movements", "Proptosis", "Urgent CT and intravenous antibiotics"],
    "Preseptal and orbital cellulitis can look identical from outside. What separates them is behind the septum: pain on eye movement, restricted movement, proptosis or changed colour vision mean orbital, which needs admission, intravenous antibiotics and a CT. Children are at higher risk because the ethmoid sinus wall is paper-thin.",
    "A close view of one eye, swollen shut, with red, tense, puffy skin of the lid and surrounding area.")

day("2027-02-03", 1264, False, "Rings on both palms",
    "A 28-year-old man with a symmetrical rash on both palms that appeared a week after a cold sore, each spot with a darker centre.",
    "Erythema multiforme",
    ["Secondary syphilis", "Hand, foot and mouth disease", "Palmar psoriasis", "Dyshidrotic eczema", "Rocky Mountain spotted fever"],
    ["Round lesions with rings, in the same places on both hands.",
     "The commonest trigger is a virus that had already announced itself on this man's lip."],
    "Symmetrical round, raised lesions on both palms, several with a concentric target appearance.",
    ["Herpes simplex virus", "Mycoplasma pneumoniae", "Target lesions", "Mucosal involvement in the major form"],
    "Erythema multiforme is driven by herpes simplex in most adult cases, not by drugs, and it recurs with the cold sores. The true target lesion has three zones: a dusky centre, a pale ring and a red outer rim. Widespread skin loss with mucosal involvement is a different and far more serious disease, and belongs to the Stevens-Johnson and toxic epidermal necrolysis spectrum.",
    "Both palms held up, covered in round, raised pink lesions, several with ring-like centres.")

day("2027-02-04", 2214, False, "Faint spots, high fever",
    "A 26-year-old returning from three weeks in South Asia with a fever that climbs each evening, headache and constipation, now with a few pale pink spots on the abdomen.",
    "Typhoid fever",
    ["Dengue", "Measles", "Acute HIV seroconversion", "Meningococcal septicaemia", "Secondary syphilis"],
    ["A handful of faint, salmon-coloured spots on the trunk, easy to miss on first look.",
     "Fever that steps up over days, with a relatively slow pulse, after travel."],
    "Sparse, faint pink macules scattered over the abdomen and lower chest of a febrile patient.",
    ["Salmonella Typhi", "Rose spots", "Relative bradycardia", "Blood culture and bone marrow culture"],
    "Rose spots appear in under half of typhoid cases and fade in a few days, and they are genuinely hard to see on darker skin, which is one reason the diagnosis is missed. Blood cultures are positive in about 60 per cent in the first week; the Widal test is unreliable enough that most guidelines have abandoned it. Growing resistance now shapes antibiotic choice in South Asia.",
    "The abdomen and lower chest of a patient lying in bed, with a few faint pink spots on the skin.")

day("2027-02-05", 2038, False, "Sore joints and a few odd spots",
    "A 24-year-old woman with fever, a painful swollen wrist and a handful of tender spots on the limbs, a fortnight after a new sexual partner.",
    "Disseminated gonococcal infection",
    ["Acute rheumatic fever", "Reactive arthritis", "Meningococcaemia", "Septic arthritis from Staphylococcus aureus", "Erythema nodosum"],
    ["A few scattered tender spots on the limbs, with painful joints and tenosynovitis.",
     "The organism is commoner in the genital tract than anywhere else, and the skin lesions are sparse and easy to miss."],
    "A solitary pustular lesion with surrounding erythema over the knee of a febrile patient with arthritis.",
    ["Neisseria gonorrhoeae", "Arthritis-dermatitis syndrome", "Tenosynovitis", "Nucleic acid testing of all sites"],
    "Disseminated gonococcal infection is the commonest cause of septic arthritis in sexually active young adults, and the rash gives it away: only five to forty scattered lesions in total, typically pustular on a red base, on the limbs rather than the trunk. Blood cultures are often negative, so swab or NAAT every site, including throat and rectum.",
    "A knee with a single raised pustular spot surrounded by a ring of darker, inflamed skin.")
day("2027-02-06", 1343, False, "A blister that wanted water",
    "A 34-year-old man from a village with no piped water, with a burning blister on the lower leg that eased when he stood in the pond.",
    "Dracunculiasis",
    ["Cutaneous larva migrans", "Tropical ulcer", "Mycetoma", "Buruli ulcer", "Chronic venous ulcer"],
    ["A blister on the lower leg that stings until it is put in water.",
     "Something white and thread-like emerges from the wound over days."],
    "A lesion on the lower leg with a blister and a thread-like worm emerging, in someone standing at a water source.",
    ["Dracunculus medinensis", "Guinea worm", "Copepods in drinking water", "Near-eradication"],
    "Guinea worm disease is close to eradicated: from about 3.5 million cases a year in the mid-1980s to a handful worldwide now. There is no drug and no vaccine. It was beaten with cloth filters, teaching people not to wade into drinking water when a worm is emerging, and winding the worm out a few centimetres a day on a stick, which is probably the oldest treatment still in use.",
    "A person's lower leg at the edge of a water source, with a wound and a fine pale thread emerging from it.")

day("2027-02-07", 342, True, "Puffy eyes and aching muscles",
    "A 38-year-old woman with swelling around both eyes, muscle pain and diarrhoea a fortnight after a family meal of home-cured pork.",
    "Trichinellosis",
    ["Nephrotic syndrome", "Dermatomyositis", "Angio-oedema", "Acute glomerulonephritis", "Thyroid eye disease"],
    ["Both eyelids are puffy, and the muscles ache more than the illness seems to justify.",
     "The blood film holds the clue: a striking rise in one white cell line, after undercooked pork."],
    "Marked swelling of both upper and lower eyelids, with the skin tight and oedematous around both eyes.",
    ["Trichinella spiralis", "Eosinophilia", "Undercooked pork or game", "Raised creatine kinase"],
    "Periorbital oedema plus myalgia plus eosinophilia is close to diagnostic of trichinellosis. Eosinophils can reach 50 per cent or more, and the creatine kinase rises as larvae encyst in muscle. Freezing pork kills Trichinella spiralis, but the Arctic species in bear and walrus meat survives freezing, which is why outbreaks still occur in the far north.",
    "A close view of both eyes, the upper and lower lids markedly swollen and the skin stretched.")

day("2027-02-08", 1266, False, "Ten days into the new tablet",
    "A 52-year-old woman with a widespread red rash over the trunk and arms, ten days after starting a new medicine, with no fever and no blisters.",
    "Drug eruption",
    ["Scarlet fever", "Viral exanthem", "Acute graft-versus-host disease", "Toxic shock syndrome", "Pityriasis rosea"],
    ["A widespread red rash over the trunk, looking almost like sunburn.",
     "The timing is the clue: about a week to ten days after a new medicine was started."],
    "Widespread confluent erythema across the trunk and upper limbs, without blistering or skin loss.",
    ["Maculopapular drug eruption", "Onset 7 to 14 days after a new drug", "DRESS syndrome", "Stopping the culprit"],
    "A simple maculopapular drug eruption is the commonest drug reaction and settles when the drug stops. The features that change everything are fever, facial swelling, tender skin, blisters, mucosal involvement, lymphadenopathy or a rising eosinophil count, which point to DRESS or the Stevens-Johnson spectrum and make it an emergency rather than a nuisance.",
    "The trunk of a patient lying down, the skin diffusely reddened.")

day("2027-02-09", 3184, False, "Sore throat, no cough",
    "A 9-year-old with a sore throat, fever and no cough, whose palate shows tiny red spots.",
    "Streptococcal pharyngitis",
    ["Infectious mononucleosis", "Herpangina", "Viral pharyngitis", "Kawasaki disease", "Acute HIV seroconversion"],
    ["Tiny red pinpoint spots on the soft palate, with a red, swollen throat and no cough.",
     "The bacterium behind it is the reason we still worry about rheumatic fever."],
    "A red, oedematous oropharynx with scattered petechiae across the soft palate.",
    ["Group A Streptococcus", "Palatal petechiae", "Centor criteria", "Acute rheumatic fever"],
    "Palatal petechiae, tender anterior neck nodes, fever and absence of cough are the classic pointers, but even all four together are only about 50 per cent predictive, so testing beats guessing. In populations with high rates of acute rheumatic fever, including Aboriginal and Torres Strait Islander communities, the threshold for treating is deliberately much lower.",
    "The inside of an open mouth, the throat red and swollen, with tiny red spots across the soft palate.")

day("2027-02-10", 1620, False, "Three weeks of feeling wrung out",
    "A 19-year-old student with weeks of fatigue, a sore throat and big neck glands, whose palate is covered in small red spots.",
    "Infectious mononucleosis",
    ["Streptococcal pharyngitis", "Acute HIV seroconversion", "Cytomegalovirus infection", "Herpangina", "Oral lichen planus"],
    ["A spotty palate with a sore throat in a teenager who has been exhausted for weeks.",
     "Giving amoxicillin to this patient would produce a spectacular rash."],
    "Inflamed palatal mucosa and tongue, with a maculopapular rash across the hard palate.",
    ["Epstein-Barr virus", "Atypical lymphocytes", "Splenomegaly", "Amoxicillin rash"],
    "Glandular fever and strep throat can look identical in the mouth, which is why so many people with EBV receive amoxicillin and then develop a florid rash in up to 90 per cent of cases. The practical advice that matters is avoiding contact sport for at least a month, because the spleen can rupture; the fatigue outlasts everything else.",
    "An open mouth showing the hard palate and tongue, the palate covered in small red spots.")

day("2027-02-11", 1701, False, "Dry eyes in the dry season",
    "A 4-year-old brought in because he stops being able to see once the sun goes down, with a dry, dull patch on the white of the eye.",
    "Vitamin A deficiency",
    ["Viral conjunctivitis", "Pterygium", "Pinguecula", "Trachoma", "Vernal keratoconjunctivitis"],
    ["A dry, foamy grey patch on the conjunctiva, with night blindness.",
     "One missing nutrient explains the whole picture, and it can take a child's sight within days."],
    "A dry, lustreless conjunctiva with a raised, foamy, keratinised patch beside the cornea.",
    ["Bitot's spots", "Night blindness", "Keratomalacia", "Measles"],
    "Vitamin A deficiency is still a leading cause of preventable childhood blindness. Night blindness comes first, then Bitot's spots, then corneal drying and melting, which can destroy an eye in 48 hours. Two high-dose vitamin A capsules a year prevent it, and vitamin A given during measles cuts mortality substantially.",
    "A close view of an eye, with a dry, dull, foamy pale patch on the white of the eye beside the iris.")

day("2027-02-12", 1953, False, "A lump in the groin after the harvest",
    "A 37-year-old man with high fever, rigors and a single, exquisitely tender lump in the groin, from a rural area where rodents had been dying.",
    "Bubonic plague",
    ["Lymphogranuloma venereum", "Strangulated femoral hernia", "Tuberculous lymphadenitis", "Cat scratch disease", "Hidradenitis suppurativa"],
    ["One very tender, swollen node with red skin over it, and a high fever.",
     "Rodents were dying in the area before people became ill."],
    "A swollen, erythematous mass in the femoral and inguinal region, representing a grossly enlarged lymph node.",
    ["Yersinia pestis", "Bubo", "Flea bite", "Gentamicin or doxycycline"],
    "Plague is not history: a few thousand cases are reported worldwide each year, mostly from the Democratic Republic of the Congo, Madagascar and Peru. Untreated bubonic plague kills more than half of those infected; treated early, most survive. Pneumonic plague spreads person to person and is the form that triggers a public health emergency.",
    "The groin and upper thigh, with a swollen, reddened mass over the femoral region.")

day("2027-02-13", 3011, False, "The rose gardener's thumb",
    "A 44-year-old nursery worker with a painless firm swelling of the thumb that appeared weeks after a thorn scratch, with small lumps now tracking up the forearm.",
    "Sporotrichosis",
    ["Atypical mycobacterial infection", "Gouty tophus", "Tuberculous dactylitis", "Cutaneous leishmaniasis", "Giant cell tumour of tendon sheath"],
    ["A firm swelling at the site of a plant injury, with more lumps appearing in a line up the limb.",
     "A fungus from soil, sphagnum moss and rose thorns."],
    "A firm, non-tender swelling over the distal interphalangeal joint of the thumb.",
    ["Sporothrix schenckii", "Lymphocutaneous spread", "Rose thorns and sphagnum moss", "Itraconazole"],
    "Sporotrichosis classically marches up the limb in a line of nodules following lymphatics, a pattern shared with atypical mycobacteria, nocardia and leishmaniasis. It is slow, painless and easily mistaken for something mechanical. Itraconazole for three to six months is the usual treatment; the old potassium iodide solution still works and is still used where cost matters.",
    "A close view of a thumb against a plain blue background, with a firm swelling around the last joint.")

day("2027-02-14", 521, True, "A sore on the tongue that would not settle",
    "A 58-year-old farm worker from rural Brazil with a painful ulcer on the side of the tongue, hoarseness and weight loss over several months.",
    "Paracoccidioidomycosis",
    ["Squamous cell carcinoma of the tongue", "Tuberculous ulcer", "Syphilitic gumma", "Histoplasmosis", "Traumatic ulcer"],
    ["A chronic, painful ulcer with a granular base on the tongue, with weight loss.",
     "A fungus of South American soil, often waking up years after the person left the farm."],
    "An ulcerated, granular lesion on the lateral edge of the tongue, with surrounding mucosal inflammation.",
    ["Paracoccidioides brasiliensis", "Mulberry-like ulcers", "Rural Latin America", "Long latency"],
    "Paracoccidioidomycosis is the commonest systemic mycosis in Latin America and has a striking sex ratio: men are affected far more often, because oestrogen blocks the fungus changing into its invasive yeast form. The oral ulcers have a granular, mulberry-like base, and the disease can surface decades after someone has left the endemic area.",
    "An open mouth, with an ulcerated, granular lesion on the side of the tongue.")

day("2027-02-15", 1345, False, "A hot, tender cord",
    "A 61-year-old woman with a painful, red, swollen ankle and lower leg after a long flight, the skin warm and tender to touch.",
    "Thrombophlebitis",
    ["Cellulitis", "Ruptured Baker's cyst", "Acute gout", "Erysipelas", "Necrotising fasciitis"],
    ["A red, swollen, tender lower leg after a long period of sitting still.",
     "The problem is in the vein, not the skin."],
    "Swelling and erythema around the ankle and lower leg, with the surrounding skin tense.",
    ["Superficial vein thrombosis", "Deep vein thrombosis", "Ultrasound", "Immobility and long travel"],
    "Superficial thrombophlebitis was long treated as trivial, but up to a quarter of people with it have a deep vein thrombosis at the same time, and a proportion go on to develop one, so current guidance is to scan rather than reassure. Length matters: a thrombosed segment of 5 cm or more, or one within 3 cm of the deep system, is usually anticoagulated.",
    "A lower leg and ankle, swollen and reddened, resting on a white sheet.")

day("2027-02-16", 2862, True, "A red eye that does not hurt",
    "A 20-year-old with a painless bright red patch on the white of one eye, noticed by a friend, with normal vision and no discharge.",
    "Subconjunctival haemorrhage",
    ["Acute anterior uveitis", "Bacterial conjunctivitis", "Episcleritis", "Acute angle closure glaucoma", "Scleritis"],
    ["A sharply bounded sheet of bright red on the white of the eye, with no pain and no change in vision.",
     "It looks alarming and does nothing; it clears on its own over a fortnight."],
    "A flat, sharply demarcated area of bright red blood beneath the conjunctiva of one eye, with a clear cornea.",
    ["Epstein-Barr virus", "Valsalva, coughing and straining", "Anticoagulants", "Resolves in 10 to 14 days"],
    "A painless red eye with normal vision needs no treatment and clears in about two weeks, changing colour like a bruise. What deserves attention is the company it keeps: recurrent episodes, anticoagulation, a bleeding tendency, or trauma, where blood with no visible posterior limit can mean an orbital or skull base fracture.",
    "A close view of one eye held open, the white of the eye covered by a sheet of bright red blood.")

day("2027-02-17", 1262, True, "The tongue that turned",
    "A 66-year-old man whose tongue has turned dark and furry over a fortnight on antibiotics, with a bad taste but no pain.",
    "Black hairy tongue",
    ["Oral hairy leukoplakia", "Oral melanoacanthoma", "Pigmented fungiform papillae", "Melanoma of the tongue", "Acanthosis nigricans"],
    ["A dark, furred coating over the middle of the tongue, painless, with an odd taste.",
     "It is overgrown papillae holding pigment, not a growth, and it brushes off."],
    "The dorsum of the tongue covered by a dark brown-black, elongated, furry coating.",
    ["Elongated filiform papillae", "Antibiotics and smoking", "Poor oral hygiene", "Resolves with brushing"],
    "Black hairy tongue is harmless and alarming in equal measure. The filiform papillae fail to shed, grow up to a centimetre long and trap pigment from tobacco, coffee, tea and bacteria. Brushing the tongue, stopping the trigger and time fix it. Bismuth-containing medicines turn the tongue black too, without the fur.",
    "A tongue protruding from an open mouth, its upper surface covered by a dark brown-black furry coating.")

day("2027-02-18", 2861, False, "Spots that do not blanch",
    "A 55-year-old man with rigors and a racing pulse three days after a boil was squeezed, now with small dark spots on the lip and fingers.",
    "Bacteraemia",
    ["Idiopathic thrombocytopenic purpura", "Trauma to the lip", "Hereditary haemorrhagic telangiectasia", "Vasculitic rash of Henoch-Schonlein purpura", "Scurvy"],
    ["Small dark spots that do not fade under pressure, in someone who is systemically unwell.",
     "The primary source was a skin infection that has now spread through the blood."],
    "A petechial haemorrhage on the upper lip of a patient with a systemic staphylococcal infection.",
    ["Staphylococcus aureus", "Non-blanching petechiae", "Infective endocarditis", "Blood cultures before antibiotics"],
    "Petechiae in a febrile, unwell patient are a reason to act now rather than observe. Staphylococcus aureus bacteraemia carries a mortality of roughly 20 per cent, needs at least two weeks of intravenous antibiotics, and mandates a hunt for seeded infection, especially an echocardiogram for endocarditis. Squeezing boils on the face is how some of these start.",
    "A close view of the upper lip, with a small dark red spot on the skin just above the lip border.")

day("2027-02-19", 3160, False, "Three days after something bit in the shed",
    "A 29-year-old who felt a sharp sting while moving boxes in a dark shed, with a painful arm lesion that has turned dusky and begun to blister.",
    "Loxoscelism",
    ["Necrotising fasciitis", "Pyoderma gangrenosum", "Cutaneous anthrax", "Ecthyma gangrenosum", "Vasculitic ulcer"],
    ["A bite that became a dusky, sinking, blistering sore over a few days, more painful than it looks.",
     "The spider hides in sheds and behind furniture, and does not hunt people."],
    "A dusky, necrotic lesion with surrounding erythema and blistering on the dorsum of the forearm, days after a bite.",
    ["Loxosceles species", "Recluse spiders", "Sphingomyelinase D", "Haemolysis in the systemic form"],
    "Recluse spider venom contains sphingomyelinase D, which destroys tissue locally; most bites still heal without surgery, and early excision makes outcomes worse. The systemic form, far more common with the South American species, causes haemolysis and kidney injury and is the part that kills. Australia has no recluse population of consequence, so a 'white-tail spider necrosis' diagnosis here has repeatedly failed to stand up.",
    "The back of a forearm with a dark necrotic area, surrounding redness and a raised blister.")

day("2027-02-20", 2635, True, "A newborn's arm",
    "A newborn whose right forearm is short and curved, with the hand turned sharply towards the thumb side.",
    "Radial dysplasia",
    ["Erb's palsy", "Congenital amputation band", "Arthrogryposis", "Ulnar club hand", "Fracture at birth"],
    ["The forearm is short and bowed and the hand deviates to one side, from birth.",
     "A whole bone is missing or underdeveloped, and that finding sends you looking at the heart, kidneys and spine."],
    "A shortened, curved right forearm with the hand radially deviated, in a newborn.",
    ["Radial club hand", "VACTERL association", "Fanconi anaemia", "Holt-Oram syndrome"],
    "A missing or hypoplastic radius is rarely an isolated problem. It is a prompt to look for VACTERL association, Fanconi anaemia, which needs a chromosome breakage test before marrow failure appears, Holt-Oram syndrome with its heart defects, and thrombocytopenia with absent radius. The arm matters; what it points to matters more.",
    "A newborn's short, curved forearm and hand, the hand angled sharply to one side.")

day("2027-02-21", 2856, True, "A lump by the jaw that keeps discharging",
    "A 47-year-old man with a firm, indurated swelling in front of the ear and along the jaw, discharging small amounts of pus for months, following dental work.",
    "Actinomycosis",
    ["Tuberculous lymphadenitis", "Infected sebaceous cyst", "Parotid tumour", "Osteomyelitis of the mandible", "Squamous cell carcinoma"],
    ["A chronic, woody swelling along the jaw that discharges through the skin and keeps coming back after antibiotics.",
     "The organism lives quietly in the mouth until dental work or an injury lets it in, and the pus contains gritty yellow granules."],
    "A chronic indurated cutaneous lesion anterior to the ear, with surrounding scarring and sinus formation.",
    ["Actinomyces israelii", "Sulphur granules", "Cervicofacial disease", "Months of penicillin"],
    "Actinomycosis is the great mimic of malignancy: a firm, spreading, woody mass that crosses tissue planes and sinuses onto the skin. The gritty yellow sulphur granules in the pus are clumps of organism, not sulphur. It responds to plain penicillin, but needs months of it, because short courses let it relapse.",
    "The skin in front of an ear and over the jaw, with a raised scarred lesion and surrounding induration.")

day("2027-02-22", 2633, False, "Counting at the newborn check",
    "A newborn examined on the postnatal ward, where the midwife notes an extra digit on each foot.",
    "Polydactyly",
    ["Syndactyly", "Macrodactyly", "Amniotic band sequence", "Clinodactyly", "Overriding toes"],
    ["There are more digits than there should be, and they are present from birth.",
     "Usually an isolated finding and often familial, but worth a careful look for anything else unusual."],
    "A newborn's feet, each with an additional digit on the outer border.",
    ["Postaxial polydactyly", "Familial inheritance", "Bardet-Biedl syndrome", "Ellis-van Creveld syndrome"],
    "Polydactyly is one of the commonest congenital limb differences, occurring in roughly 1 in 500 to 1,000 births and much more often in children of African ancestry, where isolated postaxial polydactyly is usually simply familial. The old practice of tying off a digit with a thread leaves a painful nubbin and a neuroma; surgical removal gives a better result.",
    "A newborn's two feet held by adult hands, each foot with an extra small digit on the outer edge.")

day("2027-02-23", 712, True, "Three days and gone",
    "A 3-year-old with a mild fever and a fine pink rash that started on the face and spread down over a day, with tender lumps behind the ears.",
    "Rubella",
    ["Measles", "Roseola infantum", "Scarlet fever", "Slapped cheek disease", "Drug eruption"],
    ["A fine pink rash spreading head to toe, with a child who is barely unwell.",
     "The tender nodes behind the ears and at the back of the neck are the giveaway, and the real danger is to someone else entirely."],
    "A fine, discrete pink maculopapular rash over the back and trunk of a young child.",
    ["Rubella virus", "Postauricular lymphadenopathy", "Congenital rubella syndrome", "MMR vaccine"],
    "Rubella is a trivial illness in a child and a catastrophe in early pregnancy, where it causes deafness, cataracts and congenital heart disease in up to 90 per cent of first-trimester infections. Australia was verified as having eliminated endemic rubella in 2018; the cases now seen are imported, which is why checking rubella immunity before pregnancy still matters.",
    "The upper back of a small child, covered in a fine, discrete pink rash.")
day("2027-02-24", 1265, True, "A swollen cheek and a dry mouth",
    "A 79-year-old woman in hospital after surgery, with a tender, red swelling over the angle of the jaw and pus visible at the duct inside her cheek.",
    "Acute bacterial parotitis",
    ["Mumps", "Parotid tumour", "Dental abscess", "Sjogren's syndrome", "Masseter hypertrophy"],
    ["A hot, tender, one-sided swelling over the angle of the jaw in a dehydrated older patient.",
     "Pressing the gland brings pus to the duct opening inside the cheek."],
    "Swelling and overlying erythema over the right parotid region, extending to the angle of the jaw.",
    ["Staphylococcus aureus", "Dehydration and reduced salivary flow", "Stensen's duct", "Anticholinergic medicines"],
    "Acute suppurative parotitis is a disease of dry mouths: postoperative patients, the dehydrated, the frail and anyone on anticholinergics. Unlike mumps it is usually one-sided, tender and hot, with pus expressible from Stensen's duct. Rehydration, sialogogues and gland massage are as much of the treatment as the antibiotics.",
    "The cheek and jaw of an older woman in profile, with swelling and redness over the area in front of the ear.")

day("2027-02-25", 2631, False, "Shoes that never fitted",
    "A 7-year-old brought to clinic because shoes never fit properly, with a deep central cleft in both feet present since birth.",
    "Ectrodactyly",
    ["Amniotic band sequence", "Syndactyly", "Clubfoot", "Macrodactyly", "Charcot foot"],
    ["A deep V-shaped cleft running back into the foot, present from birth and usually on both sides.",
     "Often inherited, and the hands frequently show the same pattern."],
    "Both feet with a deep central cleft extending proximally, and absent central rays.",
    ["Split hand-foot malformation", "EEC syndrome", "Autosomal dominant inheritance", "Associated hearing loss"],
    "Ectrodactyly, or split hand-foot malformation, affects roughly 1 in 90,000 births and is usually autosomal dominant with variable expression, so a parent may have a far milder version. It can come with the EEC syndrome of ectrodactyly, ectodermal dysplasia and cleft lip or palate, and hearing should be tested. Walking is often surprisingly good; shoe fitting is the practical problem.",
    "Two feet on a patterned floor, each with a deep cleft running up the centre of the foot.")

day("2027-02-26", 2924, False, "A nail that never recovered",
    "A 52-year-old chef with one thickened, ridged nail and a swollen, tender nail fold, after months of wet work.",
    "Candidal nail infection",
    ["Dermatophyte onychomycosis", "Nail psoriasis", "Lichen planus of the nail", "Chronic trauma", "Subungual melanoma"],
    ["One nail thickened and ridged, with the nail fold itself swollen and sore.",
     "Constant wet work lets a yeast, not a dermatophyte, into the nail fold."],
    "A thickened, irregular, discoloured nail plate with transverse ridging and loss of the cuticle.",
    ["Candida species", "Chronic paronychia", "Wet work", "Nail clippings for culture"],
    "Dermatophytes usually invade the nail from the free edge; candida gets in at the nail fold, so the cuticle is lost and the fold is swollen and tender. It matters because terbinafine works poorly against candida while an azole works well, and nail clippings for microscopy and culture cost little and change the drug.",
    "A close view of a fingertip, the nail thickened, ridged and discoloured, with the nail fold swollen.")
day("2027-02-27", 2840, False, "A bone that got infected",
    "A 14-year-old with sickle cell disease, with fever and a painful, swollen area over the shin that has been discharging.",
    "Salmonella osteomyelitis",
    ["Staphylococcal osteomyelitis", "Vaso-occlusive crisis", "Ewing sarcoma", "Chronic venous ulcer", "Pyoderma gangrenosum"],
    ["Bone infection in a child with sickle cell disease.",
     "In sickle cell disease one particular organism causes bone infection far more often than it does in anyone else."],
    "A discharging lesion over the anterior shin of a patient with sickle cell disease and systemic salmonellosis.",
    ["Sickle cell disease", "Functional asplenia", "Bone infarction", "Blood and bone cultures"],
    "Staphylococcus aureus still causes most osteomyelitis overall, but in sickle cell disease salmonella is disproportionately common, probably because bowel infarction lets organisms in and infarcted bone gives them somewhere to settle. The hard part is that a vaso-occlusive crisis and osteomyelitis look almost identical, and the difference decides whether a child needs antibiotics or analgesia.",
    "The front of a lower leg with a raised, discharging lesion over the shin.")

day("2027-02-28", 347, False, "The test they used to do",
    "Rare Disease Day: an archive image of a forearm 20 minutes after a small injection, in a sheep farmer investigated for cysts in the liver.",
    "Hydatid disease",
    ["Tuberculin skin test reaction", "Allergic contact dermatitis", "Urticaria", "Insect bite reaction", "Cutaneous larva migrans"],
    ["A raised weal where fluid from a cyst was injected into the skin, read after minutes.",
     "The parasite cycles between dogs and sheep, and humans get in the way."],
    "A positive Casoni intradermal skin test: a raised weal on the forearm after injection of hydatid cyst fluid.",
    ["Echinococcus granulosus", "Sheep and dogs", "Casoni test, now obsolete", "Albendazole and PAIR"],
    "The Casoni test is a piece of history, abandoned because it was unreliable and risked anaphylaxis; serology and ultrasound replaced it. Hydatid disease itself has not gone: Australia still reports cases, mostly in sheep-farming areas and in wild dog and macropod cycles. Treatment is albendazole with surgery or the PAIR technique, and spilling cyst contents can cause anaphylaxis and seeding.",
    "A forearm with several raised pale weals in a row on the skin of the inner surface.")


def main():
    diff = {0: "Easy", 1: "Easy", 2: "Medium", 3: "Medium", 4: "Hard", 5: "Hard", 6: "Genius"}
    errs, seen_ans, dates = [], {}, set()
    for i, d in enumerate(DAYS):
        dd = datetime.date.fromisoformat(d["date"])
        d["number"] = START_NUMBER + i
        d["difficulty"] = diff[dd.weekday()]
        if d["date"] in dates:
            errs.append("duplicate date %s" % d["date"])
        dates.add(d["date"])
        a = d["answer"].strip().lower()
        if a in seen_ans:
            errs.append("answer twice: %s" % d["answer"])
        seen_ans[a] = d["date"]
        if len(d["wrong"]) != 5:
            errs.append("%s: %d wrong options" % (d["date"], len(d["wrong"])))
        if len(set(x.lower() for x in d["wrong"] + [d["answer"]])) != 6:
            errs.append("%s: duplicate option" % d["date"])
        if len(d["hints"]) != 2:
            errs.append("%s: %d hints" % (d["date"], len(d["hints"])))
        if not (2 <= len(d["assoc"]) <= 4):
            errs.append("%s: %d assoc" % (d["date"], len(d["assoc"])))
        for k in ("title", "context", "why", "pearl"):
            if not d[k].strip():
                errs.append("%s: empty %s" % (d["date"], k))
        low = (d["title"] + " " + d["context"] + " " + " ".join(d["hints"])).lower()
        # Words too generic to be a giveaway, or the body part the picture already shows.
        GENERIC = {"fever", "disease", "syndrome", "acute", "chronic", "bacterial", "infection",
                   "tongue", "eruption", "deficiency"}
        for w in d["answer"].lower().split():
            if len(w) > 4 and w not in GENERIC and w in low:
                errs.append("%s: answer word '%s' appears before the reveal" % (d["date"], w))
        if not os.path.exists(os.path.join(STAGE, d["date"] + ".jpg")):
            errs.append("%s: no staged image" % d["date"])
    print("%d days, %s to %s, numbers %d-%d | problems: %d"
          % (len(DAYS), DAYS[0]["date"], DAYS[-1]["date"], DAYS[0]["number"], DAYS[-1]["number"], len(errs)))
    for e in errs[:20]:
        print("  " + e)
    if errs:
        sys.exit(1)
    if "--write" in sys.argv:
        import shutil
        for d in DAYS:
            shutil.copyfile(os.path.join(STAGE, d["date"] + ".jpg"), os.path.join(SRC, d["date"] + ".jpg"))
        io.open(OUT, "w", encoding="utf-8").write(json.dumps(DAYS, ensure_ascii=False, indent=1) + "\n")
        print("written: %s and %d images" % (OUT, len(DAYS)))


main()
