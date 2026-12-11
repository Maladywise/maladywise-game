# Dxtective answers without fact sheets, batch L (11 Dec 2026).
# Run: python3 _scripts/gen_sheets.py _scripts/sheets/dx_dec26l.py
BRU = ("Yagupsky P, Morata P, Colmenero JD. Laboratory diagnosis of human brucellosis. Clin Microbiol Rev 2019;33:e00073-19", "https://doi.org/10.1128/CMR.00073-19")
OE = ("Rosenfeld RM et al. Clinical practice guideline: acute otitis externa. Otolaryngol Head Neck Surg 2014;150:S1-24", "https://doi.org/10.1177/0194599813517083")
SA = ("Benito N et al. Guidelines for the diagnosis and treatment of septic arthritis in adults and children. Enferm Infecc Microbiol Clin 2024;42:208-14", "https://doi.org/10.1016/j.eimce.2023.07.007")
APP = ("CODA Collaborative. Antibiotics versus appendicectomy for acute appendicitis: longer-term outcomes. N Engl J Med 2021;385:2395-7", "https://doi.org/10.1056/NEJMc2116018")
PSI = ("Stewardson AJ, Grayson ML. Psittacosis. Infect Dis Clin North Am 2010;24:7-25", "https://doi.org/10.1016/j.idc.2009.10.003")
CSD = ("Klotz SA, Ianas V, Elliott SP. Cat-scratch disease. Am Fam Physician 2011;83:152-5", "https://pubmed.ncbi.nlm.nih.gov/21243990/")
LEP = ("Sugawara-Mikami M et al. Pathogenicity and virulence of Mycobacterium leprae. Virulence 2022;13:1985-2011", "https://doi.org/10.1080/21505594.2022.2141987")
MUM = ("Kaaijk P et al. A third dose of measles-mumps-rubella vaccine to improve immunity against mumps in young adults. J Infect Dis 2020;221:902-9", "https://doi.org/10.1093/infdis/jiz188")

fact("brucellosis", "Brucellosis: Undulant Fever From Animals and Raw Milk",
 "Brucellosis explained: a bacterial infection from unpasteurised dairy, feral pig hunting and abattoir work, causing weeks of waxing and waning fever, sweats and joint pain.",
 "Brucellosis", "Brucellosis",
 "A bacterial infection caught from infected animals and their products, above all unpasteurised milk and cheese. It causes a fever that rises and falls over weeks, drenching night sweats with a distinctive musty smell, and aching joints. In Australia it is mainly a feral pig hunter's disease.",
 "<h2>How it is caught</h2>\n"
 "<ul><li><b>Unpasteurised milk, soft cheese and other dairy</b> from infected cattle, goats, sheep or camels: the commonest route worldwide</li>"
 "<li><b>Direct contact</b> with infected animals or their birth products, through skin breaks or mucous membranes: farmers, vets, abattoir workers</li>"
 "<li><b>Feral pig hunting</b> in Queensland and northern New South Wales, where <i>Brucella suis</i> is established. Hunters and their dogs are the main affected group in Australia.</li>"
 "<li><b>Inhalation</b> of aerosols in abattoirs and laboratories. It is one of the most commonly acquired laboratory infections, so the laboratory must be warned when it is suspected.</li>"
 "<li>Australia has been free of bovine brucellosis since 1989, so domestic dairy is not a source here, but imported or home-made unpasteurised cheese is.</li></ul>\n"
 "<h2>Symptoms</h2>\n"
 "<ul><li><b>Undulant fever:</b> rising and falling over days to weeks, classically worse in the evening</li>"
 "<li><b>Drenching night sweats,</b> often described as having an unusual musty or mouldy odour</li>"
 "<li><b>Profound fatigue, malaise, anorexia and weight loss</b></li>"
 "<li><b>Joint and back pain:</b> sacroiliitis and spondylitis are characteristic, and large joint arthritis is common</li>"
 "<li><b>Enlarged liver, spleen and lymph nodes</b></li>"
 "<li><b>Focal complications:</b> epididymo-orchitis, endocarditis (the main cause of death), neurobrucellosis with meningitis or depression, and abscesses anywhere</li>"
 "<li><b>Incubation</b> of one to four weeks, sometimes months, so the exposure is often forgotten</li></ul>\n"
 "<h2>Diagnosis</h2>\n"
 "<ul><li><b>Blood culture,</b> held for a prolonged period. Automated systems detect most within a week, but the laboratory should be told so they extend incubation and handle it safely.</li>"
 "<li><b>Serology:</b> the serum agglutination test and ELISA. A single high titre or a fourfold rise supports the diagnosis, and interpretation needs care in endemic areas where background titres are common.</li>"
 "<li><b>PCR,</b> increasingly used and faster</li>"
 "<li><b>Bone marrow culture,</b> more sensitive than blood, used where the diagnosis is elusive</li>"
 "<li><b>Imaging</b> of the spine and sacroiliac joints, and echocardiography where endocarditis is suspected</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<p>Brucella lives inside cells, so treatment must be prolonged and combined. Single agents fail and relapse is common.</p>\n"
 "<ul><li><b>Doxycycline for six weeks plus either rifampicin for six weeks or streptomycin or gentamicin for the first two to three weeks.</b> The aminoglycoside-containing regimens have lower relapse rates.</li>"
 "<li><b>Longer courses, often three months or more,</b> with triple therapy for spondylitis, neurobrucellosis or endocarditis</li>"
 "<li><b>Surgery</b> for valve replacement or drainage of abscesses</li>"
 "<li><b>Follow-up for relapse,</b> which occurs in around 5 to 10 per cent, usually within six months</li>"
 "<li><b>Notification</b> to public health, and post-exposure prophylaxis for laboratory staff exposed to a culture</li></ul>\n"
 "<h2>Prevention</h2>\n"
 "<ul><li>Avoid unpasteurised milk and cheese, particularly when travelling in the Mediterranean, Middle East, Central Asia, Latin America and Africa</li>"
 "<li>Feral pig hunters: wear gloves and eye protection when field dressing, avoid handling with cuts on the hands, and seek testing for unexplained fever</li>"
 "<li>Cover cuts, wash hands, and use protective equipment in abattoirs and veterinary work</li>"
 "<li>Dogs used in pig hunting can also be infected and can transmit to people</li></ul>\n",
 [("What is brucellosis?", "A bacterial infection caught from infected animals or their products, especially unpasteurised dairy, causing fever that rises and falls over weeks, night sweats and joint pain."),
  ("How do people catch it in Australia?", "Mainly through feral pig hunting in Queensland and northern New South Wales. Imported or home-made unpasteurised cheese is the other route, as Australia is free of bovine brucellosis."),
  ("What is undulant fever?", "A fever that rises and falls over days to weeks rather than staying constant, classically worse in the evening. It is the pattern that gives brucellosis its old name."),
  ("How is it diagnosed?", "By blood culture with prolonged incubation, serology and PCR. The laboratory should be warned, both to extend incubation and because it is a laboratory-acquired infection risk."),
  ("How long is treatment?", "At least six weeks of combined antibiotics, usually doxycycline with rifampicin or an aminoglycoside, and longer for spinal, neurological or heart involvement."),
  ("Can it come back?", "Yes, in around 5 to 10 per cent, usually within six months, which is why combination therapy and follow-up are used.")],
 [],
 [BRU],
 [("Q fever", "/q-fever/"), ("Travel vaccines", "/travel-vaccines/"), ("Melioidosis", "/melioidosis/")],
 groups=["Infections", "Travel and outdoors"],
 blurb="Weeks of rising and falling fever and drenching sweats: raw cheese abroad, or a feral pig at home.",
 search="brucellosis undulant fever Brucella suis melitensis feral pig hunting unpasteurised milk cheese sacroiliitis doxycycline rifampicin laboratory acquired")

fact("otitis-externa", "Swimmer's Ear: Otitis Externa",
 "Otitis externa explained: a painful swollen ear canal after swimming or cotton buds, why drops beat tablets, the pain on pulling the ear, and the dangerous version in older people with diabetes.",
 "Swimmer's ear (otitis externa)", "Otitis externa",
 "Infection and inflammation of the ear canal, not the middle ear. The canal swells, discharges and becomes exquisitely tender, and the key sign is that pulling the outer ear or pressing the tragus hurts. Topical drops work far better than oral antibiotics, which is the point most often got wrong.",
 "<h2>What sets it off</h2>\n"
 "<ul><li><b>Water in the canal,</b> which washes away protective earwax and raises the pH: swimming, surfing, humidity, showering</li>"
 "<li><b>Trauma:</b> cotton buds, fingernails, hairpins, earphones and hearing aids</li>"
 "<li><b>Over-cleaning.</b> Earwax is protective and acidic, and removing it is a cause rather than a cure.</li>"
 "<li><b>Eczema, psoriasis and seborrhoeic dermatitis</b> of the canal</li>"
 "<li><b>Narrow canals, exostoses</b> in long-term cold-water surfers, which trap water</li></ul>\n"
 "<p>The usual organisms are <i>Pseudomonas aeruginosa</i> and <i>Staphylococcus aureus</i>, with fungi in around 10 per cent, particularly after repeated antibiotic drops.</p>\n"
 "<h2>Symptoms and signs</h2>\n"
 "<ul><li><b>Ear pain,</b> often severe and out of proportion to the appearance, worse at night and when lying on that side</li>"
 "<li><b>Pain on moving the pinna or pressing the tragus:</b> the distinguishing sign from middle ear infection</li>"
 "<li><b>Itch,</b> frequently the first symptom</li>"
 "<li><b>Discharge,</b> and a swollen canal that may be closed enough to obscure the eardrum</li>"
 "<li><b>Muffled hearing</b> from the swelling and debris</li>"
 "<li><b>Fever is unusual</b> and suggests spread beyond the canal</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Topical drops,</b> which deliver concentrations hundreds of times higher than systemic antibiotics can achieve. Options include an aminoglycoside or quinolone with a steroid, or acetic acid preparations for mild cases.</li>"
 "<li><b>Oral antibiotics are not indicated</b> for uncomplicated otitis externa, and guidelines are explicit about this. They are added only for spread beyond the canal, diabetes or immunosuppression.</li>"
 "<li><b>Aural toilet:</b> gentle microsuction or dry mopping of debris by a clinician, which makes the drops work. A <b>wick</b> is inserted when the canal is too swollen for drops to enter.</li>"
 "<li><b>Adequate analgesia,</b> which is frequently underdone; the pain can be severe</li>"
 "<li><b>Keep the ear dry</b> for seven to ten days: no swimming, and plug the ear with a petroleum-jelly-coated cotton ball in the shower</li>"
 "<li><b>Check the eardrum</b> where possible, since a perforation changes which drops are safe: aminoglycosides are avoided when the drum may be perforated</li></ul>\n"
 "<h2>Necrotising (malignant) otitis externa</h2>\n"
 "<p>A serious complication in which infection spreads into the skull base, usually caused by <i>Pseudomonas</i>. It occurs almost exclusively in older people with diabetes or immunosuppression. Warning features are:</p>\n"
 "<ul><li>Severe, unrelenting pain, especially at night, out of proportion to the appearance</li>"
 "<li>Granulation tissue at the bony-cartilaginous junction of the canal floor</li>"
 "<li>Failure to improve after a week of topical treatment</li>"
 "<li>Cranial nerve palsies, most often the facial nerve</li></ul>\n"
 "<p>It needs urgent imaging, prolonged systemic antipseudomonal antibiotics for six weeks or more, and specialist care. Mortality is significant if missed.</p>\n"
 "<h2>Preventing it coming back</h2>\n"
 "<ul><li><b>Nothing in the ear canal,</b> including cotton buds. The rule people quote is nothing smaller than your elbow, and it is good advice.</li>"
 "<li>Dry the ears after swimming by tilting the head and using a hairdryer on low from a distance</li>"
 "<li>Acidifying drops after swimming for people who get recurrent episodes, if the eardrum is intact</li>"
 "<li>Well-fitting earplugs for swimmers, and treating underlying skin conditions</li></ul>\n",
 [("What is swimmer's ear?", "Otitis externa: infection and inflammation of the ear canal, usually after water exposure or trauma from cotton buds, causing pain, itch, discharge and swelling."),
  ("How is it different from a middle ear infection?", "Pulling the outer ear or pressing the tragus hurts in otitis externa, and the pain is in the canal rather than deep in the ear. Middle ear infection often follows a cold."),
  ("Why are drops better than tablets?", "Topical drops deliver far higher concentrations directly to the canal. Guidelines recommend against oral antibiotics for uncomplicated otitis externa."),
  ("Should I clean my ears?", "No. Earwax is protective and acidic, and removing it with cotton buds is one of the main causes. Nothing should go into the ear canal."),
  ("When is it serious?", "Severe unrelenting pain, failure to improve after a week, granulation tissue in the canal or a facial nerve palsy, particularly in an older person with diabetes, suggests necrotising otitis externa."),
  ("How long should I stay out of the water?", "Usually seven to ten days, until the ear has settled, and keep it dry in the shower with a petroleum-jelly-coated cotton ball.")],
 [],
 [OE],
 [("Ear infection", "/ear-infection/"), ("Ear barotrauma", "/ear-barotrauma/"), ("Type 2 diabetes", "/type-2-diabetes/")],
 groups=["Ears and nose"],
 blurb="Pain when you tug the ear: drops, not tablets, and nothing smaller than your elbow in the canal.",
 search="otitis externa swimmer's ear tragus tenderness Pseudomonas topical drops ear wick aural toilet cotton buds necrotising malignant otitis externa")

fact("septic-arthritis", "Septic Arthritis: A Joint That Destroys Itself in Days",
 "Septic arthritis explained: a hot swollen joint that cannot be moved, why aspiration comes before antibiotics, and why cartilage damage starts within days.",
 "Septic arthritis", "Septic arthritis",
 "Bacteria in a joint. Enzymes from the bacteria and from the body's own white cells begin destroying cartilage within days, so this is a same-day emergency rather than something to review tomorrow. The single most useful act is getting a needle into the joint before antibiotics are given.",
 "<h2>Who and how</h2>\n"
 "<ul><li><b>Haematogenous spread</b> is the commonest route, often from a skin or respiratory source, sometimes with no identified source</li>"
 "<li><b>Direct inoculation:</b> injection, surgery, a penetrating injury, a bite</li>"
 "<li><b>Spread from adjacent osteomyelitis,</b> particularly in children</li>"
 "<li><b>Risk factors:</b> pre-existing joint disease especially rheumatoid arthritis, a prosthetic joint, diabetes, older age, injecting drug use, immunosuppression, recent joint injection and skin infection</li>"
 "<li><b>Organisms:</b> <i>Staphylococcus aureus</i> most often, streptococci next. <i>Neisseria gonorrhoeae</i> in sexually active young adults, often with migratory joint pains, tenosynovitis and skin lesions. In children under 4, <i>Kingella kingae</i> is increasingly recognised and needs PCR to find.</li></ul>\n"
 "<h2>What it looks like</h2>\n"
 "<ul><li><b>A single hot, swollen, exquisitely painful joint,</b> usually the knee, then hip, shoulder and ankle</li>"
 "<li><b>Refusal to move it,</b> and severe pain on any passive movement. The joint is held in the position of maximum capacity.</li>"
 "<li><b>Fever,</b> though it is absent in up to 40 per cent, so a normal temperature does not exclude it</li>"
 "<li><b>In children:</b> limp, refusal to weight-bear, or in infants simply irritability and pseudoparalysis of a limb. Hip infection in a baby may show only as reluctance to move the leg during a nappy change.</li>"
 "<li><b>In prosthetic joints,</b> presentation can be indolent, with pain and loosening rather than dramatic inflammation</li></ul>\n"
 "<h2>Investigation</h2>\n"
 "<ul><li><b>Joint aspiration before antibiotics,</b> wherever possible, with Gram stain, culture, cell count and crystal examination. Antibiotics given first substantially reduce culture yield.</li>"
 "<li><b>Synovial white cell count:</b> generally above 50,000 per microlitre with a high proportion of neutrophils, though lower counts occur, especially with prosthetic joints and early infection. No cut-off reliably excludes it.</li>"
 "<li><b>Crystals do not exclude infection.</b> Gout and septic arthritis coexist, and finding crystals has caused many missed diagnoses.</li>"
 "<li><b>Blood cultures</b> in everyone, positive in around half</li>"
 "<li><b>Ultrasound</b> to confirm an effusion and guide aspiration, particularly at the hip; MRI where osteomyelitis or a deep abscess is suspected</li>"
 "<li><b>Sexual history and swabs</b> where gonococcal infection is possible</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Joint drainage,</b> by repeated needle aspiration, arthroscopic washout or open washout. The hip, and most prosthetic joints, generally require surgical drainage.</li>"
 "<li><b>Intravenous antibiotics</b> started immediately after aspiration, directed at <i>Staphylococcus aureus</i> initially and then by culture, with a switch to oral therapy and a total course usually of three to four weeks, longer for prosthetic joints.</li>"
 "<li><b>Early mobilisation and physiotherapy</b> once infection is controlled, to preserve range of movement</li>"
 "<li><b>Prosthetic joint infection</b> is managed by a specialist team and may require debridement with retention, or one or two-stage revision</li>"
 "<li><b>Look for the source,</b> including endocarditis if there is bacteraemia</li></ul>\n"
 "<p>Even with prompt treatment, a proportion are left with reduced function. Delay is the strongest predictor of a poor outcome.</p>\n"
 "<h2>Go to an emergency department if</h2>\n"
 "<ul><li>A joint becomes hot, swollen and too painful to move, over hours to a day or two</li>"
 "<li>A child limps, refuses to walk or will not move a limb</li>"
 "<li>You have a prosthetic joint that becomes painful, with or without fever</li>"
 "<li>You have rheumatoid arthritis or are on immunosuppression and one joint is far worse than the others: this is a classic missed presentation</li></ul>\n",
 [("What is septic arthritis?", "Bacterial infection inside a joint. Enzymes from the bacteria and from the body's own white cells begin destroying cartilage within days, so it is a medical emergency."),
  ("What are the signs?", "A single hot, swollen joint that is too painful to move, often with fever. Fever is absent in up to 40 per cent, so its absence does not exclude the diagnosis."),
  ("Why aspirate before antibiotics?", "Because giving antibiotics first substantially reduces the chance of growing the organism, and knowing which bacterium is involved directs weeks of treatment."),
  ("Do crystals in the fluid rule out infection?", "No. Gout and septic arthritis can occur together, and finding crystals has led to many missed infections."),
  ("How is it treated?", "By draining the joint, with repeated aspiration or surgical washout, plus intravenous antibiotics for three to four weeks, longer for a prosthetic joint."),
  ("What about a child who will not walk?", "A limping child or an infant who will not move a limb needs urgent assessment, as hip infection in a baby can show only as reluctance to move the leg.")],
 [],
 [SA],
 [("Gout", "/gout/"), ("Osteoarthritis", "/osteoarthritis/"), ("Fever in children", "/fever-in-children/")],
 groups=["Bones and joints", "Infections"],
 blurb="One hot joint that cannot be moved: aspirate first, antibiotics second, and do not wait for a fever.",
 search="septic arthritis hot swollen joint aspiration synovial white cell count Staphylococcus aureus Kingella kingae gonococcal washout prosthetic joint infection limping child")

fact("acute-appendicitis", "Acute Appendicitis: Pain That Moves to the Right",
 "Acute appendicitis explained: central pain that shifts to the right iliac fossa, why diagnosis is still hard, and what the antibiotics-versus-surgery trials actually showed.",
 "Acute appendicitis", "Acute appendicitis",
 "The appendix becomes obstructed, inflamed and eventually perforates. It is the commonest surgical emergency of the abdomen, and despite being described for over a century it remains genuinely difficult to diagnose, particularly in the very young, the elderly and in pregnancy.",
 "<h2>The classic sequence</h2>\n"
 "<ul><li><b>Vague central abdominal pain first,</b> poorly localised, because the inflamed appendix produces visceral pain referred to the midline around the umbilicus</li>"
 "<li><b>Nausea, loss of appetite</b> and sometimes vomiting, usually after the pain starts. Pain before vomiting is characteristic; the reverse suggests gastroenteritis.</li>"
 "<li><b>Then the pain shifts</b> to the right iliac fossa over 12 to 24 hours, becoming sharp and localised, as the inflammation reaches the parietal peritoneum</li>"
 "<li><b>Worse with movement, coughing and going over speed bumps</b></li>"
 "<li><b>Low-grade fever</b></li></ul>\n"
 "<p>Only around half of patients have the full classic picture. A retrocaecal appendix may cause flank pain, a pelvic one may cause diarrhoea and urinary symptoms, and in pregnancy the appendix is displaced upwards.</p>\n"
 "<h2>Examination and tests</h2>\n"
 "<ul><li><b>Tenderness at McBurney's point,</b> with guarding and percussion tenderness. Rebound by deep pressure then sudden release is unkind and adds little.</li>"
 "<li><b>Rovsing sign</b> (pain in the right iliac fossa on pressing the left), <b>psoas</b> and <b>obturator</b> signs, each of limited sensitivity</li>"
 "<li><b>Bloods:</b> raised white cells and CRP. A normal white count and CRP together make it considerably less likely but do not exclude it.</li>"
 "<li><b>Urinalysis</b> to exclude urinary infection, and a <b>pregnancy test</b> in anyone who could be pregnant, every time</li>"
 "<li><b>Scoring systems</b> such as Alvarado or the Appendicitis Inflammatory Response score, useful for stratifying rather than deciding</li>"
 "<li><b>Imaging:</b> ultrasound first in children and in pregnancy, CT in adults where the diagnosis is uncertain, which has reduced the rate of negative operations substantially. MRI in pregnancy where ultrasound is inconclusive.</li></ul>\n"
 "<h2>What it is mistaken for</h2>\n"
 "<ul><li><b>Mesenteric adenitis</b> in children, often after a viral illness</li>"
 "<li><b>Ovarian cyst rupture or torsion, ectopic pregnancy, pelvic inflammatory disease</b></li>"
 "<li><b>Urinary tract infection and renal colic</b></li>"
 "<li><b>Gastroenteritis,</b> which is the most dangerous mislabel, and <b>Meckel's diverticulitis</b></li>"
 "<li><b>Crohn's disease</b> affecting the terminal ileum</li></ul>\n"
 "<h2>Antibiotics or surgery</h2>\n"
 "<p>This has genuinely changed. The CODA randomised trial compared antibiotics with appendicectomy for uncomplicated appendicitis. At longer follow-up, around half of those treated with antibiotics had still not had their appendix removed, and antibiotics were not inferior on the primary measure of general health status. The trade-off is clear:</p>\n"
 "<ul><li><b>Antibiotics avoid an operation</b> for roughly half of people, which matters for those who cannot easily take time off or who have reasons to avoid anaesthesia</li>"
 "<li><b>But around half go on to have surgery anyway,</b> and the presence of an appendicolith predicts failure</li>"
 "<li><b>Appendicectomy remains the standard</b> for complicated appendicitis with perforation or abscess, and for most people who want the problem settled definitively</li>"
 "<li><b>Laparoscopic appendicectomy</b> is the usual operation, as day surgery or an overnight stay</li>"
 "<li><b>An appendix abscess</b> is often managed with antibiotics and drainage first, with consideration of later removal</li></ul>\n"
 "<h2>Go to an emergency department if</h2>\n"
 "<ul><li>Abdominal pain moves to the lower right and is getting worse</li>"
 "<li>It hurts to move, cough or go over bumps in a car</li>"
 "<li>There is pain with fever and vomiting, particularly in a child who has gone quiet</li>"
 "<li>Pain suddenly eases and then the whole abdomen becomes painful and rigid, which suggests perforation</li></ul>\n",
 [("What are the symptoms of appendicitis?", "Vague central abdominal pain that shifts to the lower right over 12 to 24 hours, with loss of appetite, nausea and low-grade fever, worse on movement and coughing."),
  ("Does a normal blood test rule it out?", "No. A normal white cell count and CRP together make appendicitis less likely but do not exclude it, which is why imaging and reassessment are used."),
  ("Can appendicitis be treated with antibiotics?", "For uncomplicated appendicitis, yes in many cases. In the CODA trial about half of those given antibiotics had still not needed surgery at longer follow-up."),
  ("Who should still have surgery?", "People with perforation or an abscess, those with an appendicolith which predicts antibiotic failure, and anyone who prefers a definitive solution."),
  ("What is it commonly mistaken for?", "Mesenteric adenitis in children, ovarian cyst problems, ectopic pregnancy, urinary infection, renal colic and gastroenteritis."),
  ("Why does the pain move?", "Early pain is visceral and referred to the midline. When the inflammation reaches the lining of the abdominal wall it becomes sharp and localised over the appendix.")],
 [],
 [APP],
 [("Gallstones", "/gallstones/"), ("Gastro", "/gastro/"), ("Inflammatory bowel disease", "/inflammatory-bowel-disease/")],
 groups=["Gut"],
 blurb="Central pain that shifts to the right and hurts over speed bumps: about half can now skip the operation.",
 search="acute appendicitis McBurney point Rovsing sign Alvarado score appendicectomy appendectomy CODA trial antibiotics appendicolith perforation mesenteric adenitis")

fact("psittacosis", "Psittacosis: Pneumonia From a Bird",
 "Psittacosis explained: Chlamydia psittaci from parrots, pigeons and poultry causing fever, headache and pneumonia, the lawn-mowing outbreaks, and why doxycycline is the treatment.",
 "Psittacosis", "Psittacosis",
 "A bacterial infection caught from birds, usually by inhaling dried droppings. It causes about a week of fever, severe headache and a dry cough, and the pneumonia on the chest X-ray typically looks worse than the person does. The bird is often not obviously sick.",
 "<h2>Where it comes from</h2>\n"
 "<ul><li><b>Psittacine birds:</b> parrots, cockatoos, budgerigars, lorikeets, which is where the name comes from</li>"
 "<li><b>Pigeons, doves, poultry and wild birds,</b> which is why the broader term ornithosis is sometimes used</li>"
 "<li><b>Inhalation of aerosolised dried droppings, feather dust and respiratory secretions.</b> Brief or indirect exposure can be enough.</li>"
 "<li><b>Occupational risk:</b> bird owners and breeders, pet shop and aviary workers, veterinarians, poultry processors</li>"
 "<li><b>Mowing and gardening:</b> clusters in rural Australia have been linked to mowing lawns or working in gardens contaminated with bird droppings, without any direct bird contact. This is the exposure people do not think to mention.</li>"
 "<li><b>Infected birds often appear well,</b> or have only ruffled feathers, diarrhoea or reduced appetite, and shed the organism under stress such as transport or overcrowding</li>"
 "<li>Person-to-person transmission is very rare</li></ul>\n"
 "<h2>The illness</h2>\n"
 "<ul><li><b>Incubation</b> typically 5 to 14 days, sometimes longer</li>"
 "<li><b>Abrupt fever and rigors</b></li>"
 "<li><b>Severe headache,</b> often the dominant complaint and disproportionate to everything else</li>"
 "<li><b>Dry cough,</b> usually without much sputum</li>"
 "<li><b>Muscle aches, malaise</b></li>"
 "<li><b>Pneumonia,</b> with chest X-ray changes that commonly look more impressive than the clinical state</li>"
 "<li><b>Relative bradycardia,</b> a pulse slower than expected for the fever</li>"
 "<li><b>Less often:</b> hepatitis, endocarditis (a cause of culture-negative endocarditis), encephalitis, myocarditis, and a transient rash</li></ul>\n"
 "<h2>Diagnosis</h2>\n"
 "<ul><li><b>Ask about birds</b>, including pigeons on a balcony, a neighbour's aviary, lawn mowing and gardening. This is the whole diagnosis, and the question is rarely asked.</li>"
 "<li><b>Serology,</b> traditionally the mainstay, needing paired samples three to four weeks apart to show a fourfold rise</li>"
 "<li><b>PCR</b> on respiratory samples, which is faster and more specific and is now preferred where available</li>"
 "<li><b>It will not respond to beta-lactams,</b> so community-acquired pneumonia that fails to improve on amoxicillin is a prompt to reconsider</li>"
 "<li><b>Notification</b> to public health, which is how aviary and workplace clusters are found</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Doxycycline</b> is the treatment of choice, usually for 10 to 14 days, with rapid defervescence within 24 to 48 hours</li>"
 "<li><b>Macrolides</b> such as azithromycin for children and in pregnancy</li>"
 "<li><b>Relapse</b> can occur if treatment is too short, hence the longer course</li>"
 "<li><b>Severe cases</b> may need admission and intravenous therapy; mortality is low with appropriate treatment but was substantial before antibiotics</li></ul>\n"
 "<h2>Prevention</h2>\n"
 "<ul><li>Wet down aviaries and cages before cleaning, to avoid raising dust, and wear a fitted mask</li>"
 "<li>Isolate and have new or sick birds checked by a vet</li>"
 "<li>Avoid dry sweeping or hosing of dried droppings, and wear a mask when mowing areas with heavy bird activity</li>"
 "<li>Wash hands after handling birds, cages or feeders</li>"
 "<li>Keep bird areas uncrowded and well ventilated, since stress increases shedding</li></ul>\n",
 [("What is psittacosis?", "An infection with Chlamydia psittaci caught from birds, usually by inhaling dried droppings or feather dust. It causes fever, severe headache and pneumonia."),
  ("Which birds carry it?", "Parrots, cockatoos and budgerigars, but also pigeons, doves, poultry and wild birds. Infected birds often look perfectly well."),
  ("Can you catch it without owning a bird?", "Yes. Clusters in rural Australia have been linked to mowing lawns or gardening where bird droppings have accumulated, with no direct bird contact."),
  ("What is the treatment?", "Doxycycline for 10 to 14 days, with azithromycin used in children and pregnancy. Fever usually settles within a day or two of starting."),
  ("Why does the pneumonia not respond to usual antibiotics?", "Because Chlamydia psittaci has no cell wall, so beta-lactams such as amoxicillin do not work. Pneumonia failing to improve on amoxicillin should prompt reconsideration."),
  ("How can it be prevented?", "Wet down cages before cleaning, wear a mask, avoid dry sweeping of droppings, wash hands after handling birds, and keep aviaries uncrowded and ventilated.")],
 [],
 [PSI],
 [("Pneumonia", "/pneumonia/"), ("Q fever", "/q-fever/"), ("Cough", "/cough/")],
 groups=["Infections", "Lungs and breathing"],
 blurb="Fever, a splitting headache and a chest X-ray worse than the patient: ask about birds, and about mowing.",
 search="psittacosis Chlamydia psittaci ornithosis parrot pigeon aviary lawn mowing pneumonia doxycycline relative bradycardia culture negative endocarditis")

fact("cat-scratch-disease", "Cat-Scratch Disease: A Swollen Gland Weeks After the Scratch",
 "Cat-scratch disease explained: Bartonella henselae from kittens causing a tender lymph node near the scratch, why most cases need no antibiotics, and the unusual forms.",
 "Cat-scratch disease", "Cat-scratch disease",
 "A scratch or bite from a cat, usually a kitten, is followed a week or two later by a small bump at the site and then a tender swollen lymph node draining that area. It is common, mostly in children, and the great majority resolve without any treatment at all.",
 "<h2>How it happens</h2>\n"
 "<p><i>Bartonella henselae</i> circulates among cats and is spread between them by cat fleas. Infected cats are bacteraemic but entirely well, carrying the organism in their saliva and on their claws from grooming. Kittens are much more likely to be bacteraemic than adult cats.</p>\n"
 "<p>People are infected when a cat scratches or bites, or licks broken skin. Occasionally fleas or ticks transmit it directly.</p>\n"
 "<h2>The typical course</h2>\n"
 "<ul><li><b>3 to 10 days after the scratch:</b> a small red papule or pustule at the site, often overlooked</li>"
 "<li><b>1 to 3 weeks later:</b> a tender, enlarged lymph node in the draining area, most often axillary, cervical or epitrochlear. The node can become large, red and occasionally suppurate.</li>"
 "<li><b>Mild systemic symptoms:</b> low-grade fever, malaise, headache, aches</li>"
 "<li><b>Resolution over two to four months</b> without treatment in most cases</li></ul>\n"
 "<p>It belongs on the list for any unexplained lymphadenopathy and for fever of unknown origin, because the scratch is routinely forgotten and the cat is well.</p>\n"
 "<h2>Less common forms</h2>\n"
 "<ul><li><b>Parinaud oculoglandular syndrome:</b> conjunctivitis with a swollen pre-auricular node on the same side, from rubbing the eye after handling a cat</li>"
 "<li><b>Hepatosplenic disease:</b> prolonged fever with multiple small lesions in the liver and spleen on imaging, a recognised cause of fever of unknown origin in children</li>"
 "<li><b>Neuroretinitis</b> with sudden visual loss and a macular star on fundoscopy</li>"
 "<li><b>Encephalopathy,</b> which can cause seizures but usually resolves fully</li>"
 "<li><b>Endocarditis,</b> a cause of culture-negative endocarditis</li>"
 "<li><b>Bacillary angiomatosis</b> in people with advanced HIV: vascular skin lesions that respond to antibiotics</li></ul>\n"
 "<h2>Diagnosis</h2>\n"
 "<ul><li><b>History of cat exposure</b> plus regional lymphadenopathy, which is often enough</li>"
 "<li><b>Serology:</b> a high IgG titre, usually above 1:256, supports the diagnosis</li>"
 "<li><b>PCR</b> on node aspirate or tissue, which is more specific</li>"
 "<li><b>The organism is difficult to culture,</b> so culture is not routinely useful</li>"
 "<li><b>Ultrasound or CT</b> for hepatosplenic disease</li>"
 "<li><b>Needle aspiration</b> of a fluctuant node for symptom relief; incision and drainage is avoided as it can leave a chronic sinus</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Most cases need none.</b> Observation, analgesia and warm compresses, with resolution over weeks to months.</li>"
 "<li><b>Azithromycin</b> for five days speeds the reduction in node size in one small randomised study, and is often used for large or uncomfortable nodes</li>"
 "<li><b>Longer combination therapy</b> for hepatosplenic disease, endocarditis, neuroretinitis or disease in the immunocompromised</li>"
 "<li><b>Reassurance about the cat:</b> the cat does not need treating or rehoming, and immunity after infection appears durable</li></ul>\n"
 "<h2>Reducing the risk</h2>\n"
 "<ul><li>Keep cats, especially kittens, free of fleas, which is what prevents spread between cats</li>"
 "<li>Avoid rough play that provokes scratching, and do not let cats lick open wounds</li>"
 "<li>Wash any scratch or bite promptly with soap and water</li>"
 "<li>People who are immunocompromised should choose an adult cat over a kitten and keep it indoors and flea-free</li></ul>\n",
 [("What is cat-scratch disease?", "An infection with Bartonella henselae from a cat scratch, bite or lick, causing a small bump at the site and then a tender swollen lymph node draining that area."),
  ("How long after the scratch does the lump appear?", "A small papule appears 3 to 10 days after the scratch, and the swollen lymph node follows one to three weeks later."),
  ("Does it need antibiotics?", "Usually not. Most cases resolve over two to four months without treatment. Azithromycin for five days is used for large or uncomfortable nodes."),
  ("Is the cat sick?", "No. Infected cats, especially kittens, carry the bacterium in their blood and saliva while appearing completely well. Fleas spread it between cats."),
  ("What are the unusual forms?", "Conjunctivitis with a swollen node in front of the ear, prolonged fever with liver and spleen lesions, sudden visual loss from neuroretinitis, and endocarditis."),
  ("Does the cat need to be rehomed?", "No. Keeping the cat free of fleas, avoiding rough play and washing scratches promptly is sufficient.")],
 [],
 [CSD],
 [("Lymphoma", "/lymphoma/"), ("Bites and stings", "/bites-and-stings/"), ("Conjunctivitis", "/conjunctivitis/")],
 groups=["Infections", "Babies and children"],
 blurb="A tender gland a fortnight after a kitten scratch: usually nothing to treat, and the cat is fine.",
 search="cat-scratch disease Bartonella henselae lymphadenopathy kitten flea Parinaud oculoglandular hepatosplenic neuroretinitis azithromycin fever unknown origin")

fact("leprosy", "Leprosy: Hansen's Disease, and Why the Nerves Matter Most",
 "Leprosy explained: a slow-growing mycobacterium damaging skin and nerves, the numb patch that is the earliest sign, multidrug therapy that cures it, and the reactions that cause disability.",
 "Leprosy", "Leprosy",
 "A chronic infection with <i>Mycobacterium leprae</i> that targets skin and peripheral nerves. It is curable with multidrug therapy, it is barely contagious, and almost all the disability it causes comes from nerve damage and from the immune reactions that occur during and after treatment, not from the bacterium directly.",
 "<h2>The organism</h2>\n"
 "<p><i>M. leprae</i> grows extraordinarily slowly, dividing roughly every two weeks, and cannot be cultured in the laboratory. It prefers cooler tissue, which is why it affects the skin, the superficial nerves, the nose, the ears and the testes rather than the deep organs. Incubation averages five years and can be twenty.</p>\n"
 "<p>Transmission is probably by respiratory droplets during prolonged close contact. Around 95 per cent of people are naturally immune. Armadillos in the Americas and red squirrels in Britain are known animal reservoirs.</p>\n"
 "<h2>The spectrum</h2>\n"
 "<p>How the disease behaves depends almost entirely on the person's immune response:</p>\n"
 "<ul><li><b>Tuberculoid (paucibacillary):</b> strong cell-mediated response, few organisms. One or a few well-defined, dry, <b>numb</b> skin patches with thickened nerves nearby. Nerve damage can be severe but localised.</li>"
 "<li><b>Lepromatous (multibacillary):</b> weak cell-mediated response, enormous numbers of organisms. Widespread symmetrical nodules and thickened skin, loss of eyebrows, nasal collapse, and diffuse symmetrical nerve damage.</li>"
 "<li><b>Borderline forms</b> in between, which are the least stable and most prone to reactions</li></ul>\n"
 "<h2>The earliest sign worth knowing</h2>\n"
 "<p>A skin patch with <b>reduced or absent sensation</b>. Any hypopigmented or reddish patch that is numb to light touch, pinprick or temperature should raise leprosy in anyone from an endemic area. Thickened, palpable peripheral nerves, particularly the ulnar at the elbow, the common peroneal at the knee and the great auricular in the neck, are the other key finding.</p>\n"
 "<h2>Why disability happens</h2>\n"
 "<p>Not from the infection eating tissue, which is a persistent myth. Fingers and toes are lost because sensation is gone: repeated unnoticed burns, cuts and pressure lead to ulceration, infection and bone resorption. Weakness causes clawing of the hand and foot drop. Loss of corneal sensation and eyelid closure leads to blindness. All of it is preventable with protective care once sensation is lost.</p>\n"
 "<h2>Leprosy reactions</h2>\n"
 "<p>These are immune-mediated episodes that occur before, during or after treatment, and they are the main cause of permanent nerve damage. They are emergencies.</p>\n"
 "<ul><li><b>Type 1 (reversal) reaction:</b> existing lesions become red and swollen, with acute nerve pain, tenderness and sudden loss of function. Treated with corticosteroids, promptly.</li>"
 "<li><b>Type 2 (erythema nodosum leprosum):</b> crops of painful nodules with fever and systemic illness, in multibacillary disease. Treated with steroids, and thalidomide where it is available and pregnancy can be excluded.</li>"
 "<li><b>Reactions are not treatment failure,</b> and multidrug therapy is continued through them</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>WHO multidrug therapy,</b> provided free worldwide: rifampicin, dapsone and clofazimine, for six months in paucibacillary and twelve months in multibacillary disease</li>"
 "<li><b>The person is non-infectious within days</b> of starting rifampicin, which matters enormously for the stigma around it</li>"
 "<li><b>Nerve function testing</b> at diagnosis and through treatment, because silent nerve damage is common</li>"
 "<li><b>Protective care:</b> daily inspection of hands and feet, protective footwear, eye care, and physiotherapy</li>"
 "<li><b>Single-dose rifampicin post-exposure prophylaxis</b> for contacts reduces their risk by around half and is recommended by WHO</li>"
 "<li><b>Address the stigma,</b> which remains the most harmful part of the disease in many communities and is based on an entirely outdated picture of it</li></ul>\n"
 "<p>Australia has a small number of cases each year, mostly in people from endemic countries, with a historical burden in the Northern Territory and the Kimberley.</p>\n",
 [("Is leprosy still around?", "Yes. Over 100,000 new cases are diagnosed worldwide each year, mainly in India, Brazil and Indonesia. Australia sees a small number, mostly in people from endemic countries."),
  ("How contagious is leprosy?", "Barely. Around 95 per cent of people are naturally immune, transmission requires prolonged close contact, and a person becomes non-infectious within days of starting rifampicin."),
  ("What is the earliest sign?", "A skin patch with reduced or absent sensation, often pale or reddish. Thickened peripheral nerves, particularly at the elbow, knee and neck, are the other key finding."),
  ("Why do people lose fingers and toes?", "Not because the infection eats them. Sensation is lost, so repeated unnoticed injuries, burns and pressure cause ulceration, infection and bone loss."),
  ("Can it be cured?", "Yes. WHO multidrug therapy with rifampicin, dapsone and clofazimine cures it, over six months for paucibacillary and twelve months for multibacillary disease, and is provided free."),
  ("What is a leprosy reaction?", "An immune-mediated flare during or after treatment that causes acute nerve damage. It is an emergency treated with corticosteroids, and it is not a sign the treatment has failed.")],
 [],
 [LEP],
 [("Buruli ulcer", "/buruli-ulcer/"), ("Podoconiosis", "/podoconiosis/"), ("Travel vaccines", "/travel-vaccines/")],
 groups=["Infections", "Skin"],
 blurb="A numb skin patch and a thickened nerve: curable in months, and the damage is from lost sensation, not rot.",
 search="leprosy Hansen disease Mycobacterium leprae tuberculoid lepromatous numb patch thickened nerves multidrug therapy rifampicin dapsone clofazimine type 1 reversal reaction erythema nodosum leprosum stigma")

fact("mumps", "Mumps: Swollen Cheeks and the Complications Behind Them",
 "Mumps explained: parotid swelling from a paramyxovirus, why outbreaks still occur in vaccinated young adults, orchitis and deafness, and the question of a third MMR dose.",
 "Mumps", "Mumps",
 "A viral infection of the salivary glands, giving the characteristic swelling in front of and below the ear that pushes the earlobe outwards. Vaccination has made it uncommon, but outbreaks continue to occur in vaccinated young adults because immunity fades.",
 "<h2>The illness</h2>\n"
 "<ul><li><b>Incubation</b> 16 to 18 days</li>"
 "<li><b>Prodrome:</b> fever, headache, muscle aches, malaise and loss of appetite for a day or two</li>"
 "<li><b>Parotitis:</b> swelling of one or both parotid glands, which pushes the earlobe up and out and obscures the angle of the jaw. Pain is worse with sour foods and chewing, and the opening of the parotid duct inside the cheek is red.</li>"
 "<li><b>Both sides</b> in about 70 per cent, often a few days apart</li>"
 "<li><b>Resolution</b> over about a week</li>"
 "<li><b>Up to a third of infections cause no parotitis at all,</b> presenting as a non-specific respiratory illness, which is how outbreaks spread unseen</li></ul>\n"
 "<p>People are infectious from a couple of days before the swelling until about five days after, which is the basis for exclusion from work, school and university.</p>\n"
 "<h2>Complications</h2>\n"
 "<ul><li><b>Orchitis</b> in 15 to 30 per cent of post-pubertal males, usually one side, four to eight days after the parotitis, with severe pain, swelling and fever. Some testicular atrophy is common afterwards but infertility is uncommon.</li>"
 "<li><b>Oophoritis</b> in around 5 per cent of post-pubertal females, causing pelvic pain</li>"
 "<li><b>Aseptic meningitis</b> in up to 10 per cent, usually mild and self-limiting</li>"
 "<li><b>Encephalitis,</b> rare but serious</li>"
 "<li><b>Sensorineural hearing loss,</b> usually one side. Before vaccination, mumps was a leading cause of acquired deafness in children.</li>"
 "<li><b>Pancreatitis</b> with abdominal pain and vomiting</li>"
 "<li><b>In pregnancy,</b> an increased risk of miscarriage in the first trimester, though it does not cause birth defects</li></ul>\n"
 "<h2>Why vaccinated people still get it</h2>\n"
 "<p>MMR is highly effective against measles and rubella, but mumps protection wanes over about a decade. Outbreaks therefore cluster in university students, military recruits and sports teams, who were vaccinated as children and now live in close quarters. A third dose of MMR has been shown to boost mumps-specific antibody levels in young adults, although the increase is modest and relatively short-lived, and third doses are used in outbreak control rather than routinely.</p>\n"
 "<p>Vaccinated people who do get mumps have milder disease and fewer complications, so waning immunity is an argument for boosters in outbreaks rather than against vaccination.</p>\n"
 "<h2>Diagnosis and management</h2>\n"
 "<ul><li><b>PCR on a buccal or parotid duct swab,</b> the preferred test, ideally within three days of swelling</li>"
 "<li><b>Serology</b> is less reliable in vaccinated people, in whom IgM is often negative</li>"
 "<li><b>Notify public health</b> promptly, as contact tracing and exclusion limit spread</li>"
 "<li><b>No specific treatment:</b> analgesia, fluids, soft food and cold or warm compresses, whichever suits</li>"
 "<li><b>Avoid sour foods and drinks,</b> which provoke painful salivation</li>"
 "<li><b>Orchitis:</b> rest, scrotal support, ice and analgesia. Testicular pain and swelling should always be assessed, since torsion must be excluded.</li>"
 "<li><b>Exclusion</b> for five days from the onset of swelling</li></ul>\n"
 "<h2>What else causes parotid swelling</h2>\n"
 "<ul><li>Bacterial parotitis, usually one side, in a dehydrated or unwell older person, with pus expressible from the duct</li>"
 "<li>Salivary stones, which swell with meals</li>"
 "<li>Other viruses including Epstein-Barr, influenza and HIV</li>"
 "<li>Sjogren's syndrome, sarcoidosis and IgG4-related disease</li>"
 "<li>Tumours, which are usually firm and one-sided without fever</li></ul>\n",
 [("What does mumps look like?", "Swelling of one or both parotid glands in front of and below the ear, which pushes the earlobe up and out, with fever, headache and pain worse on chewing or with sour foods."),
  ("Why do vaccinated people still get mumps?", "Because mumps immunity from MMR wanes over about a decade. Outbreaks cluster in university students and others living in close quarters, though vaccinated people have milder disease."),
  ("Does mumps cause infertility?", "Orchitis affects 15 to 30 per cent of post-pubertal males and some testicular shrinkage is common afterwards, but infertility is uncommon."),
  ("Can mumps cause deafness?", "Yes. Sensorineural hearing loss, usually in one ear, is a recognised complication, and before vaccination mumps was a leading cause of acquired deafness in children."),
  ("Should I have a third MMR dose?", "A third dose boosts mumps antibodies in young adults, but the increase is modest and short-lived, so it is used in outbreak control rather than routinely."),
  ("How long should someone stay away from others?", "Five days from the onset of the swelling. People are infectious from a couple of days beforehand, which is why outbreaks spread before anyone is diagnosed.")],
 [],
 [MUM],
 [("Measles", "/measles/"), ("Sjogren's syndrome", "/sjogrens-syndrome/"), ("Travel vaccines", "/travel-vaccines/")],
 groups=["Infections", "Babies and children"],
 blurb="Swelling that pushes the earlobe out, and outbreaks in vaccinated twenty-year-olds because immunity fades.",
 search="mumps parotitis paramyxovirus MMR waning immunity third dose orchitis aseptic meningitis sensorineural hearing loss outbreak university exclusion")
