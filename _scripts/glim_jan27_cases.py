# Glimpsis January 2027: one case per day, 1 to 31 January, in order.
# Difficulty comes from the weekday (see glim_jan27.py), so the cases are ordered to suit:
# Fri/Sat harder, Sunday the Genius slot, Mon/Tue the easy ones, Wed/Thu in between.
# Images are chosen and licence-checked separately by glim_find.py / glim_fetch.py.

CASES = [

    # 1 Jan (Fri, Hard)
    {"title": "White lace inside the cheek",
     "context": "A 48-year-old has had intensely itchy, flat-topped purple bumps on both wrists for two months. Asked to open her mouth, she turns out to have this.",
     "answer": "Lichen planus",
     "wrong": ["Psoriasis", "Discoid eczema", "Scabies", "Pityriasis rosea", "Granuloma annulare"],
     "hints": ["Purple, flat-topped, polygonal and itchy: the four Ps.",
               "A fine white lace pattern runs across the surface."],
     "why": "A fine white lacy network (Wickham's striae) across the inside of the cheek, the oral counterpart of the itchy violet wrist papules.",
     "assoc": ["Hepatitis C", "Certain medicines (thiazides, antimalarials, ACE inhibitors)", "Oral and nail involvement", "Autoimmune thyroid disease"],
     "pearl": "Lichen planus is the itch that is worth looking in the mouth for: the lacy white buccal pattern clinches it when the skin is ambiguous. Most cases settle within a year or two, but nail and scalp disease can scar permanently, so those deserve early referral."},

    # 2 Jan (Sat, Hard)
    {"title": "A ring on the back of the hand",
     "context": "A 30-year-old noticed a slowly spreading ring on the back of her hand. It doesn't itch, doesn't scale, and antifungal cream has done nothing.",
     "answer": "Granuloma annulare",
     "wrong": ["Tinea corporis (ringworm)", "Nummular eczema", "Erythema migrans", "Annular psoriasis", "Sarcoidosis"],
     "hints": ["A ring of firm skin-coloured bumps, with normal skin in the middle.",
               "No scale at all, which is the giveaway."],
     "why": "A ring of smooth, firm, skin-coloured to pink papules with a clear centre and, crucially, no surface scale.",
     "assoc": ["Diabetes (in the generalised form)", "Thyroid disease", "Usually no underlying cause at all"],
     "pearl": "The commonest mistake is treating it as ringworm for months. Ringworm scales and itches; granuloma annulare does neither. Localised disease usually clears by itself within two years and needs no treatment beyond reassurance."},

    # 3 Jan (Sun, Genius)
    {"title": "Blisters on the elbows that never stop itching",
     "context": "A 34-year-old man has had ferociously itchy blisters on his elbows, knees and buttocks for months. He's scratched most of them away before anyone sees them intact.",
     "answer": "Dermatitis herpetiformis",
     "wrong": ["Scabies", "Bullous pemphigoid", "Eczema herpeticum", "Discoid eczema", "Linear IgA disease"],
     "hints": ["Grouped tiny blisters on elbows, knees and buttocks, usually symmetrical.",
               "It's the skin's way of announcing a gut problem."],
     "why": "Symmetrical grouped vesicles and excoriations over the extensor elbows and knees, almost always scratched down to crusts.",
     "assoc": ["Coeliac disease", "Autoimmune thyroid disease", "Type 1 diabetes", "Small-bowel lymphoma (rarely)"],
     "pearl": "This is coeliac disease showing itself on the skin: nearly everyone with it has gluten-sensitive enteropathy, even without gut symptoms. A strict gluten-free diet treats both, though dapsone is often needed for the itch while the diet takes effect."},

    # 4 Jan (Mon, Easy)
    {"title": "Little domes with a dimple",
     "context": "A 5-year-old has had a crop of small bumps on her thigh for three months. Her mother says a few have come up on her brother too.",
     "answer": "Molluscum contagiosum",
     "wrong": ["Warts", "Chickenpox", "Milia", "Folliculitis", "Herpes simplex"],
     "hints": ["Small, firm, pearly domes with a dent in the middle.",
               "It spreads between children and resolves on its own."],
     "why": "Clusters of small, firm, pearly papules, each with a central dimple (umbilication).",
     "assoc": ["Eczema (spreads more readily)", "Swimming and bathing together", "Extensive disease in immunosuppression"],
     "pearl": "Almost all cases clear by themselves, usually within 6 to 18 months, so active treatment is rarely needed in children. Picking and squeezing spreads it. The one group worth a closer look is adults with widespread lesions, where an immune problem may be behind it."},

    # 5 Jan (Tue, Easy)
    {"title": "Stuck on, not growing in",
     "context": "A 68-year-old man wants the spots on his back checked. They have a greasy, crumbly surface and look as though they could be flicked off with a fingernail.",
     "answer": "Seborrhoeic keratosis",
     "wrong": ["Melanoma", "Basal cell carcinoma", "Actinic keratosis", "Viral wart", "Pigmented naevus"],
     "hints": ["Waxy, warty and sharply bordered, as if stuck onto the skin.",
               "Completely benign, however alarming it looks."],
     "why": "Multiple well-defined, warty, greasy-looking plaques sitting on the skin surface rather than growing into it.",
     "assoc": ["Age", "Sun-exposed and covered skin alike", "A sudden shower of them (Leser–Trélat sign) very rarely signals internal malignancy"],
     "pearl": "The 'stuck-on' look is the reassuring feature, but a dark, irregular seborrhoeic keratosis can mimic melanoma closely enough that dermoscopy earns its keep. If there's any doubt at all, it gets looked at properly rather than frozen off blind."},

    # 6 Jan (Wed, Medium)
    {"title": "A wedge creeping over the eye",
     "context": "A 52-year-old outdoor worker from Far North Queensland has a fleshy growth creeping from the inner corner of his eye towards the pupil. It's gritty and red after a day outside.",
     "answer": "Pterygium",
     "wrong": ["Pinguecula", "Conjunctivitis", "Episcleritis", "Conjunctival naevus", "Corneal ulcer"],
     "hints": ["A triangular wedge of conjunctiva growing onto the cornea.",
               "Nicknamed 'surfer's eye' for a reason."],
     "why": "A fleshy, vascular, wing-shaped fold of conjunctiva extending from the nasal side onto the cornea.",
     "assoc": ["Chronic UV exposure", "Wind and dust", "Living closer to the equator", "Outdoor work"],
     "pearl": "Australia has some of the world's highest rates, and the cause is cumulative UV, so wrap-around sunglasses from childhood matter. Surgery is for vision threatened by growth across the pupil or by induced astigmatism, not for appearance alone, because recurrence after excision is common."},

    # 7 Jan (Thu, Medium)
    {"title": "A neck that won't scrub clean",
     "context": "A 14-year-old is brought in because the skin in his armpits and on the back of his neck has gone dark and velvety. His mother has been scrubbing it for weeks. His BMI is well above the 95th centile.",
     "answer": "Acanthosis nigricans",
     "wrong": ["Poor hygiene", "Tinea versicolor", "Post-inflammatory hyperpigmentation", "Addison's disease", "Confluent and reticulated papillomatosis"],
     "hints": ["Velvety, thickened, darkened skin in the body folds.",
               "It's a visible marker of how the body is handling insulin."],
     "why": "Velvety brown thickening of the skin in the axilla, with the normal skin lines exaggerated.",
     "assoc": ["Insulin resistance and type 2 diabetes", "Obesity", "Polycystic ovary syndrome", "Rapid-onset cases: internal malignancy, usually gastric"],
     "pearl": "It isn't dirt and it won't scrub off; it's a window onto insulin resistance, and finding it in a young person is a prompt to check glucose or HbA1c. Sudden widespread onset in an older adult, especially with mouth involvement, is the version that warrants a hunt for an underlying cancer."},

    # 8 Jan (Fri, Hard)
    {"title": "Red palms, and not from the gym",
     "context": "A 79-year-old woman has had persistently red palms for months, with no itch and no rash elsewhere. Her liver enzymes are mildly deranged.",
     "answer": "Palmar erythema",
     "wrong": ["Contact dermatitis", "Psoriasis of the palms", "Hand-foot syndrome", "Kawasaki disease", "Carbon monoxide exposure"],
     "hints": ["Symmetrical redness over the fleshy pads of both palms, sparing the centre.",
               "The liver, pregnancy and the thyroid can all do this."],
     "why": "Symmetrical blanching redness over the thenar and hypothenar eminences of both palms, with the central palm spared.",
     "assoc": ["Chronic liver disease", "Pregnancy", "Thyrotoxicosis", "Rheumatoid arthritis", "Sometimes entirely normal and familial"],
     "pearl": "On its own it means little; alongside spider naevi, gynaecomastia or a firm liver edge it becomes part of a picture. The point of spotting it is that it costs nothing to then ask about alcohol and check liver function."},

    # 9 Jan (Sat, Hard)
    {"title": "A spot with legs",
     "context": "A 44-year-old woman has several small red marks on her upper chest. Press the centre of one and the whole thing blanches, then refills from the middle outwards.",
     "answer": "Spider naevus",
     "wrong": ["Telangiectasia", "Cherry angioma", "Petechiae", "Campbell de Morgan spot", "Hereditary haemorrhagic telangiectasia"],
     "hints": ["A central red dot with fine vessels radiating outwards.",
               "Press the middle and the legs disappear with it."],
     "why": "A central arteriole with radiating fine vessels that refills from the centre when compression is released.",
     "assoc": ["Chronic liver disease", "Pregnancy", "The oral contraceptive pill", "A few are normal in healthy people and children"],
     "pearl": "Refilling from the centre outwards is what separates a spider naevus from an ordinary telangiectasia. One or two mean nothing; more than about five on the upper body, in the distribution of the superior vena cava, earns a look at the liver."},

    # 10 Jan (Sun, Genius)
    {"title": "Orange-peel shins",
     "context": "A 46-year-old woman treated for an overactive thyroid two years ago has developed firm, waxy, orange-peel swelling over both shins. It isn't pitting and it doesn't hurt.",
     "answer": "Pretibial myxoedema",
     "wrong": ["Lipodermatosclerosis", "Stasis dermatitis", "Cellulitis", "Lymphoedema", "Necrobiosis lipoidica"],
     "hints": ["Firm, non-pitting, waxy plaques over the shins with a peau d'orange surface.",
               "The name says hypothyroid; the cause is the opposite."],
     "why": "Firm, non-pitting, waxy plaques with prominent hair follicles giving an orange-peel texture over the pretibial skin.",
     "assoc": ["Graves' disease", "Thyroid eye disease", "Thyroid acropachy", "High TSH-receptor antibody levels"],
     "pearl": "Despite the name, this belongs to Graves' disease, not hypothyroidism, and it usually appears after the thyroid itself has been treated. It travels with thyroid eye disease, so finding it should send you looking at the eyes."},

    # 11 Jan (Mon, Easy)
    {"title": "A lump in the lid that doesn't hurt",
     "context": "A 29-year-old has had a firm, painless pea-sized lump in her upper eyelid for six weeks. It was red and sore at the start but settled.",
     "answer": "Chalazion",
     "wrong": ["Stye (hordeolum)", "Preseptal cellulitis", "Basal cell carcinoma", "Dacryocystitis", "Sebaceous cyst"],
     "hints": ["A firm, painless lump within the lid, not at the lash line.",
               "It's a blocked oil gland, not an infection."],
     "why": "A discrete, firm, non-tender nodule in the body of the eyelid, away from the lid margin.",
     "assoc": ["Blepharitis", "Rosacea", "Recurrent at the same spot: consider sebaceous carcinoma in older adults"],
     "pearl": "A stye hurts and sits at the lash line; a chalazion is painless and sits back in the lid. Most settle with warm compresses and lid hygiene over weeks to months. A lump that keeps recurring in the same place in an older person is the one that needs a biopsy rather than another compress."},

    # 12 Jan (Tue, Easy)
    {"title": "A smooth circle in the beard",
     "context": "A 26-year-old man noticed a smooth round bald patch in his beard a fortnight ago. The skin underneath looks completely normal, with no scale or redness.",
     "answer": "Alopecia areata",
     "wrong": ["Tinea capitis", "Trichotillomania", "Discoid lupus", "Scarring alopecia", "Telogen effluvium"],
     "hints": ["A sharply defined, smooth, completely bald circle.",
               "The follicles are still there, which is why it can grow back."],
     "why": "A well-circumscribed patch of complete hair loss with normal, non-scarred, non-scaly underlying skin.",
     "assoc": ["Autoimmune thyroid disease", "Vitiligo", "Type 1 diabetes", "Atopy", "Nail pitting"],
     "pearl": "Because the follicles survive, regrowth is possible even after years, and most single patches regrow within a year without treatment. Extensive or rapidly progressive disease, and loss of eyebrows and lashes, carry a poorer outlook and deserve specialist input."},

    # 13 Jan (Wed, Medium)
    {"title": "A finger that won't lie flat",
     "context": "A 64-year-old woman can't flatten her hand on the table. There's a firm cord in the palm running to her ring finger, which is pulled down towards it.",
     "answer": "Dupuytren's contracture",
     "wrong": ["Trigger finger", "Ulnar nerve palsy", "Camptodactyly", "Rheumatoid arthritis", "Stenosing tenosynovitis"],
     "hints": ["A firm cord in the palm pulling the ring and little fingers down.",
               "Can't flatten the hand on the table: that's the test."],
     "why": "Thickened, puckered palmar fascia with a palpable cord drawing the ring finger into fixed flexion.",
     "assoc": ["Northern European ancestry", "Family history", "Diabetes", "Alcohol", "Epilepsy medication", "Smoking"],
     "pearl": "The tabletop test is the practical one: if the hand can't lie flat, referral is reasonable. It's the fascia, not the tendon, that's at fault, which is why it doesn't catch or click the way trigger finger does."},

    # 14 Jan (Thu, Medium)
    {"title": "Nails like a thimble",
     "context": "A 39-year-old with sore fingers has fingernails covered in tiny pits, and the end of one nail has lifted away from its bed.",
     "answer": "Nail pitting (psoriatic nail disease)",
     "wrong": ["Onychomycosis", "Lichen planus of the nail", "Alopecia areata nail changes", "Trauma", "Eczema"],
     "hints": ["Multiple small irregular dents across the nail plate.",
               "Look for a scaly elbow or scalp while you're there."],
     "why": "Numerous irregular pinpoint depressions in the nail plate, with distal separation of the nail from its bed (onycholysis).",
     "assoc": ["Psoriasis", "Psoriatic arthritis", "Alopecia areata (finer, more regular pits)", "Reactive arthritis"],
     "pearl": "Nail involvement roughly doubles the chance that someone with psoriasis has or will develop psoriatic arthritis, so pitted nails plus joint pain is a referral, not a skin problem. An 'oil drop' patch and onycholysis complete the picture."},

    # 15 Jan (Fri, Hard)
    {"title": "Chalk under the skin",
     "context": "A 71-year-old man with years of recurrent painful big-toe attacks now has firm, irregular lumps over his finger joints. One has broken down and is leaking a white, chalky material.",
     "answer": "Gouty tophi",
     "wrong": ["Rheumatoid nodules", "Heberden's nodes", "Calcinosis cutis", "Xanthomas", "Osteoarthritic osteophytes"],
     "hints": ["Firm, irregular, yellowish-white lumps over joints and the ear.",
               "The chalky discharge is crystals."],
     "why": "Firm, irregular, yellow-white subcutaneous deposits over joints and extensor surfaces, some discharging chalky material.",
     "assoc": ["Long-standing untreated gout", "Chronic kidney disease", "Diuretics", "High alcohol and purine intake"],
     "pearl": "Tophi mean the urate load has been high for years, and they shrink only when serum urate is driven well below the saturation point, usually under 0.30 mmol/L, and kept there. Treat-to-target allopurinol dosing, not a fixed dose, is what dissolves them."},

    # 16 Jan (Sat, Hard)
    {"title": "Red lines under the nails",
     "context": "A 58-year-old with three weeks of fevers, night sweats and a new heart murmur has thin red-brown streaks running lengthways under several fingernails.",
     "answer": "Splinter haemorrhages",
     "wrong": ["Nail trauma", "Melanonychia", "Subungual haematoma", "Onychomycosis", "Longitudinal ridging"],
     "hints": ["Thin red-brown lines running along the length of the nail bed.",
               "Classically taught with fever and a murmur."],
     "why": "Fine linear red-brown haemorrhages running longitudinally in the nail bed.",
     "assoc": ["Infective endocarditis", "Vasculitis", "Antiphospholipid syndrome", "Trauma (much the commonest cause)"],
     "pearl": "Most splinter haemorrhages are from catching a nail, particularly in manual workers, and sit at the far end of the nail. It's the combination with fever, a murmur or embolic signs that makes them matter: in that setting, blood cultures come before anything else."},

    # 17 Jan (Sun, Genius)
    {"title": "Shiny yellow patches on the shin",
     "context": "A 41-year-old woman with long-standing type 1 diabetes has well-defined shiny plaques on both shins, yellow-brown in the centre with visible vessels running through them.",
     "answer": "Necrobiosis lipoidica",
     "wrong": ["Pretibial myxoedema", "Granuloma annulare", "Stasis dermatitis", "Morphoea", "Erythema nodosum"],
     "hints": ["Shiny, atrophic, yellow-brown plaques with telangiectasia you can see through the skin.",
               "Classically on the shins, classically in diabetes."],
     "why": "Well-demarcated atrophic plaques with a waxy yellow-brown centre, raised violaceous edge and visible telangiectasia.",
     "assoc": ["Type 1 diabetes above all", "Type 2 diabetes", "Thyroid disease", "Ulceration in about a third"],
     "pearl": "Only a small minority of people with diabetes get it, but most people who get it have diabetes, so it's worth screening anyone presenting with it. Glycaemic control doesn't reliably change the skin, and the main risk is ulceration after minor knocks, so shin protection is the practical advice."},

    # 18 Jan (Mon, Easy)
    {"title": "A scar that outgrew the cut",
     "context": "A 32-year-old had surgery a year ago. The scar has become a firm, shiny, rubbery ridge that now extends well past where the incision was.",
     "answer": "Keloid scar",
     "wrong": ["Hypertrophic scar", "Dermatofibroma", "Epidermoid cyst", "Foreign body granuloma", "Lipoma"],
     "hints": ["Firm, shiny scar tissue growing beyond the edges of the original wound.",
               "A hypertrophic scar stays inside the lines; this doesn't."],
     "why": "A firm, rubbery, shiny nodule of scar extending well beyond the boundary of the original injury.",
     "assoc": ["Darker skin types", "Family history", "Earlobes, chest, shoulders and jawline", "Acne and piercings"],
     "pearl": "Growing past the original wound edge is what defines a keloid and separates it from a hypertrophic scar, which stays within the margins and often flattens with time. Plain excision alone usually makes it worse, so treatment pairs any surgery with steroid injection, pressure or silicone."},

    # 19 Jan (Tue, Easy)
    {"title": "One patch first, then a shower",
     "context": "A 19-year-old had a single oval scaly patch on her trunk ten days ago. Now dozens of smaller oval patches have appeared, running along her rib lines.",
     "answer": "Pityriasis rosea",
     "wrong": ["Tinea corporis", "Guttate psoriasis", "Secondary syphilis", "Nummular eczema", "Drug eruption"],
     "hints": ["A single larger 'herald patch' days before the rest.",
               "The small patches line up along the ribs."],
     "why": "A herald patch followed by oval, finely scaled plaques whose long axes follow the skin cleavage lines, giving a fir-tree pattern on the back.",
     "assoc": ["Human herpesvirus 6 and 7", "Recent viral illness", "Occasionally triggered by medicines"],
     "pearl": "It's self-limiting and clears over 6 to 12 weeks with nothing more than reassurance and a moisturiser. The one thing not to miss is secondary syphilis, which can look very similar but typically involves the palms and soles: when there's any doubt, serology is cheap."},

    # 20 Jan (Wed, Medium)
    {"title": "Rings within rings",
     "context": "A 24-year-old developed a symmetrical rash on the backs of both hands a week after a cold sore. Each spot has a dusky centre ringed by pale and then red skin.",
     "answer": "Erythema multiforme",
     "wrong": ["Urticaria", "Fixed drug eruption", "Stevens–Johnson syndrome", "Vasculitis", "Tinea corporis"],
     "hints": ["Target lesions: three distinct concentric zones.",
               "Think about what she had the week before."],
     "why": "Symmetrical acral target lesions, each with a dusky or blistered centre, a pale middle ring and an erythematous outer ring.",
     "assoc": ["Herpes simplex virus (much the commonest trigger)", "Mycoplasma pneumoniae, especially in children", "Medicines", "Recurrent episodes with recurrent HSV"],
     "pearl": "True three-zone targets on the hands and feet after a cold sore are erythema multiforme, and it behaves itself. Widespread painful skin with extensive mucosal involvement and peeling is Stevens–Johnson syndrome, which is a different and far more dangerous condition needing hospital care."},

    # 21 Jan (Thu, Medium)
    {"title": "A lump that bleeds at the slightest knock",
     "context": "A 27-year-old pregnant woman has a bright red, moist nodule on her finger that grew over three weeks and bleeds alarmingly whenever it's caught.",
     "answer": "Pyogenic granuloma",
     "wrong": ["Amelanotic melanoma", "Squamous cell carcinoma", "Haemangioma", "Kaposi sarcoma", "Wart"],
     "hints": ["Fast-growing, bright red, friable and bleeds at the slightest touch.",
               "Despite the name, there's no pus and no granuloma."],
     "why": "A rapidly growing, bright red, moist, friable nodule, often with a collarette of scale at its base, that bleeds easily.",
     "assoc": ["Pregnancy and the oral contraceptive pill", "Minor trauma", "Retinoids and some targeted cancer therapies", "Gums and fingers most often"],
     "pearl": "The name is doubly wrong: it's neither pyogenic nor a granuloma, but a lobular capillary haemangioma. Because amelanotic melanoma can look identical, anything removed should go to histology rather than simply being cauterised away."},

    # 22 Jan (Fri, Hard)
    {"title": "A groove across every nail",
     "context": "A 55-year-old spent a fortnight in intensive care with sepsis three months ago. Every fingernail now carries a single deep horizontal groove at the same level.",
     "answer": "Beau's lines",
     "wrong": ["Mees' lines", "Muehrcke's lines", "Onychomadesis", "Habit-tic deformity", "Longitudinal ridging"],
     "hints": ["A transverse groove crossing every nail at the same point.",
               "The date of the illness can be read off the nail."],
     "why": "A single transverse depression crossing all nails at the same level, marking a temporary halt in nail growth.",
     "assoc": ["Severe systemic illness", "Chemotherapy", "High fever", "Zinc deficiency", "Raynaud's phenomenon"],
     "pearl": "Fingernails grow about 3 mm a month, so the distance of the groove from the cuticle dates the insult surprisingly well. Lines on a single nail point to local trauma instead; lines on all twenty point to something that affected the whole body."},

    # 23 Jan (Sat, Hard)
    {"title": "A net across the thighs",
     "context": "A 36-year-old woman has a persistent purple net-like mottling over both thighs that doesn't disappear when she warms up. She's had two miscarriages and a DVT.",
     "answer": "Livedo reticularis",
     "wrong": ["Erythema ab igne", "Cutis marmorata", "Vasculitic purpura", "Acrocyanosis", "Livedoid vasculopathy"],
     "hints": ["A lacy purple net pattern in the skin.",
               "Her obstetric and clotting history is the clue."],
     "why": "A net-like violaceous mottling of the skin that persists on warming, reflecting sluggish flow in the dermal vascular network.",
     "assoc": ["Antiphospholipid syndrome", "Systemic lupus erythematosus", "Vasculitis", "Cholesterol embolisation", "Physiological in cold (cutis marmorata)"],
     "pearl": "Mottling that vanishes when the skin warms is normal; mottling that persists and is asymmetrical or broken up deserves investigation. In a woman with recurrent miscarriage and thrombosis, antiphospholipid antibodies are the test to order."},

    # 24 Jan (Sun, Genius)
    {"title": "Freckles in the wrong place",
     "context": "A 17-year-old presents with recurrent crampy abdominal pain. He has scattered dark brown macules on his lips and around his mouth, and some inside his cheeks.",
     "answer": "Peutz–Jeghers syndrome",
     "wrong": ["Freckles (ephelides)", "Addison's disease", "Laugier–Hunziker syndrome", "Carney complex", "Melasma"],
     "hints": ["Dark macules concentrated on the lips and the lining of the mouth.",
               "Ordinary freckles don't appear inside the mouth."],
     "why": "Dark brown macules clustered on the vermilion border of the lips and the buccal mucosa.",
     "assoc": ["Small-bowel hamartomatous polyps and intussusception", "STK11 gene mutation", "Markedly raised lifetime risk of bowel, pancreatic, breast and gynaecological cancer"],
     "pearl": "Freckles stop at the lip border and spare the inside of the mouth; these don't. Recognising the pattern matters because it changes a person's whole life: lifetime cancer risk is high, and structured surveillance starting in childhood is the standard of care."},

    # 25 Jan (Mon, Easy)
    {"title": "Yellow on the lids",
     "context": "A 54-year-old man has soft, flat, yellowish patches on the skin of both upper eyelids near the nose. They've been there a year and don't bother him.",
     "answer": "Xanthelasma",
     "wrong": ["Syringoma", "Milia", "Sebaceous hyperplasia", "Contact dermatitis", "Molluscum contagiosum"],
     "hints": ["Soft, flat, yellow plaques on the eyelids, usually near the inner corner.",
               "It's cholesterol, sitting where you can see it."],
     "why": "Soft, flat, yellow plaques of lipid-laden cells on the medial eyelids, usually bilateral and symmetrical.",
     "assoc": ["High cholesterol, particularly familial hypercholesterolaemia", "Raised cardiovascular risk even with normal lipids", "Primary biliary cholangitis", "Diabetes"],
     "pearl": "Roughly half of people with xanthelasma have normal lipids, but large cohort studies still show a higher rate of heart attack regardless, so it's a prompt for a full cardiovascular risk assessment, not just a lipid panel. Removal is cosmetic and recurrence is common."},

    # 26 Jan (Tue, Easy) -- Australia Day
    {"title": "Rough spots you feel before you see",
     "context": "Australia Day: a 66-year-old who has spent forty summers on the water has scattered rough, scaly, pink patches on his bald scalp and forearms. They feel like sandpaper.",
     "answer": "Actinic (solar) keratosis",
     "wrong": ["Seborrhoeic keratosis", "Bowen's disease", "Squamous cell carcinoma", "Discoid eczema", "Psoriasis"],
     "hints": ["Rough, scaly, pink patches on sun-exposed skin, easier to feel than to see.",
               "A small number of them go on to become something worse."],
     "why": "Multiple ill-defined, rough, scaly, erythematous macules and papules on chronically sun-exposed skin.",
     "assoc": ["Cumulative UV exposure", "Fair skin", "Outdoor work", "Immunosuppression, especially transplant recipients", "Progression to squamous cell carcinoma"],
     "pearl": "Australia has the highest rates in the world, and these are the visible tally of a lifetime's sun. Any individual lesion has only a small chance of becoming a squamous cell carcinoma, but with dozens of them the risk adds up, which is why field treatment and annual skin checks beat picking off one at a time."},

    # 27 Jan (Wed, Medium)
    {"title": "A pearl that won't heal",
     "context": "A 70-year-old woman has a small lump beside her nose that has been there eight months. It has a rolled, pearly edge with fine vessels across it, and it scabs and bleeds then comes back.",
     "answer": "Basal cell carcinoma",
     "wrong": ["Squamous cell carcinoma", "Sebaceous hyperplasia", "Intradermal naevus", "Molluscum contagiosum", "Keratoacanthoma"],
     "hints": ["A pearly, rolled edge with fine telangiectasia running over it.",
               "The history of 'heals then breaks down again' is typical."],
     "why": "A translucent pearly papule with a rolled border, surface telangiectasia and central ulceration.",
     "assoc": ["Cumulative and intermittent UV exposure", "Fair skin", "Immunosuppression", "Previous skin cancer", "Gorlin syndrome in young or multiple cases"],
     "pearl": "It's the commonest cancer in Australia and it almost never spreads, but left alone it burrows locally and around the nose and eye that becomes a reconstructive problem. A lesion that bleeds, scabs and recurs over months is a skin cancer until proven otherwise."},

    # 28 Jan (Thu, Medium)
    {"title": "A nose that grew",
     "context": "A 64-year-old man has a bulbous, thickened, red nose with visibly enlarged pores. He's embarrassed because everyone assumes it's from drinking, which he barely does.",
     "answer": "Rhinophyma",
     "wrong": ["Alcoholic facies", "Sarcoidosis (lupus pernio)", "Basal cell carcinoma", "Acne conglobata", "Lymphoedema"],
     "hints": ["Thickened, bulbous nasal skin with prominent pores.",
               "The end stage of a very common facial rash."],
     "why": "Progressive thickening of the nasal skin with sebaceous gland hyperplasia, prominent follicular openings and a bulbous contour.",
     "assoc": ["Long-standing rosacea", "Overwhelmingly men", "No established link with alcohol intake"],
     "pearl": "The association with drinking is folklore and causes real distress, so it's worth saying out loud that it isn't true. It's the fibrous end stage of rosacea; antibiotics won't reverse established thickening, but laser resurfacing or surgical paring works well."},

    # 29 Jan (Fri, Hard)
    {"title": "Fingers in three colours",
     "context": "A 25-year-old reaches into the supermarket freezer and two fingers turn chalk white with a sharp cut-off, then blue, then bright red and painful as they warm.",
     "answer": "Raynaud's phenomenon",
     "wrong": ["Chilblains (pernio)", "Acrocyanosis", "Frostbite", "Peripheral arterial disease", "Erythromelalgia"],
     "hints": ["White, then blue, then red, with a sharp line between affected and normal skin.",
               "Triggered by cold or emotional stress."],
     "why": "Sharply demarcated pallor of the digits on cold exposure, followed by cyanosis and then reactive hyperaemia.",
     "assoc": ["Primary Raynaud's (young women, benign)", "Systemic sclerosis", "SLE and mixed connective tissue disease", "Beta blockers", "Vibrating tools"],
     "pearl": "Primary Raynaud's starts young, is symmetrical and never ulcerates. Onset after 40, asymmetry, digital ulcers or abnormal nailfold capillaries point to a connective tissue disease, and systemic sclerosis is the one to look hardest for."},

    # 30 Jan (Sat, Hard)
    {"title": "The heater's signature",
     "context": "A 72-year-old woman with chronic back pain has a brown, net-like mottling on her lower back. She uses a heat pack there most evenings. The pattern doesn't fade.",
     "answer": "Erythema ab igne",
     "wrong": ["Livedo reticularis", "Cutis marmorata", "Poikiloderma of Civatte", "Post-inflammatory hyperpigmentation", "Vasculitis"],
     "hints": ["A fixed brown net pattern exactly where the heat was applied.",
               "The shape matches the heat source."],
     "why": "Reticulated brown hyperpigmentation with fine telangiectasia confined to an area of repeated infrared heat exposure.",
     "assoc": ["Heat packs and hot water bottles", "Laptops on the thighs", "Open fires and heaters", "Chronic pain, which is the real finding"],
     "pearl": "The pattern is a map of where someone has been applying heat, so the useful question is why: an unexplained one over the abdomen has uncovered pancreatic disease more than once. Long-standing lesions carry a small risk of squamous cell carcinoma, so the heat source should be removed rather than just tolerated."},

    # 31 Jan (Sun, Genius)
    {"title": "Six brown patches",
     "context": "A 9-year-old is referred for learning difficulties. He has seven flat, evenly brown oval patches over his trunk, each over a centimetre across, and freckling in both armpits.",
     "answer": "Café-au-lait macules (neurofibromatosis type 1)",
     "wrong": ["Ordinary birthmarks", "McCune–Albright syndrome", "Tinea versicolor", "Congenital melanocytic naevi", "Legius syndrome"],
     "hints": ["Flat, evenly coloured, coffee-with-milk brown patches.",
               "Count them, then look in the armpits."],
     "why": "Multiple flat, uniformly pigmented light-brown macules with smooth borders, plus freckling in the axillae.",
     "assoc": ["Neurofibromatosis type 1", "Lisch nodules on the iris", "Optic glioma", "Learning difficulties and ADHD", "Scoliosis"],
     "pearl": "One or two café-au-lait patches are common and mean nothing. Six or more over 5 mm before puberty, especially with axillary or groin freckling, meets diagnostic criteria for NF1 and should trigger genetic and ophthalmology review, because early optic glioma is found by looking, not by waiting."},
]

assert len(CASES) == 31, len(CASES)
