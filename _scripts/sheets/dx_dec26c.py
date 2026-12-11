# Dxtective answers without fact sheets, batch C (11 Dec 2026).
# Run: python3 _scripts/gen_sheets.py _scripts/sheets/dx_dec26c.py
BACM = ("Majava E, Renko M, Kuitunen I. Benign acute childhood myositis: a scoping review. Eur J Pediatr 2024;183:4641-7", "https://doi.org/10.1007/s00431-024-05786-y")
LYN = ("Peltomaki P et al. Lynch syndrome genetics and clinical implications. Gastroenterology 2023;164:783-99", "https://doi.org/10.1053/j.gastro.2022.08.058")
RP = ("Bledsoe TJ, Nath SK, Decker RH. Radiation pneumonitis. Clin Chest Med 2017;38:201-8", "https://doi.org/10.1016/j.ccm.2016.12.004")
PCD = ("Despotes KA et al. Primary ciliary dyskinesia: a clinical review. Cells 2024;13:974", "https://doi.org/10.3390/cells13110974")
SMS = ("Homick JL. Space motion sickness. Acta Astronaut 1979;6:1259-72", "https://doi.org/10.1016/0094-5765(79)90119-x")
CA = ("Fusco N et al. Traumatic corneal abrasion. Cureus 2019;11:e4396", "https://doi.org/10.7759/cureus.4396")
NFCI = ("Zafren K. Nonfreezing cold injury (trench foot). Int J Environ Res Public Health 2021;18:10482", "https://doi.org/10.3390/ijerph181910482")
NPH = ("Tipton PW et al. Normal pressure hydrocephalus, or Hakim syndrome: review and update. Neurol Neurochir Pol 2024;58:8-20", "https://doi.org/10.5603/pjnns.97343")

fact("benign-acute-childhood-myositis", "Benign Acute Childhood Myositis: Sore Calves After the Flu",
 "Benign acute childhood myositis: a child who suddenly cannot walk on their calves a few days after influenza, with a very high creatine kinase. Alarming, almost always harmless, and better in a week.",
 "Benign acute childhood myositis", "Benign acute childhood myositis",
 "A school-aged child gets over the flu, then wakes up unable to walk properly. Both calves hurt, they tiptoe or refuse to stand, and the creatine kinase comes back at ten or twenty times normal. It looks like something terrible and it almost always settles in under a week.",
 "<h2>The picture</h2>\n"
 "<ul><li><b>Age:</b> school-aged, on average around 7, and about twice as common in boys</li>"
 "<li><b>Timing:</b> two to four days after a flu-like illness, as the fever is settling</li>"
 "<li><b>Calf pain in both legs,</b> the dominant symptom, present in more than 9 in 10</li>"
 "<li><b>Refusal or inability to walk,</b> in about half; children walk on their toes with short stiff steps, or will not weight-bear at all</li>"
 "<li><b>Calves tender to squeeze,</b> with normal power when tested lying down and normal reflexes</li>"
 "<li><b>No rash, no joint swelling, no back pain, no fever by this point</b></li></ul>\n"
 "<h2>What causes it</h2>\n"
 "<p>Influenza B is the virus most often found, followed by influenza A. Enteroviruses, coxsackievirus, adenovirus, parainfluenza, respiratory syncytial virus and herpes simplex have all been reported too, so a negative flu swab does not change the diagnosis. The muscle inflammation is thought to be a transient immune response rather than direct viral invasion.</p>\n"
 "<h2>The blood test that frightens everyone</h2>\n"
 "<p>Creatine kinase is high, typically several hundred to several thousand units per litre, and sometimes far higher. CRP is usually only mildly raised, and the white cell count is often normal or low. The important partner test is urine dipstick and kidney function, because the one real complication is rhabdomyolysis with myoglobin damaging the kidneys. That is rare, but it is the reason the CK is checked at all.</p>\n"
 "<h2>What it is not</h2>\n"
 "<ul><li><b>Not Guillain-Barre syndrome.</b> Power and reflexes are preserved, and the problem is pain, not weakness.</li>"
 "<li><b>Not septic arthritis or osteomyelitis.</b> Those are one-sided, febrile, and the pain is at a joint or bone rather than in the muscle belly.</li>"
 "<li><b>Not deep vein thrombosis.</b> Bilateral, in a child, after flu, with no swelling.</li>"
 "<li><b>Not juvenile dermatomyositis.</b> That comes on over weeks with proximal weakness and a characteristic rash, not abruptly in the calves.</li>"
 "<li><b>Not growing pains.</b> Those are night-time, intermittent and never stop a child walking.</li></ul>\n"
 "<h2>Treatment and recovery</h2>\n"
 "<p>Rest, fluids and simple analgesia. Most children are walking normally within three to seven days and the CK normalises over one to three weeks. Many are admitted briefly, usually for a day or two, mainly to watch the kidneys and repeat the CK. No steroids, no antibiotics, no physiotherapy needed. It can recur with a later viral illness, but that is uncommon.</p>\n"
 "<h2>See a doctor the same day if</h2>\n"
 "<ul><li>Your child suddenly will not walk or weight-bear</li>"
 "<li>The urine turns dark, cola-coloured or tea-coloured</li>"
 "<li>They are passing much less urine than usual</li>"
 "<li>There is true weakness, numbness, or trouble breathing or swallowing</li>"
 "<li>One leg only is affected, or there is fever with a hot swollen joint</li></ul>\n",
 [("What is benign acute childhood myositis?", "Short-lived inflammation of the calf muscles a few days after a viral illness, usually influenza B, in a school-aged child. It causes sudden calf pain and difficulty walking and settles within a week."),
  ("Why can my child not walk after the flu?", "The calf muscles are inflamed and painful, so children tiptoe or refuse to stand. Power is actually normal when tested lying down. It is the pain, not weakness, that stops them walking."),
  ("Is a very high creatine kinase dangerous?", "The level itself is not what matters. The concern is rhabdomyolysis affecting the kidneys, which is rare, so urine colour and kidney function are checked. The CK falls on its own over one to three weeks."),
  ("How long does it last?", "Most children walk normally again within three to seven days. No specific treatment is needed beyond rest, fluids and simple pain relief."),
  ("Can it happen again?", "Occasionally, with a later viral infection, but recurrence is uncommon.")],
 [],
 [BACM],
 [("Flu (influenza)", "/influenza/"), ("Fever in children", "/fever-in-children/"), ("Flu, COVID and colds", "/flu-and-covid/")],
 groups=["Babies and children", "Infections"],
 blurb="Sudden calf pain and refusal to walk a few days after flu, with an alarming creatine kinase: better in under a week.",
 search="benign acute childhood myositis BACM calf pain influenza B creatine kinase child not walking toe walking rhabdomyolysis")

fact("lynch-syndrome", "Lynch Syndrome: The Inherited Cancer Risk Worth Knowing About",
 "Lynch syndrome explained: inherited mismatch repair faults raising the risk of bowel, endometrial and other cancers, who should be tested, and the colonoscopy and aspirin that change the outcome.",
 "Lynch syndrome", "Lynch syndrome",
 "An inherited fault in the cell's DNA proofreading machinery. It accounts for around 3 in 100 bowel and endometrial cancers, raises the lifetime risk of several cancers substantially, and is the most actionable inherited cancer syndrome there is: regular colonoscopy and, for many, daily aspirin genuinely change what happens.",
 "<h2>What goes wrong</h2>\n"
 "<p>Four genes, MLH1, MSH2, MSH6 and PMS2, plus the related EPCAM, run the mismatch repair system that corrects copying errors when DNA is replicated. Inherit one faulty copy and every cell is one hit away from losing proofreading altogether. Where that happens, mutations accumulate rapidly, especially in short repeated sequences, which is the microsatellite instability that marks these tumours.</p>\n"
 "<p>It is autosomal dominant, so each child of an affected parent has a 50 per cent chance of inheriting it.</p>\n"
 "<h2>The cancer risks</h2>\n"
 "<p>Risk depends heavily on which gene is affected, which is why gene-specific figures have replaced the old single number:</p>\n"
 "<ul><li><b>Bowel cancer:</b> the main risk, highest with MLH1 and MSH2, considerably lower with PMS2</li>"
 "<li><b>Endometrial cancer:</b> comparable to bowel cancer risk in women, and often the first cancer to appear</li>"
 "<li><b>Ovarian, stomach, small bowel, pancreatic, biliary, urinary tract and brain</b> cancers at lower but raised rates</li>"
 "<li><b>Sebaceous skin tumours,</b> the combination once called Muir-Torre syndrome</li>"
 "<li><b>Younger onset</b> than sporadic cancers, and a tendency to right-sided bowel cancers that progress faster from polyp to cancer</li></ul>\n"
 "<h2>Who should be tested</h2>\n"
 "<ul><li>Everyone diagnosed with bowel or endometrial cancer now has their tumour tested for mismatch repair loss, by immunohistochemistry or microsatellite instability. This universal tumour screening is how most cases are found.</li>"
 "<li>A family history of bowel, endometrial or related cancers, particularly under 50 or across generations</li>"
 "<li>Relatives of anyone with a confirmed Lynch variant, through predictive genetic testing and counselling</li></ul>\n"
 "<p>An abnormal tumour result is not the diagnosis: MLH1 loss is most often caused by an acquired change in the tumour itself, so BRAF and methylation testing sort that out before germline testing.</p>\n"
 "<h2>What actually reduces the risk</h2>\n"
 "<ul><li><b>Colonoscopy every one to two years,</b> starting in the twenties or thirties depending on the gene. This is the single most effective measure, and it prevents cancer rather than just finding it earlier.</li>"
 "<li><b>Aspirin.</b> The CAPP2 randomised trial found that regular aspirin roughly halved bowel cancer incidence in Lynch syndrome, with the benefit emerging years later and persisting long after the tablets stopped. Dose is still being refined.</li>"
 "<li><b>Risk-reducing hysterectomy and removal of ovaries</b> once childbearing is complete, usually discussed from around 40, since there is no effective endometrial or ovarian screening.</li>"
 "<li><b>Awareness of symptoms,</b> particularly abnormal bleeding, and prompt investigation rather than waiting for the next scheduled test.</li>"
 "<li><b>Immunotherapy</b> works unusually well in mismatch repair deficient cancers, which has transformed treatment when a cancer does occur.</li></ul>\n"
 "<h2>The point about family</h2>\n"
 "<p>A diagnosis in one person identifies a whole family who can be tested and then protected. This is the rare situation where a genetic result leads directly to prevention, so it is worth pursuing the testing and worth having the awkward conversations with relatives.</p>\n",
 [("What is Lynch syndrome?", "An inherited fault in one of the DNA mismatch repair genes, which raises the lifetime risk of bowel, endometrial and several other cancers. It is passed on in an autosomal dominant pattern."),
  ("How is Lynch syndrome diagnosed?", "Usually by testing a bowel or endometrial tumour for loss of mismatch repair proteins, then confirming with a blood test for the inherited gene variant. Relatives are then offered predictive testing."),
  ("What cancer screening is recommended in Lynch syndrome?", "Colonoscopy every one to two years from the twenties or thirties, depending on the gene involved. There is no effective ovarian or endometrial screening, so risk-reducing surgery is discussed instead."),
  ("Does aspirin help in Lynch syndrome?", "Yes. In the CAPP2 randomised trial, regular aspirin roughly halved bowel cancer incidence, with the benefit appearing years later and lasting after the aspirin stopped."),
  ("If I have Lynch syndrome, will my children?", "Each child has a 50 per cent chance of inheriting the variant. Testing is usually offered in adulthood, timed to when screening would begin.")],
 [],
 [LYN],
 [("Bowel cancer", "/bowel-cancer/"), ("Cancer screening", "/cancer-screening/"), ("Ovarian cancer", "/ovarian-cancer/")],
 groups=["Gut", "Other"],
 blurb="An inherited proofreading fault behind 3 in 100 bowel and endometrial cancers, and the one where screening and aspirin really work.",
 search="Lynch syndrome hereditary nonpolyposis colorectal cancer HNPCC MLH1 MSH2 MSH6 PMS2 mismatch repair microsatellite instability CAPP2 aspirin Muir-Torre")

fact("radiation-pneumonitis", "Radiation Pneumonitis: Breathlessness Weeks After Radiotherapy",
 "Radiation pneumonitis explained: cough, breathlessness and fever one to three months after chest radiotherapy, the shadow that stops at the treatment field, and why steroids are the mainstay.",
 "Radiation pneumonitis", "Radiation pneumonitis",
 "Inflammation of the lung caused by radiotherapy to the chest, appearing one to three months after treatment finishes. The giveaway on imaging is a shadow with straight edges that ignores the anatomy and follows the shape of the radiation field instead.",
 "<h2>When it appears</h2>\n"
 "<p>Typically four to twelve weeks after the last fraction, occasionally as early as two weeks or as late as six months. Anyone who had radiotherapy for lung, breast, oesophageal or thymic cancer, or for mediastinal lymphoma, is at risk. Reported rates vary widely with technique and dose, and modern conformal planning has reduced them considerably.</p>\n"
 "<h2>Symptoms</h2>\n"
 "<ul><li><b>Dry cough,</b> usually the first thing</li>"
 "<li><b>Breathlessness on exertion,</b> progressing over days to weeks</li>"
 "<li><b>Low-grade fever,</b> which is what sends most people down the antibiotic path first</li>"
 "<li><b>Chest discomfort or pleuritic pain</b></li>"
 "<li>Many cases are mild or picked up on imaging with no symptoms at all</li></ul>\n"
 "<h2>How it is recognised</h2>\n"
 "<p>There is no diagnostic test. It is a clinical diagnosis resting on the timing, the radiotherapy history and the imaging pattern:</p>\n"
 "<ul><li><b>CT</b> shows ground-glass change or consolidation confined to the irradiated volume, often with a sharp, geometric border that crosses lobar boundaries. That border is the single most useful sign.</li>"
 "<li><b>Infection must be excluded,</b> including pneumonia, and in people on chemotherapy or steroids, Pneumocystis</li>"
 "<li><b>Other mimics:</b> cancer progression, pulmonary embolism, drug-induced lung injury from the chemotherapy or immunotherapy given alongside, and heart failure</li>"
 "<li><b>Lung function</b> shows a restrictive pattern with reduced gas transfer</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Mild cases</b> often need nothing more than cough suppression and observation</li>"
 "<li><b>Moderate to severe:</b> prednisone at moderate to high dose, tapered slowly over four to twelve weeks. Tapering too quickly is the commonest reason it flares again.</li>"
 "<li><b>Oxygen, and treatment of any coexisting infection</b></li>"
 "<li><b>Steroid-sparing agents</b> such as azathioprine or ciclosporin for the few who cannot be weaned</li>"
 "<li><b>Pneumocystis prophylaxis</b> where the steroid course will be long</li>"
 "<li><b>Smoking cessation support</b>, which matters both for recovery and for the underlying cancer</li></ul>\n"
 "<h2>What follows</h2>\n"
 "<p>Most people recover, although many are left with a patch of radiation fibrosis in that part of the lung: permanent scarring that appears on later scans, usually with volume loss and retraction. It is generally stable and asymptomatic, but it has to be recognised so it is not mistaken for recurrent cancer. Immunotherapy given after chest radiotherapy appears to raise the risk of pneumonitis, which is an active area of attention.</p>\n"
 "<h2>Contact your oncology team if</h2>\n"
 "<ul><li>You develop a new cough or increasing breathlessness in the months after chest radiotherapy</li>"
 "<li>You have a fever, or feel generally unwell with the breathlessness</li>"
 "<li>Your breathing worsens quickly, or you are breathless at rest: this needs same-day assessment</li></ul>\n",
 [("What is radiation pneumonitis?", "Inflammation of the lung caused by radiotherapy to the chest, appearing one to three months after treatment. It causes dry cough, breathlessness and sometimes a low fever."),
  ("How is radiation pneumonitis different from pneumonia?", "The timing after radiotherapy and the imaging: the shadowing is confined to the treated area, often with a straight geometric edge that ignores the usual anatomy of the lung."),
  ("How is it treated?", "Mild cases are observed. Moderate or severe cases are treated with prednisone, tapered slowly over four to twelve weeks, because reducing it too fast commonly causes a flare."),
  ("Does the lung recover?", "Most people recover, but many are left with a stable patch of scarring in the treated area, called radiation fibrosis, which shows on later scans and is usually symptom free."),
  ("Can it be prevented?", "Not entirely, but modern conformal radiotherapy planning that limits the dose to healthy lung has substantially reduced how often it happens.")],
 [],
 [RP],
 [("Lung cancer", "/lung-cancer/"), ("Cough", "/cough/"), ("Pneumonia", "/pneumonia/")],
 groups=["Lungs and breathing", "Other"],
 blurb="Cough and breathlessness a month or two after chest radiotherapy, with a shadow that follows the treatment field.",
 search="radiation pneumonitis radiotherapy lung injury radiation fibrosis ground glass geometric border prednisone chest radiotherapy breathlessness")

fact("primary-ciliary-dyskinesia", "Primary Ciliary Dyskinesia: When the Cilia Stop Sweeping",
 "Primary ciliary dyskinesia and Kartagener syndrome explained: wet cough from birth, constant sinus and ear infection, bronchiectasis, situs inversus and infertility, and how it is diagnosed.",
 "Primary ciliary dyskinesia", "Primary ciliary dyskinesia",
 "The tiny hairs that sweep mucus out of the airways do not beat properly. The result is a lifetime of wet cough, blocked sinuses and glue ear, and eventually bronchiectasis. Because the same cilia set left from right in the embryo, about half of people have their organs mirrored, and that combination is Kartagener syndrome.",
 "<h2>What cilia do, and what goes wrong</h2>\n"
 "<p>Motile cilia line the airways, the sinuses, the middle ear, the fallopian tubes and the ventricles of the brain, and the sperm tail is a modified version of the same machine. They beat in coordinated waves to move mucus. In primary ciliary dyskinesia a protein in that machinery is faulty, so the cilia are immotile, beat weakly or beat out of step. Mucus sits still, and bacteria settle in it.</p>\n"
 "<p>More than 50 genes have been implicated, inherited in a mostly autosomal recessive pattern. Which gene is involved shapes how severe the lung disease is.</p>\n"
 "<h2>The clinical picture</h2>\n"
 "<ul><li><b>Unexplained breathing difficulty in a full-term newborn,</b> often with oxygen needed for days, which in hindsight is the earliest clue</li>"
 "<li><b>Year-round wet cough from the first weeks of life,</b> never the dry intermittent cough of asthma</li>"
 "<li><b>Constant nasal congestion and rhinitis from infancy</b>, and chronic sinusitis later</li>"
 "<li><b>Recurrent glue ear</b> with hearing loss, often multiple sets of grommets</li>"
 "<li><b>Bronchiectasis</b> developing through childhood and adolescence</li>"
 "<li><b>Situs inversus</b> in roughly half, and more complex heart and organ arrangement in a minority</li>"
 "<li><b>Fertility problems:</b> poor sperm motility in men, and reduced fertility and more ectopic pregnancies in women</li></ul>\n"
 "<p>The combination of situs inversus, bronchiectasis and chronic sinusitis is Kartagener syndrome, which is primary ciliary dyskinesia with mirrored organs rather than a separate disease.</p>\n"
 "<h2>Diagnosis</h2>\n"
 "<p>There is no single gold-standard test, which is why diagnosis is often delayed into adolescence or adulthood. The combination used is:</p>\n"
 "<ul><li><b>Nasal nitric oxide,</b> which is characteristically very low. A good screening test from about age five.</li>"
 "<li><b>High-speed video microscopy</b> of a nasal brushing, to watch the beat pattern</li>"
 "<li><b>Transmission electron microscopy</b> of the ciliary cross-section, which shows the structural defect in most but not all</li>"
 "<li><b>Genetic panel testing,</b> now central, and the only way to confirm some forms where structure looks normal</li>"
 "<li><b>Immunofluorescent staining</b> of ciliary proteins</li></ul>\n"
 "<p>A recent viral infection damages cilia temporarily, so tests are repeated when well. Cystic fibrosis is excluded first, since it presents similarly.</p>\n"
 "<h2>Treatment</h2>\n"
 "<p>There is no treatment for the cilia themselves, so the work is clearing mucus and protecting the lungs, borrowed largely from cystic fibrosis care:</p>\n"
 "<ul><li><b>Daily airway clearance physiotherapy</b> and exercise, the foundation of management</li>"
 "<li><b>Prompt, often prolonged antibiotics</b> for exacerbations, guided by sputum cultures</li>"
 "<li><b>Nasal saline rinses</b> and sinus care</li>"
 "<li><b>Hearing monitoring,</b> with hearing aids often preferred over repeated grommets</li>"
 "<li><b>Vaccination,</b> including influenza and pneumococcal</li>"
 "<li><b>Avoiding tobacco smoke</b> entirely</li>"
 "<li><b>Specialist multidisciplinary care,</b> fertility advice and genetic counselling</li></ul>\n"
 "<p>Lung function declines more slowly than in cystic fibrosis and most people have a normal or near-normal lifespan, but the earlier it is diagnosed the better the lungs do.</p>\n",
 [("What is primary ciliary dyskinesia?", "An inherited condition in which the tiny hairs that sweep mucus out of the airways do not beat properly, causing a lifelong wet cough, sinus and ear infections and eventually bronchiectasis."),
  ("What is Kartagener syndrome?", "Primary ciliary dyskinesia in a person whose organs are mirrored left to right. The classic triad is situs inversus, bronchiectasis and chronic sinusitis."),
  ("Why do half of people have reversed organs?", "The same cilia that clear mucus also establish left and right in the early embryo. When they do not work, which side organs end up on is effectively random."),
  ("How is primary ciliary dyskinesia diagnosed?", "With a combination of tests: low nasal nitric oxide, high-speed video microscopy of a nasal brushing, electron microscopy of the cilia and genetic testing. No single test confirms or excludes it."),
  ("Does it affect fertility?", "Usually. Sperm tails use the same machinery, so men often have poor sperm motility, and women have reduced fertility and a higher rate of ectopic pregnancy."),
  ("Is it the same as cystic fibrosis?", "No, although it presents similarly and uses similar airway clearance treatment. Cystic fibrosis is always excluded first, and lung decline in primary ciliary dyskinesia is generally slower.")],
 [],
 [PCD],
 [("Sinusitis", "/sinusitis/"), ("Cough", "/cough/"), ("Asthma", "/asthma/")],
 groups=["Lungs and breathing", "Babies and children"],
 blurb="Cilia that cannot sweep: wet cough from birth, glue ear, bronchiectasis, and mirrored organs in about half.",
 search="primary ciliary dyskinesia PCD Kartagener syndrome situs inversus bronchiectasis nasal nitric oxide glue ear immotile cilia")

fact("space-motion-sickness", "Space Motion Sickness: Being Seasick in Orbit",
 "Space motion sickness explained: why most astronauts feel sick in their first days in orbit, the sensory conflict behind it, and why landing brings a second round of it.",
 "Space motion sickness", "Space motion sickness",
 "Within hours of reaching orbit, most astronauts feel queasy, and many vomit. The balance organs in the inner ear are built for gravity, and without it they keep reporting things the eyes do not agree with. It resolves in two to four days, and then comes back on the way home.",
 "<h2>Why weightlessness upsets the balance system</h2>\n"
 "<p>The inner ear holds two kinds of sensor. The semicircular canals detect rotation and work normally in orbit. The otoliths detect linear acceleration and tilt by means of small crystals resting on a sensitive membrane, and they only work because gravity pulls those crystals down. In weightlessness the pull disappears, so tilting the head no longer produces the expected otolith signal while the canals still report the turn. The brain receives two accounts of the same movement that cannot both be right.</p>\n"
 "<p>That mismatch is sensory conflict, the same mechanism behind seasickness and car sickness, which is why the symptoms are identical. An older theory blamed the headward shift of body fluids in weightlessness; research has not supported it.</p>\n"
 "<h2>What it feels like</h2>\n"
 "<ul><li>Stomach awareness and nausea, often starting within the first hours</li>"
 "<li>Vomiting, frequently sudden and with little warning, which is the operational problem in a spacesuit</li>"
 "<li>Pallor, cold sweating, headache, drowsiness and apathy, the cluster sometimes called the sopite syndrome</li>"
 "<li>Worse with head movement, especially pitching the head forward, and with floating-upside-down visual cues</li>"
 "<li>Loss of appetite and reduced performance on the tasks that matter most early in a mission</li></ul>\n"
 "<p>It affects roughly two-thirds of crew to some degree, and susceptibility is not well predicted by how someone copes with motion on Earth. It resolves as the brain reweights its inputs, usually within two to four days, after which crew become remarkably resistant to provocative motion.</p>\n"
 "<h2>The return trip</h2>\n"
 "<p>Re-entry reverses the problem. The otoliths, now recalibrated for weightlessness, suddenly receive gravity again and over-report tilt. This is <b>entry motion sickness</b>, with nausea, unsteadiness and a strong illusion of tumbling when the head is moved, and it is why astronauts are carried from the capsule and why landing day is scheduled carefully. It settles over days, while full balance recovery after long missions takes weeks.</p>\n"
 "<h2>What helps</h2>\n"
 "<ul><li><b>Promethazine</b> by injection is the mainstay in flight, effective but sedating</li>"
 "<li><b>Scopolamine,</b> with or without a stimulant to offset the drowsiness</li>"
 "<li><b>Keeping head movements slow and minimal</b> in the first days, and keeping a consistent visual up</li>"
 "<li><b>Preflight adaptation training</b> in rotating and tilting devices, with modest benefit</li>"
 "<li><b>Scheduling demanding tasks and spacewalks</b> after the first few days</li></ul>\n"
 "<h2>Why it matters on Earth</h2>\n"
 "<p>Space motion sickness is the cleanest natural experiment on the vestibular system available, because it removes one input entirely. Much of what is known about how the brain reweights balance information, and about rehabilitation after inner ear injury, came out of studying astronauts adapting and then re-adapting.</p>\n",
 [("What is space motion sickness?", "Nausea, vomiting and malaise in the first days of spaceflight, caused by conflict between the balance organs of the inner ear and the eyes when gravity is removed."),
  ("Why do astronauts get sick in space?", "The otolith organs detect tilt using crystals held down by gravity. In weightlessness they stop reporting tilt while the rotation sensors keep working, so the brain gets contradictory signals."),
  ("How long does it last?", "Usually two to four days, as the brain reweights its balance inputs. After that, crew become unusually resistant to motion sickness."),
  ("Do astronauts get sick coming home?", "Yes. Entry motion sickness happens when gravity returns and the recalibrated balance organs over-report tilt, causing nausea and unsteadiness that settles over days."),
  ("What treatment do astronauts use?", "Injected promethazine is the mainstay in flight, sometimes with scopolamine. Slow head movements and scheduling demanding work for later in the mission also help.")],
 [],
 [SMS],
 [("Vertigo sorter", "/tools/vertigo/"), ("Travel vaccines", "/travel-vaccines/"), ("Rare conditions", "/rare-conditions/")],
 groups=["Ears and nose", "Travel and outdoors"],
 blurb="Weightlessness silences the tilt sensors while the rotation sensors keep talking: seasickness in orbit, then again on landing.",
 search="space motion sickness astronaut nausea sensory conflict otolith weightlessness entry motion sickness promethazine sopite syndrome vestibular adaptation")

fact("corneal-abrasion", "Corneal Abrasion: A Scratched Eye and What Not To Do",
 "Corneal abrasion explained: a scratched cornea from a fingernail, branch or contact lens, why patching and anaesthetic drops are out, and the warning signs that mean something worse.",
 "Corneal abrasion", "Corneal abrasion",
 "A scratch through the surface layer of the cornea. It hurts out of all proportion, because the cornea is the most densely innervated tissue in the body, and most heal completely within two days. The important part is recognising the few that are not simple abrasions at all.",
 "<h2>How it happens</h2>\n"
 "<ul><li>A fingernail, usually a toddler's, which is the classic adult presentation</li>"
 "<li>A branch, leaf or piece of mulch while gardening</li>"
 "<li>Contact lenses: insertion, removal, or sleeping in them</li>"
 "<li>Make-up applicators, paper edges, airbag deployment, pets</li>"
 "<li>Grinding, sanding or welding, where a foreign body is often still present</li></ul>\n"
 "<h2>Symptoms</h2>\n"
 "<ul><li><b>Sharp pain and a gritty foreign body sensation,</b> worse on blinking</li>"
 "<li><b>Watering, redness and light sensitivity</b></li>"
 "<li><b>Blurred vision</b> if the scratch crosses the centre of the cornea</li>"
 "<li><b>Difficulty keeping the eye open,</b> and spasm of the lids</li></ul>\n"
 "<h2>How it is assessed</h2>\n"
 "<ul><li><b>Visual acuity first,</b> on every eye injury, before anything else</li>"
 "<li><b>Fluorescein and a blue light,</b> which makes the abrasion glow green</li>"
 "<li><b>Lid eversion</b> to look for a retained foreign body under the upper lid: vertical linear scratches are the sign that one is still there</li>"
 "<li><b>Checking for signs of something more serious:</b> a distorted pupil, a shallow anterior chamber, blood or pus in the chamber, a fluorescein stream running away from the wound (Seidel sign), or any history of a high-velocity fragment</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Topical antibiotic</b> ointment or drops for several days, and always for a contact lens wearer or a scratch from organic matter</li>"
 "<li><b>Oral analgesia,</b> and a short-acting cycloplegic drop for a large painful abrasion</li>"
 "<li><b>Lubricating ointment,</b> which also helps the lid glide</li>"
 "<li><b>Stop contact lens wear</b> until fully healed and reviewed</li>"
 "<li><b>Review within 24 to 48 hours</b> for anything other than a tiny peripheral scratch</li></ul>\n"
 "<h2>What not to do</h2>\n"
 "<ul><li><b>Do not take home local anaesthetic drops.</b> They abolish the pain but also the protective blink reflex and they slow healing, and repeated use has caused corneal melting and permanent vision loss. This remains debated for very short supervised courses, but it is not something to be sent home with.</li>"
 "<li><b>Do not patch the eye.</b> Trials show patching does not speed healing or reduce pain, and it removes depth perception and binocular vision for driving.</li>"
 "<li><b>Do not use steroid drops</b> without an ophthalmologist, because a missed herpes simplex or fungal infection will be made dramatically worse.</li>"
 "<li><b>Do not rub the eye,</b> and do not try to remove an embedded object yourself.</li></ul>\n"
 "<h2>Go to an emergency department or eye clinic the same day if</h2>\n"
 "<ul><li>Vision is reduced, or getting worse</li>"
 "<li>The injury involved grinding, welding, a hammer and chisel or anything fired at speed</li>"
 "<li>There is chemical splash: irrigate immediately for at least 20 minutes first, then go</li>"
 "<li>The pupil looks an odd shape, or there is blood or pus visible in the eye</li>"
 "<li>Pain or redness is worsening after 48 hours rather than settling, which may mean an infected ulcer</li>"
 "<li>You wear contact lenses and the eye is painful with a white spot on the cornea</li></ul>\n"
 "<h2>Recurrent erosion</h2>\n"
 "<p>Some abrasions, particularly from fingernails and paper, leave a weak patch of surface that lifts again months or years later. The giveaway is sudden severe pain on first opening the eyes in the morning. It is treated with long-term lubricating ointment at night and sometimes a minor procedure, and it is worth warning people about at the time of the original injury.</p>\n",
 [("How long does a corneal abrasion take to heal?", "Most heal completely within 24 to 48 hours, because the surface layer of the cornea regenerates quickly. Larger abrasions can take a few days."),
  ("Should a scratched eye be patched?", "No. Trials have shown patching does not speed healing or reduce pain, and it removes depth perception, which matters for driving and work."),
  ("Can I use numbing eye drops at home?", "No. Local anaesthetic drops remove the protective blink reflex, slow healing, and with repeated use have caused permanent damage to the cornea."),
  ("When is a scratched eye an emergency?", "If vision is reduced, the injury involved grinding, welding or a high-speed fragment, there was a chemical splash, the pupil looks abnormal, or pain and redness worsen after two days."),
  ("Why does the same eye hurt again months later?", "Some abrasions leave a weakly attached patch of surface that lifts again, usually on first opening the eyes in the morning. This is recurrent corneal erosion and it responds to night-time lubricating ointment.")],
 [],
 [CA],
 [("Conjunctivitis", "/conjunctivitis/"), ("Dry eye", "/dry-eye/"), ("Burns and scalds", "/burns-and-scalds/")],
 groups=["Other"],
 blurb="A scratched cornea hurts far more than it should: no patching, no take-home anaesthetic drops, and heals in two days.",
 search="corneal abrasion scratched eye cornea fluorescein foreign body contact lens recurrent corneal erosion eye patch anaesthetic drops Seidel")

fact("trench-foot", "Trench Foot: Cold and Wet, Without Freezing",
 "Trench foot, or nonfreezing cold injury, explained: feet kept cold and damp for hours to days, the four stages, the painful hyperaemic phase, and why rapid rewarming is the wrong instinct.",
 "Trench foot", "Trench foot",
 "Nerve and blood vessel injury from feet kept cold and wet for hours or days, without ever freezing. It took tens of thousands of soldiers out of the First World War and it still appears today in hikers, fishermen, flood responders, festival-goers and people sleeping rough.",
 "<h2>What it takes</h2>\n"
 "<p>Temperatures anywhere from just above freezing up to about 15 degrees, plus moisture, plus time: usually more than 12 hours, sometimes several days. Freezing is not required, which is what separates it from frostbite. Immobility, tight boots, dehydration and poor nutrition all make it more likely, because they reduce blood flow to the skin.</p>\n"
 "<p>Modern names are nonfreezing cold injury or immersion foot. The hands can be affected the same way.</p>\n"
 "<h2>The four stages</h2>\n"
 "<ul><li><b>During exposure:</b> the foot is cold, numb, and looks pale or mottled. Most people lose sensation for at least half an hour, and often do not realise anything is wrong.</li>"
 "<li><b>After exposure, before rewarming:</b> the foot stays cold, pale and numb, with weak pulses. This phase can last hours to days.</li>"
 "<li><b>The hyperaemic phase:</b> the foot becomes hot, swollen and bright red, with intense burning pain, and pulses become bounding. This is the worst part and it can last weeks. People often think they are getting worse at this point, when in fact the blood supply has returned.</li>"
 "<li><b>The post-hyperaemic phase:</b> weeks to years of cold sensitivity, excessive sweating, pain on exposure to cold, and altered sensation. This is the lasting legacy.</li></ul>\n"
 "<h2>Why rewarming fast is wrong</h2>\n"
 "<p>The instinct is to warm the feet quickly, as for hypothermia or frostbite. For nonfreezing cold injury this worsens the pain and the swelling of the hyperaemic phase. The advice from cold injury specialists is to rewarm gradually, at room temperature, and then keep the foot cool rather than hot. Do not soak it in warm water, do not put it near a fire or heater, and do not rub or massage it.</p>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Get out of the wet and cold,</b> remove wet boots and socks, dry the feet gently and elevate them</li>"
 "<li><b>Gradual rewarming at ambient temperature,</b> then keep the feet cool and uncovered</li>"
 "<li><b>Pain relief:</b> amitriptyline is probably the most effective option for this particular pain, which is neuropathic. Ordinary analgesics often disappoint.</li>"
 "<li><b>No pressure on the feet</b>: pressure necrosis, not the cold itself, is what causes most tissue loss</li>"
 "<li><b>Watch for infection,</b> which is the other cause of tissue loss</li>"
 "<li><b>Specialist review</b> for persistent pain and cold sensitivity, which can be long lasting and disabling</li></ul>\n"
 "<p>Tissue loss is uncommon in nonfreezing cold injury alone. Where toes are lost, there has usually been pressure, infection, or actual freezing as well.</p>\n"
 "<h2>Prevention</h2>\n"
 "<ul><li><b>Change into dry socks at least once a day,</b> which is the single most effective measure</li>"
 "<li><b>Keep moving.</b> Immobility is a major contributor.</li>"
 "<li><b>Boots that are not tight,</b> with room for a dry sock and for swelling</li>"
 "<li><b>Eat and drink properly;</b> dehydration and low energy reduce skin blood flow</li>"
 "<li><b>Dry and air the feet whenever there is a chance,</b> and check them if sensation is reduced</li></ul>\n",
 [("What is trench foot?", "Injury to the nerves and small blood vessels of the foot from being cold and wet for many hours or days, without the tissue ever freezing. It is also called nonfreezing cold injury or immersion foot."),
  ("How is trench foot different from frostbite?", "Frostbite involves actual freezing of tissue, usually well below zero. Trench foot happens at temperatures above freezing and requires moisture and prolonged exposure."),
  ("Why do the feet become hot, red and painful?", "That is the hyperaemic phase, when blood flow returns. It is the most painful stage and can last weeks, but it signals recovery of circulation rather than deterioration."),
  ("Should I warm the feet up quickly?", "No. Rapid rewarming worsens the pain and swelling. Rewarm gradually at room temperature and then keep the feet cool, with no fire, heater, hot water or massage."),
  ("How do you prevent trench foot?", "Change into dry socks at least daily, keep moving, wear boots that are not tight, and eat and drink properly. Drying and airing the feet whenever possible is the key habit."),
  ("Do people lose toes from trench foot?", "Rarely from the cold injury itself. Tissue loss usually means there was also pressure on the foot, infection, or genuine freezing.")],
 [],
 [NFCI],
 [("Raynaud's", "/raynauds/"), ("Heatstroke", "/heatstroke/"), ("Burns and scalds", "/burns-and-scalds/")],
 groups=["Travel and outdoors", "Skin"],
 blurb="Cold and wet for hours, never frozen: numb feet, then a brutal hot red phase, then years of cold sensitivity.",
 search="trench foot nonfreezing cold injury immersion foot hyperaemic phase cold sensitivity hiking flood dry socks amitriptyline")

fact("normal-pressure-hydrocephalus", "Normal Pressure Hydrocephalus: Walking, Water and Memory",
 "Normal pressure hydrocephalus (Hakim syndrome) explained: a magnetic gait, incontinence and slowed thinking in an older person, the lumbar drain test, and the shunt that can reverse it.",
 "Normal pressure hydrocephalus", "Normal pressure hydrocephalus",
 "Fluid-filled ventricles enlarge in an older brain while the pressure measures normal, producing a shuffling magnetic gait, urinary incontinence and slowed thinking. It matters because, almost uniquely among the causes of dementia-like decline, it has an operation that can reverse it.",
 "<h2>The triad</h2>\n"
 "<ul><li><b>Gait disturbance,</b> and it comes first. Short shuffling steps, feet wide apart, turning in several small steps, and difficulty lifting the feet, as though they are stuck to the floor, hence the word magnetic. Falls are common.</li>"
 "<li><b>Urinary urgency and then incontinence,</b> typically later</li>"
 "<li><b>Cognitive slowing:</b> slow processing, poor attention and apathy, rather than the prominent memory loss of Alzheimer's disease</li></ul>\n"
 "<p>All three are common in older people for many other reasons, which is exactly why this is hard. The gait problem leading the picture is the most useful pointer. The syndrome is increasingly called Hakim syndrome, after Salomon Hakim who described it, partly because calling it idiopathic has become difficult to defend.</p>\n"
 "<h2>What is actually going on</h2>\n"
 "<p>Cerebrospinal fluid absorption appears to be impaired, so the ventricles enlarge even though the measured pressure sits in the normal range. The evidence now points to several contributing factors rather than one: small vessel disease of the brain, reduced compliance of the venous and lymphatic drainage, and congenital or genetic predisposition. Small vessel disease coexists so often that it is part of the picture rather than an alternative explanation.</p>\n"
 "<h2>How it is assessed</h2>\n"
 "<ul><li><b>MRI or CT</b> showing ventricles enlarged out of proportion to any shrinkage of the brain, with a narrow angle at the top of the lateral ventricles and crowded folds at the vertex</li>"
 "<li><b>A large-volume lumbar puncture,</b> removing 30 to 50 millilitres of fluid, with the walking carefully measured and filmed before and a few hours after. Improvement supports the diagnosis.</li>"
 "<li><b>External lumbar drainage</b> over two to three days where the tap is equivocal, which is the most reliable predictor of benefit from surgery</li>"
 "<li><b>Assessment of everything else contributing to the gait:</b> neuropathy, spinal stenosis, Parkinson's disease, vision, joints, medicines, alcohol. Treating those is often where the real gains are.</li></ul>\n"
 "<p>No test is perfect, and the imaging appearance alone is not enough: large ventricles are common in older people who do not have the syndrome.</p>\n"
 "<h2>Treatment</h2>\n"
 "<p>A ventriculoperitoneal shunt, a valve and tube draining fluid from a ventricle into the abdomen. Programmable valves and better surgical technique have cut the rates of over-drainage, subdural collections and infection that gave shunts a poor reputation.</p>\n"
 "<ul><li><b>Gait improves most,</b> and most reliably, often within weeks</li>"
 "<li><b>Continence often improves</b></li>"
 "<li><b>Cognition improves least,</b> particularly where it has been impaired for a long time or where Alzheimer's pathology coexists</li>"
 "<li><b>Earlier surgery does better,</b> which is the argument for not watching and waiting too long</li>"
 "<li><b>Shunt valves need adjustment</b> over time, and sudden deterioration after a good response usually means the shunt has failed rather than the disease has advanced</li></ul>\n"
 "<h2>See a doctor if</h2>\n"
 "<ul><li>An older person's walking changes to short shuffling steps with feet that seem stuck to the floor</li>"
 "<li>Walking difficulty comes before, or clearly outweighs, any memory problem</li>"
 "<li>Falls are becoming frequent</li>"
 "<li>Urinary incontinence develops alongside a change in walking</li></ul>\n"
 "<p>It is worth asking the question specifically, because this is the one presentation of apparent dementia where an operation can give someone their walking back.</p>\n",
 [("What is normal pressure hydrocephalus?", "Enlargement of the fluid-filled ventricles of the brain, with normal measured pressure, causing a shuffling gait, urinary incontinence and slowed thinking in older people."),
  ("What are the three symptoms of normal pressure hydrocephalus?", "Gait disturbance, urinary incontinence and cognitive slowing. The walking problem usually comes first and is the most useful clue."),
  ("How is it diagnosed?", "By imaging showing disproportionately enlarged ventricles, plus improvement in walking after removing a large volume of cerebrospinal fluid by lumbar puncture, or after a few days of lumbar drainage."),
  ("Can normal pressure hydrocephalus be treated?", "Yes. A ventriculoperitoneal shunt drains fluid from a ventricle into the abdomen. Walking improves most reliably, continence often improves, and thinking improves least."),
  ("Is it a form of dementia?", "No, although it can look like one. It is important precisely because it is one of the few causes of dementia-like decline that can be partly reversed."),
  ("Why is it being called Hakim syndrome?", "After Salomon Hakim, who first described it. The older name implied the cause was unknown, but vascular, absorption and genetic factors are now recognised as contributing.")],
 [],
 [NPH],
 [("Types of incontinence", "/incontinence/"), ("Lowering your dementia risk", "/dementia-prevention/"), ("Frontotemporal dementia", "/frontotemporal-dementia/")],
 groups=["Brain and nerves", "Other"],
 blurb="Shuffling magnetic gait, incontinence and slowed thinking in an older person: one of the few reversible causes.",
 search="normal pressure hydrocephalus NPH Hakim syndrome magnetic gait ventriculoperitoneal shunt lumbar drain tap test Evans index incontinence dementia reversible")
