# Dxtective answers without fact sheets, batch I (11 Dec 2026).
# Run: python3 _scripts/gen_sheets.py _scripts/sheets/dx_dec26i.py
UGIB = ("Wilkins T, Wheeler B, Carpenter M. Upper gastrointestinal bleeding in adults: evaluation and management. Am Fam Physician 2020;101:294-300", "https://pubmed.ncbi.nlm.nih.gov/32109037/")
IE = ("Delgado V et al. 2023 ESC guidelines for the management of endocarditis. Eur Heart J 2023;44:3948-4042", "https://doi.org/10.1093/eurheartj/ehad193")
IRU = ("Sando JJ, Usher K, Buettner P. 'To swim or not to swim': the impact of jellyfish stings causing Irukandji syndrome in tropical Queensland. J Clin Nurs 2010;19:109-17", "https://doi.org/10.1111/j.1365-2702.2009.03034.x")
MCA = ("Quinlivan R, Beynon RJ, Martinuzzi A. Pharmacological and nutritional treatment for McArdle disease (glycogen storage disease type V). Cochrane Database Syst Rev 2008;(2):CD003458", "https://doi.org/10.1002/14651858.CD003458.pub3")
WHIP = ("Boumaza A et al. Whipple's disease and Tropheryma whipplei infections: from bench to bedside. Lancet Infect Dis 2022;22:e280-91", "https://doi.org/10.1016/S1473-3099(22)00128-1")
QF = ("Redden P et al. Q fever: immune responses and novel vaccine strategies. Future Microbiol 2023;18:1185-96", "https://doi.org/10.2217/fmb-2023-0117")
TTS = ("Ghadri JR et al. International expert consensus document on takotsubo syndrome (part I). Eur Heart J 2018;39:2032-46", "https://doi.org/10.1093/eurheartj/ehy076")
STR = ("Gordon CA et al. Strongyloidiasis. Nat Rev Dis Primers 2024;10:6", "https://doi.org/10.1038/s41572-023-00490-x")

fact("mallory-weiss-tear", "Mallory-Weiss Tear: Blood After the Vomiting Started",
 "Mallory-Weiss tear explained: a tear at the junction of oesophagus and stomach from forceful vomiting, why the order of events matters, and the far more dangerous condition it can be confused with.",
 "Mallory-Weiss tear", "Mallory-Weiss tear",
 "A longitudinal tear in the lining where the oesophagus meets the stomach, caused by a sudden rise in pressure during forceful vomiting or retching. The telling detail is the order: several episodes of vomiting first, then blood. Most stop bleeding on their own.",
 "<h2>What happens</h2>\n"
 "<p>Violent retching generates a sharp pressure gradient across the gastro-oesophageal junction. The mucosa and submucosa split longitudinally, usually on the gastric side, tearing into the small arteries beneath. It accounts for roughly 5 per cent of upper gastrointestinal bleeding.</p>\n"
 "<h2>Who and when</h2>\n"
 "<ul><li><b>Binge drinking,</b> the classic setting, and the reason it appears in emergency departments after holidays and celebrations</li>"
 "<li><b>Gastroenteritis</b> with repeated vomiting</li>"
 "<li><b>Hyperemesis gravidarum</b> in pregnancy</li>"
 "<li><b>Chemotherapy-induced vomiting,</b> bulimia nervosa, severe coughing, straining, or seizures</li>"
 "<li><b>Hiatus hernia</b> increases the risk, as it changes the mechanics at the junction</li>"
 "<li><b>Anticoagulants, antiplatelets, portal hypertension and low platelets</b> make a tear bleed more</li></ul>\n"
 "<h2>The order of events</h2>\n"
 "<p>Classically: several episodes of vomiting of stomach contents, and <b>then</b> blood. Blood from the first vomit points elsewhere, to an ulcer or varices. Asking which came first is the single most useful question, and it is free.</p>\n"
 "<ul><li><b>Haematemesis:</b> bright red blood or coffee-ground material</li>"
 "<li><b>Melaena</b> if enough blood has passed through</li>"
 "<li><b>Epigastric or back pain,</b> usually mild</li>"
 "<li><b>Light-headedness or fainting</b> if the bleeding is significant</li></ul>\n"
 "<h2>The one it must not be confused with</h2>\n"
 "<p><b>Boerhaave syndrome</b> is a full-thickness rupture of the oesophagus from the same mechanism. It is a surgical emergency with a high mortality, and the features that separate it are severe chest pain, breathlessness, sweating and a very unwell patient, sometimes with surgical emphysema felt as crackling under the skin of the neck. A Mallory-Weiss tear does not make someone look that sick. If there is any doubt, urgent CT with contrast is indicated.</p>\n"
 "<h2>Assessment and treatment</h2>\n"
 "<ul><li><b>Assess circulation first:</b> pulse, blood pressure, postural change, and intravenous access</li>"
 "<li><b>Bloods</b> including full blood count, coagulation, liver and renal function, and crossmatch</li>"
 "<li><b>A risk score</b> such as the Glasgow-Blatchford, which identifies people at very low risk who may not need admission</li>"
 "<li><b>Endoscopy</b> within 24 hours for significant bleeding, which both confirms the diagnosis and treats it with adrenaline injection, clips, banding or coagulation</li>"
 "<li><b>Proton pump inhibitor,</b> usually started on presentation</li>"
 "<li><b>Antiemetics</b> to stop the cycle of further retching</li>"
 "<li><b>Transfuse</b> when haemoglobin falls below about 70 g/L in a stable patient</li>"
 "<li><b>Angiographic embolisation or surgery</b> for the rare case that endoscopy cannot control</li>"
 "<li><b>Address the cause:</b> alcohol, eating disorder, pregnancy sickness or chemotherapy nausea. Treating the tear and ignoring the reason for the vomiting guarantees a repeat.</li></ul>\n"
 "<p>Around 90 per cent stop bleeding spontaneously and the tear heals within a few days. Rebleeding is uncommon in otherwise healthy people and more likely in those with portal hypertension or a coagulopathy.</p>\n"
 "<h2>Go to an emergency department if</h2>\n"
 "<ul><li>You vomit blood, or material that looks like coffee grounds</li>"
 "<li>Your stools are black and tarry</li>"
 "<li>You feel faint, breathless or clammy after vomiting</li>"
 "<li>You have severe chest pain after vomiting, which needs assessment for a full-thickness rupture</li></ul>\n",
 [("What is a Mallory-Weiss tear?", "A longitudinal tear in the lining where the oesophagus meets the stomach, caused by the pressure of forceful vomiting or retching. It causes vomiting of blood."),
  ("Why does the order of symptoms matter?", "In a Mallory-Weiss tear there are usually several episodes of ordinary vomiting first, and then blood. Blood from the very first vomit suggests an ulcer or varices instead."),
  ("Is it dangerous?", "Usually not. Around 90 per cent stop bleeding on their own and heal within days. It becomes serious with heavy bleeding or in people with clotting problems or liver disease."),
  ("What is Boerhaave syndrome?", "A full-thickness rupture of the oesophagus from the same mechanism. It is a surgical emergency, and is distinguished by severe chest pain, breathlessness and a very unwell patient."),
  ("How is it treated?", "Often supportively, with antiemetics and a proton pump inhibitor. Endoscopy within 24 hours is used for significant bleeding and can stop it with clips, adrenaline or banding."),
  ("Can it happen again?", "Yes, if the cause of the vomiting is not addressed. Treating the alcohol use, eating disorder or pregnancy sickness behind it matters as much as treating the tear.")],
 [],
 [UGIB],
 [("Alcohol", "/alcohol/"), ("Reflux and heartburn", "/reflux/"), ("Gastro", "/gastro/")],
 groups=["Gut"],
 blurb="Vomiting first, then blood: a tear at the top of the stomach that usually stops by itself.",
 search="Mallory-Weiss tear haematemesis vomiting blood gastro-oesophageal junction binge drinking Boerhaave syndrome endoscopy Glasgow-Blatchford")

fact("infective-endocarditis", "Infective Endocarditis: An Infection That Settles on a Heart Valve",
 "Infective endocarditis explained: fever with a new murmur, why blood cultures come before antibiotics, the Duke criteria, and who still needs antibiotics before dental work.",
 "Infective endocarditis", "Infective endocarditis",
 "Bacteria settle on a heart valve and build a vegetation of organisms, platelets and fibrin. It presents as prolonged fever with few localising signs, scatters emboli around the body, and destroys the valve. It remains one of the great mimics, and the delay between first symptom and diagnosis is often weeks.",
 "<h2>Who gets it</h2>\n"
 "<ul><li><b>Prosthetic heart valves</b> and other intracardiac material, including pacemaker and defibrillator leads</li>"
 "<li><b>Previous endocarditis,</b> the strongest single risk factor</li>"
 "<li><b>Congenital heart disease,</b> particularly unrepaired cyanotic lesions and repairs with prosthetic material</li>"
 "<li><b>Rheumatic and degenerative valve disease</b></li>"
 "<li><b>Injecting drug use,</b> classically affecting the tricuspid valve and presenting with fever and septic pulmonary emboli rather than a murmur</li>"
 "<li><b>Haemodialysis, indwelling lines and recent healthcare exposure,</b> an increasingly large group</li>"
 "<li><b>Bowel cancer:</b> <i>Streptococcus gallolyticus</i> endocarditis is strongly associated with colonic neoplasia and mandates a colonoscopy</li></ul>\n"
 "<h2>Symptoms and signs</h2>\n"
 "<ul><li><b>Fever,</b> present in most, often low grade and prolonged</li>"
 "<li><b>New or changed murmur,</b> and heart failure if the valve is destroyed</li>"
 "<li><b>Malaise, weight loss, night sweats, anorexia:</b> the picture is frequently mistaken for malignancy</li>"
 "<li><b>Embolic events:</b> stroke, splenic or renal infarct, limb ischaemia, septic pulmonary emboli from right-sided disease</li>"
 "<li><b>Immune phenomena:</b> glomerulonephritis, Roth spots in the eye, Osler nodes (tender nodules on fingers and toes)</li>"
 "<li><b>Vascular phenomena:</b> Janeway lesions (painless palmar macules), splinter haemorrhages, conjunctival haemorrhages, mycotic aneurysm</li></ul>\n"
 "<p>The classic peripheral signs are now uncommon, so their absence means little. Fever plus a murmur, or fever plus an unexplained embolic event, is enough to investigate.</p>\n"
 "<h2>Diagnosis</h2>\n"
 "<ul><li><b>Three sets of blood cultures</b> from separate sites before antibiotics. This is the step that most often goes wrong: giving antibiotics first can render cultures negative for days and leaves the organism unknown for a six-week course of treatment. In a stable patient, waiting a few hours for cultures is correct.</li>"
 "<li><b>Echocardiography:</b> transthoracic first, and transoesophageal where suspicion remains, which is far more sensitive for vegetations, abscess and prosthetic valves</li>"
 "<li><b>The modified Duke criteria,</b> combining microbiological and imaging evidence with clinical features</li>"
 "<li><b>Additional imaging</b> in current guidelines: cardiac CT, PET-CT with FDG for prosthetic valves and devices, and brain imaging, which frequently finds silent emboli</li>"
 "<li><b>Serology or molecular testing</b> for culture-negative causes such as <i>Coxiella burnetii</i>, <i>Bartonella</i> and <i>Tropheryma whipplei</i></li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Prolonged intravenous antibiotics,</b> typically four to six weeks, directed by the organism. Partial oral treatment for selected stable patients is now supported by trial evidence.</li>"
 "<li><b>An endocarditis team</b> of cardiology, cardiac surgery and infectious diseases, which measurably improves outcomes</li>"
 "<li><b>Surgery</b> in around half of cases, for heart failure from valve destruction, uncontrolled infection or abscess, or to prevent embolism from a large mobile vegetation. Timing is a specialist decision and early surgery is often better than waiting.</li>"
 "<li><b>Removal of infected devices</b> where leads or prostheses are involved</li>"
 "<li><b>Looking for the source:</b> teeth, skin, bowel, lines</li></ul>\n"
 "<h2>Prevention</h2>\n"
 "<p>Antibiotic prophylaxis before dental procedures is now restricted to those at highest risk: prosthetic valves or prosthetic material used in valve repair, previous endocarditis, and specified congenital heart disease. For everyone else, routine prophylaxis is no longer recommended.</p>\n"
 "<p>What is recommended for all at-risk people is <b>good dental and skin health</b>: regular dental review, prompt treatment of infections, avoiding piercings and tattoos, and sterile technique with any indwelling line. Day-to-day oral bacteraemia from chewing and brushing vastly exceeds that from a single dental visit, which is the reasoning behind the shift.</p>\n",
 [("What is infective endocarditis?", "An infection of a heart valve or the lining of the heart, in which bacteria form a vegetation that destroys the valve and sheds emboli around the body."),
  ("What are the symptoms?", "Prolonged fever, often low grade, with malaise, weight loss and night sweats, a new or changed heart murmur, and sometimes stroke or other embolic events."),
  ("Why take blood cultures before antibiotics?", "Because antibiotics given first can make cultures negative for days, leaving the organism unknown for a treatment course lasting six weeks."),
  ("How long is the treatment?", "Usually four to six weeks of intravenous antibiotics, directed by the organism, with partial oral treatment now an option for selected stable patients."),
  ("Who needs antibiotics before dental work?", "Only those at highest risk: people with prosthetic valves or prosthetic repair material, previous endocarditis, or specified congenital heart disease."),
  ("Why was routine dental prophylaxis stopped?", "Because everyday bacteraemia from chewing and brushing far exceeds that from a dental visit, and good ongoing dental health matters more than a single dose of antibiotics.")],
 [],
 [IE],
 [("Rheumatic mitral stenosis", "/rheumatic-mitral-stenosis/"), ("Atrial fibrillation", "/atrial-fibrillation/"), ("Early childhood caries", "/early-childhood-caries/")],
 groups=["Heart and lifestyle", "Infections"],
 blurb="Weeks of low-grade fever with a new murmur: three blood cultures before a single dose of antibiotic.",
 search="infective endocarditis vegetation Duke criteria blood cultures transoesophageal echocardiogram Osler nodes Janeway lesions Streptococcus gallolyticus dental prophylaxis")

fact("irukandji-syndrome", "Irukandji Syndrome: A Sting You Barely Feel, Then Agony",
 "Irukandji syndrome explained: a minor sting from a tiny jellyfish in northern Australian waters, followed half an hour later by severe pain, vomiting and a sense of impending doom.",
 "Irukandji syndrome", "Irukandji syndrome",
 "A sting from a thumbnail-sized jellyfish that feels like little more than a scratch. Twenty to forty minutes later comes severe back and muscle pain, vomiting, sweating, high blood pressure and an overwhelming sense of impending doom. It is a northern Australian problem, and it is distressing out of all proportion to the sting.",
 "<h2>The jellyfish</h2>\n"
 "<p>The best known culprit is <i>Carukia barnesi</i>, about a centimetre across with four fine tentacles, but at least a dozen species of small carybdeid box jellyfish cause the same syndrome. They are nearly invisible in the water. The syndrome is named after the Irukandji people of the Cairns region.</p>\n"
 "<p>Season is broadly November to May in north Queensland, extending across the Northern Territory and Western Australia, with stings occurring both at mainland beaches and out on the Great Barrier Reef, and in one series more often at the reef. Stinger nets do not reliably exclude them, because they are small enough to pass through.</p>\n"
 "<h2>What happens</h2>\n"
 "<ul><li><b>The sting itself is minor:</b> a brief prickle, often with little or no visible mark, sometimes a few small welts or goosefleshing of the skin at the site. Many people do not realise they have been stung.</li>"
 "<li><b>A latent period of 20 to 40 minutes</b>, during which people often continue swimming</li>"
 "<li><b>Then:</b> severe cramping pain in the lower back, abdomen, chest and limbs; nausea and vomiting; profuse sweating; restlessness and agitation; headache; and very high blood pressure and heart rate</li>"
 "<li><b>A sense of impending doom,</b> which is a genuine and consistently reported feature and not merely anxiety. People describe being certain they are about to die.</li>"
 "<li><b>Severe cases:</b> pulmonary oedema and takotsubo-like cardiomyopathy from the catecholamine surge, which is how the rare deaths have occurred</li></ul>\n"
 "<p>The syndrome is thought to be driven by a venom-induced massive release of catecholamines, which explains the hypertension, the agitation and the heart involvement.</p>\n"
 "<h2>First aid</h2>\n"
 "<ol><li><b>Get out of the water</b> and call for help. In Australia, call 000.</li>"
 "<li><b>Douse the sting site liberally with vinegar</b> for at least 30 seconds, which inactivates undischarged stinging cells in box jellyfish. Do not rub, and do not use fresh water, alcohol or urine, all of which can fire more stinging cells.</li>"
 "<li><b>Do not apply a pressure immobilisation bandage</b> for jellyfish stings; recommendations changed, and it is no longer advised.</li>"
 "<li><b>Monitor and be prepared to start CPR</b> if the person collapses</li>"
 "<li><b>Transport to hospital.</b> Anyone with Irukandji symptoms needs assessment and monitoring, not reassurance at the beach.</li></ol>\n"
 "<h2>In hospital</h2>\n"
 "<ul><li><b>Opioid analgesia,</b> often in large doses: the pain is severe and frequently under-treated, with audits showing long waits for adequate relief</li>"
 "<li><b>Antiemetics</b></li>"
 "<li><b>Magnesium sulfate</b> has been used widely for pain and hypertension, though a randomised trial did not confirm benefit; practice varies</li>"
 "<li><b>Treatment of hypertension</b> where it is severe, with short-acting agents</li>"
 "<li><b>ECG, troponin and echocardiography</b> where there is chest pain, breathlessness or hypotension, looking for cardiomyopathy and pulmonary oedema</li>"
 "<li><b>Observation for at least six hours,</b> as deterioration can be delayed</li>"
 "<li><b>There is no antivenom</b> for Irukandji syndrome. Box jellyfish antivenom is for <i>Chironex fleckeri</i>, a different and larger animal.</li></ul>\n"
 "<h2>Prevention</h2>\n"
 "<ul><li>Wear a full-length lycra stinger suit when swimming or diving in the season, including on the reef</li>"
 "<li>Swim at patrolled beaches, within stinger enclosures, and heed closure signs, while knowing enclosures are not a guarantee</li>"
 "<li>Carry vinegar on boats and keep it at beach access points</li>"
 "<li>Take any sting seriously enough to come out of the water and wait, since the delay before symptoms is the trap</li></ul>\n",
 [("What is Irukandji syndrome?", "A delayed reaction to a sting from small box jellyfish in northern Australian waters, causing severe pain, vomiting, sweating, high blood pressure and a sense of impending doom."),
  ("How long after the sting do symptoms start?", "Usually 20 to 40 minutes. The sting itself is minor and often barely noticed, which is why people keep swimming."),
  ("What is the first aid?", "Get out of the water, call 000, and douse the area with vinegar for at least 30 seconds. Do not rub, and do not use fresh water, alcohol or urine."),
  ("Is there an antivenom?", "No. Box jellyfish antivenom is for Chironex fleckeri, a different and much larger animal. Treatment of Irukandji syndrome is pain relief and supportive care."),
  ("Can it be fatal?", "Rarely. Deaths have occurred from pulmonary oedema and heart involvement caused by the surge of catecholamines, which is why hospital observation is needed."),
  ("Do stinger nets protect you?", "Not reliably. The jellyfish are small enough to pass through the mesh, so a full-length lycra stinger suit is the better protection.")],
 [],
 [IRU],
 [("Bites and stings", "/bites-and-stings/"), ("Drowning", "/drowning/"), ("Decompression sickness", "/decompression-sickness/")],
 groups=["Travel and outdoors", "Other"],
 blurb="A barely noticed sting, then half an hour later, agony and a certainty you are about to die.",
 search="Irukandji syndrome Carukia barnesi box jellyfish sting vinegar catecholamine north Queensland stinger suit impending doom magnesium")

fact("mcardle-disease", "McArdle Disease: Muscles That Cannot Use Their Own Fuel",
 "McArdle disease explained: cramping and fatigue in the first minutes of exercise, the second wind that follows, dark urine after overexertion, and why the sucrose before exercise trick works.",
 "McArdle disease", "McArdle disease",
 "Muscle cannot break down its own glycogen, because the enzyme that starts the process is missing. Exercise becomes painful and exhausting within the first few minutes, then, remarkably, gets easier. That second wind is the most characteristic thing in the whole of metabolic muscle disease.",
 "<h2>What is missing</h2>\n"
 "<p>Myophosphorylase, encoded by PYGM, releases glucose from stored glycogen in skeletal muscle. In its absence the muscle cannot access its main fuel for intense effort, even though glycogen is sitting right there in abundance. Other tissues use different isoenzymes, so the liver and heart are unaffected.</p>\n"
 "<p>Inheritance is autosomal recessive. It is also called glycogen storage disease type V, and it was the first metabolic myopathy described, by Brian McArdle in 1951.</p>\n"
 "<h2>The pattern</h2>\n"
 "<ul><li><b>Exercise intolerance from childhood,</b> often dismissed as laziness or poor fitness for years before diagnosis</li>"
 "<li><b>Pain, cramp and stiffness within the first few minutes</b> of any effort, especially isometric effort like carrying shopping, or brief intense effort like running for a bus</li>"
 "<li><b>Contractures:</b> painful muscle shortening that, unusually, is electrically silent on EMG, because it is not true contraction</li>"
 "<li><b>The second wind:</b> if the person slows down for several minutes and then continues, exercise becomes markedly easier. Blood-borne glucose and free fatty acids have taken over as fuel. It is reproducible and can be demonstrated on a treadmill or cycle test.</li>"
 "<li><b>Rhabdomyolysis</b> after pushing through the pain, with dark cola-coloured urine from myoglobin. Around half of people have an episode, and acute kidney injury is the main serious complication.</li>"
 "<li><b>Fixed weakness</b> developing later in life in a minority</li></ul>\n"
 "<h2>Diagnosis</h2>\n"
 "<ul><li><b>Genetic testing of PYGM,</b> now first line, which has largely replaced biopsy</li>"
 "<li><b>Creatine kinase,</b> persistently raised even at rest in most</li>"
 "<li><b>The non-ischaemic forearm exercise test:</b> lactate fails to rise while ammonia does, reflecting the blocked glycolytic pathway. The older ischaemic version is avoided as it can provoke rhabdomyolysis.</li>"
 "<li><b>Muscle biopsy</b> showing absent myophosphorylase staining, where genetics is inconclusive</li></ul>\n"
 "<h2>Living with it</h2>\n"
 "<p>A Cochrane review found no specific drug or nutritional treatment of established benefit, with two practical exceptions worth knowing:</p>\n"
 "<ul><li><b>Warm up deliberately.</b> Five to fifteen minutes of low-intensity activity before anything demanding lets the second wind develop, and is the most effective single measure.</li>"
 "<li><b>Oral sucrose shortly before planned exercise</b> improves tolerance and lowers perceived exertion. It only helps planned effort, not sudden or unexpected demand, and used routinely it causes weight gain.</li>"
 "<li><b>Regular moderate aerobic exercise</b> genuinely improves capacity. People are often told to avoid exercise, which makes things worse. The advice is to exercise, but to pace it.</li>"
 "<li><b>Avoid intense isometric effort</b> and sprinting, and stop at the point of pain rather than pushing through: pushing through is what causes rhabdomyolysis.</li>"
 "<li><b>A carbohydrate-rich diet</b> appears beneficial.</li>"
 "<li><b>Creatine</b> at low dose gave slight benefit in one small trial; high dose caused muscle pain.</li>"
 "<li><b>Medical alert and anaesthetic warning:</b> general anaesthesia carries a risk of rhabdomyolysis and needs planning.</li></ul>\n"
 "<h2>Seek urgent care if</h2>\n"
 "<ul><li>Urine turns dark brown, red or cola-coloured after exercise</li>"
 "<li>Severe muscle pain and swelling persists after stopping</li>"
 "<li>You are passing much less urine than usual</li></ul>\n",
 [("What is McArdle disease?", "An inherited condition in which muscle cannot break down its own glycogen because the enzyme myophosphorylase is missing, causing pain and fatigue in the first minutes of exercise."),
  ("What is the second wind?", "If a person slows down for several minutes and then continues, exercise becomes markedly easier as blood glucose and fatty acids take over as fuel. It is the most characteristic feature."),
  ("Why does urine turn dark after exercise?", "Pushing through the pain causes muscle breakdown, releasing myoglobin into the urine. This can cause acute kidney injury and needs urgent assessment."),
  ("Should people with McArdle disease exercise?", "Yes. Regular moderate aerobic exercise improves capacity. The key is a deliberate warm-up of five to fifteen minutes and stopping at the point of pain rather than pushing through."),
  ("Does eating sugar before exercise help?", "Oral sucrose shortly before planned exercise improves tolerance and lowers perceived exertion. It does not help sudden unplanned effort and causes weight gain if used routinely."),
  ("Is there a cure?", "No. A Cochrane review found no drug or nutritional treatment of established benefit, so management is about pacing, warming up and avoiding rhabdomyolysis.")],
 [],
 [MCA],
 [("Benign acute childhood myositis", "/benign-acute-childhood-myositis/"), ("Chronic pain", "/chronic-pain/"), ("Rare conditions", "/rare-conditions/")],
 groups=["Bones and joints", "Brain and nerves"],
 blurb="Agony in the first few minutes of effort, then it gets easier: the second wind is the diagnosis.",
 search="McArdle disease glycogen storage disease type V PYGM myophosphorylase second wind exercise intolerance rhabdomyolysis myoglobinuria forearm exercise test sucrose")

fact("whipples-disease", "Whipple's Disease: Joint Pain Years Before the Diarrhoea",
 "Whipple's disease explained: a rare bacterial infection causing years of joint pain before weight loss and malabsorption, why antibiotics for the arthritis delay diagnosis, and the year-long treatment.",
 "Whipple's disease", "Whipple's disease",
 "A chronic infection with <i>Tropheryma whipplei</i>, a bacterium so common in the environment that most people carry antibodies to it, yet so rarely the cause of disease that a given doctor may see one case. It typically begins with migratory joint pain for years, then weight loss and diarrhoea, and if untreated it is fatal.",
 "<h2>The paradox</h2>\n"
 "<p><i>Tropheryma whipplei</i> is ubiquitous, found in sewage and in the stool of many healthy people. Most primary infections either cause a brief illness or are cleared with seroconversion. A small number of people carry it asymptomatically. Only a very few develop classical Whipple's disease, and the difference appears to be a subtle defect in macrophage function: their macrophages engulf the organism but cannot kill it.</p>\n"
 "<p>It occurs predominantly in middle-aged men of European ancestry, often in agricultural or outdoor occupations.</p>\n"
 "<h2>The sequence</h2>\n"
 "<ul><li><b>Arthralgia and arthritis, for a median of six to eight years first.</b> Migratory, seronegative, affecting large joints, without erosion. This is the phase where the diagnosis is almost always missed.</li>"
 "<li><b>Then the classic phase:</b> chronic diarrhoea, steatorrhoea, severe weight loss, abdominal pain and malabsorption</li>"
 "<li><b>Systemic:</b> fever, lymphadenopathy, skin hyperpigmentation</li>"
 "<li><b>Cardiac:</b> culture-negative endocarditis, which is one of the recognised causes</li>"
 "<li><b>Neurological,</b> the most feared: cognitive change, supranuclear gaze palsy, ataxia, and <b>oculomasticatory myorhythmia</b>, a rhythmic convergence of the eyes synchronised with jaw movement, which is pathognomonic and extremely rare</li>"
 "<li><b>Localised infections</b> without classical disease, including isolated endocarditis, neurological disease or joint infection</li></ul>\n"
 "<h2>The trap</h2>\n"
 "<p>Patients with the arthritis are commonly treated with immunosuppression for presumed seronegative inflammatory arthritis. That accelerates the disease dramatically, and the sudden appearance of diarrhoea and weight loss after starting a TNF inhibitor or steroids for apparent rheumatoid arthritis is a recognised presentation. Any seronegative arthritis that worsens on immunosuppression deserves a second look.</p>\n"
 "<h2>Diagnosis</h2>\n"
 "<ul><li><b>Duodenal biopsy</b> with PAS-positive, diastase-resistant macrophages in the lamina propria: the classic finding</li>"
 "<li><b>Immunohistochemistry</b> on tissue, which is more specific than PAS staining</li>"
 "<li><b>PCR</b> on duodenal biopsy, blood, saliva, stool, cerebrospinal fluid or heart valve. Positive stool or saliva PCR alone can reflect carriage rather than disease, so interpretation needs care.</li>"
 "<li><b>Cerebrospinal fluid PCR in everyone,</b> even without neurological symptoms, because it changes treatment</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Induction with two weeks of intravenous ceftriaxone</b> (or meropenem), chosen for central nervous system penetration</li>"
 "<li><b>Maintenance with oral trimethoprim-sulfamethoxazole for 12 months,</b> with doxycycline plus hydroxychloroquine as an alternative regimen</li>"
 "<li><b>Lifelong follow-up,</b> because relapse occurs years later, particularly in the central nervous system, which carries the worst prognosis</li>"
 "<li><b>Immune reconstitution inflammatory syndrome</b> can occur after starting treatment, with fever and worsening symptoms, and is treated with steroids</li>"
 "<li><b>Nutritional support</b> for the malabsorption, including fat-soluble vitamins</li></ul>\n"
 "<p>Treated early, the outlook is good. Untreated, it is uniformly fatal, which is why the years of joint pain are worth remembering.</p>\n",
 [("What is Whipple's disease?", "A rare chronic infection with the bacterium Tropheryma whipplei, causing years of joint pain followed by diarrhoea, weight loss and malabsorption, and fatal if untreated."),
  ("Why is it so often missed?", "Because it starts with migratory seronegative arthritis for a median of six to eight years before any gut symptoms, and that arthritis looks like an inflammatory joint disease."),
  ("What happens if it is treated as rheumatoid arthritis?", "Immunosuppression accelerates the disease. Sudden diarrhoea and weight loss after starting steroids or a TNF inhibitor for apparent seronegative arthritis is a recognised presentation."),
  ("How is it diagnosed?", "Duodenal biopsy showing PAS-positive macrophages, with immunohistochemistry and PCR. Cerebrospinal fluid PCR is done in everyone, even without neurological symptoms."),
  ("How long is the treatment?", "Two weeks of intravenous ceftriaxone followed by 12 months of oral trimethoprim-sulfamethoxazole, with lifelong follow-up because relapse can occur years later."),
  ("If the bacterium is everywhere, why is the disease so rare?", "Most people clear it or carry it harmlessly. Disease appears to require a subtle defect in macrophage function that prevents the organism from being killed.")],
 [],
 [WHIP],
 [("Inflammatory bowel disease", "/inflammatory-bowel-disease/"), ("Gastro", "/gastro/"), ("Infective endocarditis", "/infective-endocarditis/")],
 groups=["Gut", "Bones and joints"],
 blurb="Six years of migratory joint pain, then diarrhoea and weight loss: immunosuppression makes it much worse.",
 search="Whipple disease Tropheryma whipplei PAS positive macrophages duodenal biopsy oculomasticatory myorhythmia seronegative arthritis ceftriaxone trimethoprim sulfamethoxazole")

fact("q-fever", "Q Fever: The Abattoir and Farm Infection With a Vaccine",
 "Q fever explained: Coxiella burnetii from cattle, sheep, goats and kangaroos, severe flu-like illness, chronic endocarditis and post-Q fever fatigue, and the Australian vaccine that prevents it.",
 "Q fever", "Q fever",
 "An infection caught by breathing in dust contaminated by the birth fluids of infected animals. Australia has the world's only licensed human vaccine for it, and the people who most need it are abattoir workers, farmers, shearers, vets and anyone else who works around livestock.",
 "<h2>The organism and how it spreads</h2>\n"
 "<p><i>Coxiella burnetii</i> is extraordinarily infectious. A handful of organisms can cause disease, and it survives for months in dust and soil and travels on the wind for kilometres. The main reservoirs in Australia are cattle, sheep and goats, plus kangaroos and other native animals, and feral animals.</p>\n"
 "<ul><li><b>Inhalation</b> of aerosols or dust, the dominant route, especially around birthing, slaughter, shearing, mowing contaminated paddocks and handling hides</li>"
 "<li><b>Contact with birth products, placenta and newborn animals,</b> which carry enormous loads</li>"
 "<li><b>Unpasteurised milk,</b> a minor route</li>"
 "<li><b>Indirect exposure:</b> contaminated clothing brought home, living downwind of a feedlot or abattoir, or near kangaroo populations</li>"
 "<li>Person-to-person spread is very rare</li></ul>\n"
 "<h2>Acute illness</h2>\n"
 "<ul><li>Incubation two to three weeks</li>"
 "<li><b>Abrupt high fever with rigors, drenching sweats and severe headache,</b> often retro-orbital. People describe it as the worst flu of their life.</li>"
 "<li><b>Muscle pain and profound fatigue</b></li>"
 "<li><b>Pneumonia</b> or <b>hepatitis</b> in a proportion, often with deranged liver tests</li>"
 "<li>Around half of infections are asymptomatic, which is why serology sometimes surprises people</li>"
 "<li>Most recover within two to six weeks with doxycycline, which shortens the illness if started early</li></ul>\n"
 "<h2>The two things that follow</h2>\n"
 "<ul><li><b>Chronic Q fever,</b> in around 5 per cent of symptomatic cases, usually presenting months to years later as culture-negative endocarditis, infected vascular grafts or aneurysms, or osteomyelitis. Risk is concentrated in people with existing valve disease, vascular prostheses, immunosuppression or pregnancy. Treatment is doxycycline plus hydroxychloroquine for 18 months or longer.</li>"
 "<li><b>Post-Q fever fatigue syndrome,</b> affecting a substantial minority: prolonged fatigue, sweats, muscle and joint pain and poor concentration lasting a year or more. It is not ongoing infection and does not respond to further antibiotics, and it is a major reason people leave agricultural work.</li></ul>\n"
 "<h2>Vaccination</h2>\n"
 "<p>Q-VAX is highly effective and is the only licensed human Q fever vaccine in the world. The important detail is the pre-vaccination screening:</p>\n"
 "<ul><li><b>Everyone must have a skin test and serology before vaccination.</b> People with previous exposure, whether or not they recall being ill, can have severe local or systemic reactions, including sterile abscesses, if vaccinated.</li>"
 "<li><b>Screening and vaccination take about a week apart,</b> so it needs planning before starting work rather than on the first day</li>"
 "<li><b>Recommended for:</b> abattoir and meat workers, farmers and farm workers, shearers, stockyard workers, veterinarians, veterinary and agricultural students, wildlife and animal shelter workers, laboratory staff handling the organism, and family members exposed to contaminated clothing</li>"
 "<li><b>A national register</b> records vaccination and screening status, so results are not lost when people change jobs</li></ul>\n"
 "<h2>Other prevention</h2>\n"
 "<ul><li>Keep birthing animals away from people, and dispose of placentas and stillborn animals safely</li>"
 "<li>Wet down yards and use fitted respiratory protection in high-risk tasks</li>"
 "<li>Wash hands and change out of work clothes before going home; wash work clothes separately</li>"
 "<li>Avoid unpasteurised milk</li>"
 "<li>Q fever is notifiable in Australia, which is how outbreaks around abattoirs are detected</li></ul>\n",
 [("What is Q fever?", "An infection with the bacterium Coxiella burnetii, usually caught by breathing in dust contaminated by the birth fluids of cattle, sheep, goats or kangaroos."),
  ("Who is most at risk?", "Abattoir and meat workers, farmers, shearers, stockyard workers, vets, veterinary and agricultural students, wildlife workers, and family members exposed to contaminated work clothing."),
  ("What does it feel like?", "An abrupt high fever with rigors, drenching sweats and severe headache, with muscle pain and profound fatigue. Some people develop pneumonia or hepatitis."),
  ("Is there a vaccine?", "Yes. Q-VAX is the only licensed human Q fever vaccine in the world and is highly effective. Skin testing and blood testing are required first, because people previously exposed can have severe reactions."),
  ("What is chronic Q fever?", "A late complication in around 5 per cent, usually culture-negative endocarditis or infected vascular grafts, appearing months to years later and needing at least 18 months of treatment."),
  ("What is post-Q fever fatigue syndrome?", "Prolonged fatigue, sweats, aches and poor concentration lasting a year or more after the acute illness. It is not ongoing infection and does not respond to further antibiotics.")],
 [],
 [QF],
 [("Travel vaccines", "/travel-vaccines/"), ("ME/CFS", "/me-cfs/"), ("Infective endocarditis", "/infective-endocarditis/")],
 groups=["Infections", "Travel and outdoors"],
 blurb="The worst flu of your life from livestock dust, and the one occupational infection with its own vaccine.",
 search="Q fever Coxiella burnetii abattoir farmer shearer Q-VAX vaccine skin test serology chronic Q fever endocarditis post-Q fever fatigue syndrome kangaroo")

fact("takotsubo-cardiomyopathy", "Takotsubo Cardiomyopathy: The Broken Heart That Looks Like a Heart Attack",
 "Takotsubo syndrome explained: sudden chest pain after emotional or physical stress with a ballooning left ventricle and clear coronary arteries, and why it is not as benign as once thought.",
 "Takotsubo cardiomyopathy", "Takotsubo cardiomyopathy",
 "Sudden chest pain, ECG changes and raised troponin, exactly like a heart attack, but the coronary arteries are clear. Instead the tip of the left ventricle balloons out and stops contracting, giving the shape of a Japanese octopus trap, the takotsubo. Most recover within weeks. It is not, as once believed, harmless.",
 "<h2>What triggers it</h2>\n"
 "<ul><li><b>Emotional stress:</b> bereavement, a frightening diagnosis, an argument, a court appearance. The broken heart label comes from this group, which is the minority.</li>"
 "<li><b>Physical stress,</b> which is more common overall: acute illness, surgery, sepsis, an asthma attack, a seizure, a fracture, chemotherapy</li>"
 "<li><b>Positive emotion</b> in a small number: a surprise party, a wedding, a win. This has been called happy heart syndrome.</li>"
 "<li><b>No identifiable trigger</b> in a substantial proportion</li></ul>\n"
 "<p>Around 90 per cent of patients are women, overwhelmingly postmenopausal. Neurological and psychiatric conditions are over-represented.</p>\n"
 "<h2>Why it happens</h2>\n"
 "<p>Not settled, but the central theme is a catecholamine surge. Proposed mechanisms include direct catecholamine toxicity to myocytes, microvascular dysfunction, and multi-vessel coronary spasm. The apex is thought to be preferentially affected because of a higher density of beta-adrenoceptors there. The same picture occurs with phaeochromocytoma, subarachnoid haemorrhage and intravenous adrenaline, which supports the catecholamine account.</p>\n"
 "<h2>How it presents</h2>\n"
 "<ul><li><b>Chest pain and breathlessness,</b> indistinguishable at the bedside from myocardial infarction</li>"
 "<li><b>ST elevation or deep T wave inversion</b> and marked QT prolongation on ECG</li>"
 "<li><b>Troponin raised, but modestly,</b> out of proportion to the extent of wall motion abnormality. BNP is often strikingly high.</li>"
 "<li><b>Echocardiography:</b> apical ballooning with hypercontractile base, in the classic form. Midventricular, basal and focal variants also occur.</li>"
 "<li><b>Angiography:</b> no culprit lesion. This is still required, because the only way to exclude infarction reliably is to look.</li>"
 "<li><b>Cardiac MRI</b> shows oedema without the late gadolinium enhancement of infarction or myocarditis, which helps when the diagnosis is uncertain</li></ul>\n"
 "<h2>It is not benign</h2>\n"
 "<p>This is the main change in understanding. Complications occur in up to a fifth of cases during the acute phase:</p>\n"
 "<ul><li>Acute heart failure and cardiogenic shock</li>"
 "<li>Left ventricular outflow tract obstruction, which matters because inotropes make it worse</li>"
 "<li>Ventricular arrhythmia, favoured by the prolonged QT</li>"
 "<li>Apical thrombus and stroke</li>"
 "<li>Free wall rupture, rarely</li></ul>\n"
 "<p>In-hospital mortality is comparable to acute coronary syndrome in registry data, and recurrence occurs in around 1 to 2 per cent per year.</p>\n"
 "<h2>Management</h2>\n"
 "<ul><li><b>Treat as an acute coronary syndrome until angiography</b> proves otherwise</li>"
 "<li><b>Supportive care:</b> heart failure treatment with ACE inhibitors and diuretics, careful fluid management, and monitoring for arrhythmia</li>"
 "<li><b>Avoid inotropes</b> where there is outflow tract obstruction; mechanical support is preferred in shock</li>"
 "<li><b>Beta blockers</b> are commonly used despite limited evidence, and ACE inhibitors or ARBs have been associated with better survival in registry data</li>"
 "<li><b>Anticoagulation</b> where there is apical akinesia or thrombus</li>"
 "<li><b>Repeat echocardiography</b> at four to six weeks: function normally recovers completely, and failure to do so prompts reconsideration of the diagnosis</li>"
 "<li><b>Address the trigger,</b> including psychological support, which is frequently overlooked in a condition precipitated by distress</li></ul>\n",
 [("What is takotsubo cardiomyopathy?", "A sudden weakening of the heart muscle, usually ballooning of the left ventricular apex, triggered by emotional or physical stress, with chest pain and ECG changes but clear coronary arteries."),
  ("Why is it called broken heart syndrome?", "Because emotional stress such as bereavement is a recognised trigger. In practice, physical stress such as illness or surgery is more common."),
  ("How is it distinguished from a heart attack?", "Only by angiography showing no culprit artery, together with the characteristic pattern of wall motion. The bedside presentation is identical."),
  ("Is it dangerous?", "More than was once believed. Up to a fifth have acute complications including heart failure, shock, arrhythmia and clot, and in-hospital mortality is comparable to acute coronary syndrome."),
  ("Does the heart recover?", "Usually completely, within weeks. A repeat echocardiogram at four to six weeks confirms recovery, and failure to recover prompts a rethink of the diagnosis."),
  ("Can it happen again?", "Yes, in around 1 to 2 per cent per year, which is why follow-up and attention to the trigger matter.")],
 [],
 [TTS],
 [("Palpitations", "/palpitations/"), ("Atypical presentations", "/atypical-presentations/"), ("Phaeochromocytoma", "/phaeochromocytoma/")],
 groups=["Heart and lifestyle"],
 blurb="Chest pain, raised troponin and clear coronaries, with the apex ballooned out: not as harmless as it looks.",
 search="takotsubo cardiomyopathy broken heart syndrome stress cardiomyopathy apical ballooning catecholamine surge troponin angiography InterTAK happy heart")

fact("strongyloidiasis", "Strongyloidiasis: A Worm That Can Live in You for Fifty Years",
 "Strongyloidiasis explained: a roundworm that reinfects its host indefinitely, the itchy racing rash, and the hyperinfection that steroids can turn fatal.",
 "Strongyloidiasis", "Strongyloidiasis",
 "A roundworm acquired through bare skin from contaminated soil. What makes it different from other worms is autoinfection: it can complete its cycle inside the host, so an untreated infection persists for decades. And if that host is given corticosteroids, the worm burden can explode and kill them.",
 "<h2>The life cycle that matters</h2>\n"
 "<p>Infective larvae penetrate skin, usually of bare feet, travel through the circulation to the lungs, are coughed up and swallowed, and mature in the small intestine. Adult females reproduce without a male and lay eggs that hatch inside the gut.</p>\n"
 "<p>Here is the key step: some of those larvae mature into the infective form <b>while still inside the bowel</b> and reinvade through the gut wall or perianal skin. That is autoinfection, and it means the infection sustains itself without any further exposure. Infections lasting more than 50 years have been documented in veterans and former prisoners of war.</p>\n"
 "<h2>Where it occurs</h2>\n"
 "<p>South-East Asia, the Western Pacific, sub-Saharan Africa, South America and parts of the southern United States. In Australia it is endemic in some remote Aboriginal and Torres Strait Islander communities, where prevalence has been measured at high levels, and it is also seen in returned travellers, migrants and former service personnel. Global prevalence is poorly known because surveillance is limited.</p>\n"
 "<h2>Symptoms</h2>\n"
 "<ul><li><b>Many people have none,</b> for years</li>"
 "<li><b>Gut:</b> intermittent abdominal pain, bloating, diarrhoea alternating with constipation, nausea, weight loss</li>"
 "<li><b>Skin:</b> <b>larva currens</b>, a rapidly moving itchy serpiginous weal, usually around the buttocks, groin and trunk, that travels several centimetres an hour and vanishes within a day. It is virtually diagnostic, it recurs for years, and it is repeatedly treated as urticaria.</li>"
 "<li><b>Chest:</b> cough, wheeze, breathlessness as larvae pass through the lungs, sometimes labelled asthma</li>"
 "<li><b>Blood:</b> eosinophilia, which is often the finding that prompts testing, although it may be absent in the most severe cases</li></ul>\n"
 "<h2>Hyperinfection and dissemination</h2>\n"
 "<p>This is why the condition matters so much. If cell-mediated immunity is suppressed, autoinfection accelerates and the worm burden multiplies enormously.</p>\n"
 "<ul><li><b>The main trigger is corticosteroids,</b> at any dose and by any route, including a short course for an exacerbation of airways disease</li>"
 "<li>Also: HTLV-1 infection, haematological malignancy, transplantation, other immunosuppressants, malnutrition and alcohol use. Notably, HIV is a weaker risk factor than might be expected.</li>"
 "<li><b>Hyperinfection:</b> severe gastrointestinal and respiratory disease with massive larval migration</li>"
 "<li><b>Dissemination:</b> larvae reach other organs, carrying gut bacteria with them, causing Gram-negative sepsis and meningitis. Mortality is high, frequently above 60 per cent.</li></ul>\n"
 "<p>The practical rule follows directly: <b>screen before immunosuppression</b> anyone who has lived in or travelled to an endemic area, and treat presumptively where testing is unavailable and risk is high. A single course of ivermectin is cheap; hyperinfection is often fatal.</p>\n"
 "<h2>Diagnosis</h2>\n"
 "<ul><li><b>Serology,</b> the most practical test, though it cross-reacts with other helminths and can be negative in immunosuppression</li>"
 "<li><b>Stool microscopy</b> is insensitive, since larval output is low and intermittent; multiple samples and concentration methods improve yield</li>"
 "<li><b>PCR</b> on stool, increasingly used</li>"
 "<li><b>Larvae in sputum or other fluids</b> in hyperinfection, where the burden is enormous</li>"
 "<li><b>Eosinophil count,</b> useful as a prompt but not a test</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Ivermectin</b> is the treatment of choice, usually two doses two weeks apart to catch the autoinfective cycle</li>"
 "<li><b>Hyperinfection:</b> daily ivermectin until larvae clear and for a period beyond, with broad-spectrum antibiotics for the accompanying Gram-negative sepsis, and reduction of immunosuppression where possible</li>"
 "<li><b>Albendazole</b> is less effective and is a second-line option</li>"
 "<li><b>Follow-up serology</b> at six and twelve months to confirm cure, since relapse occurs</li>"
 "<li><b>Prevention:</b> wearing shoes, sanitation, and community-level programmes, which in Australia is as much about housing and infrastructure as about medication</li></ul>\n",
 [("What is strongyloidiasis?", "Infection with the roundworm Strongyloides stercoralis, acquired through bare skin from contaminated soil. It can reinfect its host indefinitely and persist for decades."),
  ("What is larva currens?", "A rapidly moving itchy raised track on the skin, usually around the buttocks and trunk, that travels several centimetres an hour and disappears within a day. It is nearly diagnostic."),
  ("Why are steroids dangerous in strongyloidiasis?", "Corticosteroids accelerate the worm's internal reinfection cycle, which can multiply the worm burden enormously and cause hyperinfection or dissemination, often fatal."),
  ("Who should be screened before immunosuppression?", "Anyone who has lived in or travelled to an endemic area, including remote parts of northern Australia, South-East Asia, Africa and South America."),
  ("How is it treated?", "Ivermectin, usually two doses two weeks apart, with follow-up serology at six and twelve months to confirm cure."),
  ("How long can the infection last?", "Decades. Infections lasting more than 50 years have been documented, because the worm completes its cycle inside the host without further exposure.")],
 [],
 [STR],
 [("Travel vaccines", "/travel-vaccines/"), ("Melioidosis", "/melioidosis/"), ("Podoconiosis", "/podoconiosis/")],
 groups=["Infections", "Gut"],
 blurb="A worm that reinfects you from the inside for fifty years, until a course of steroids makes it lethal.",
 search="strongyloidiasis Strongyloides stercoralis autoinfection larva currens hyperinfection dissemination ivermectin eosinophilia corticosteroids screening remote communities")
