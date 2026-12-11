# Dxtective answers without fact sheets, batch G (11 Dec 2026).
# Run: python3 _scripts/gen_sheets.py _scripts/sheets/dx_dec26g.py
OTO = ("Chen PH et al. Factors associated with hearing outcomes after stapedotomy in otosclerosis. Ear Nose Throat J 2024;103:NP76-84", "https://doi.org/10.1177/01455613211037645")
DCI = ("Vann RD, Butler FK, Mitchell SJ, Moon RE. Decompression illness. Lancet 2011;377:153-64", "https://doi.org/10.1016/S0140-6736(10)61085-9")
CHAG = ("Swett MC et al. Chagas disease: epidemiology, diagnosis and treatment. Curr Cardiol Rep 2024;26:1105-12", "https://doi.org/10.1007/s11886-024-02113-7")
POD = ("Nenoff P et al. Podoconiosis: non-filarial geochemical elephantiasis, a neglected tropical disease? J Dtsch Dermatol Ges 2010;8:7-14", "https://doi.org/10.1111/j.1610-0387.2009.07099_supp.x")
VVS = ("Sheldon R, Morillo C, Krahn A. Management of vasovagal syncope. Expert Rev Cardiovasc Ther 2004;2:915-23", "https://doi.org/10.1586/14779072.2.6.915")
PKD = ("Chebib FT et al. Autosomal dominant polycystic kidney disease: a review. JAMA 2025;333:1708-19", "https://doi.org/10.1001/jama.2025.0310")
HHS = ("Yan J, Ai X. Holiday heart syndrome, atrial fibrillation and RyR2 antagonist. J Cardiovasc Pharmacol 2022;80:636-8", "https://doi.org/10.1097/FJC.0000000000001352")
PJ = ("Marx RE. Uncovering the cause of phossy jaw circa 1858 to 1906. J Oral Maxillofac Surg 2008;66:2356-63", "https://doi.org/10.1016/j.joms.2007.11.006")

fact("otosclerosis", "Otosclerosis: The Stapes That Stops Moving",
 "Otosclerosis explained: gradual conductive hearing loss in a young adult, hearing better in noise, why pregnancy makes it worse, and the choice between a hearing aid and stapes surgery.",
 "Otosclerosis", "Otosclerosis",
 "New bone grows where the smallest bone in the body, the stapes, meets the inner ear, and gradually cements it in place. Sound stops being transmitted. It typically begins in the twenties or thirties, runs in families, and is one of the few causes of hearing loss that surgery can largely reverse.",
 "<h2>What is happening</h2>\n"
 "<p>Sound reaches the inner ear through a chain of three tiny bones. The last of them, the stapes, sits in the oval window and pistons in and out. In otosclerosis, abnormal remodelling of bone around the oval window fixes the stapes footplate, so it can no longer move. The result is conductive hearing loss: the ear works, but the sound cannot get in.</p>\n"
 "<p>In a minority the process extends into the cochlea itself, adding a sensorineural component that surgery cannot fix.</p>\n"
 "<h2>Who gets it</h2>\n"
 "<ul><li>Onset typically between 20 and 40, which is unusually young for hearing loss</li>"
 "<li>Around twice as common in women, and often first noticed or accelerated during pregnancy, probably through hormonal effects on bone turnover</li>"
 "<li>Family history in around half; inheritance is autosomal dominant with incomplete penetrance</li>"
 "<li>Most common in people of European ancestry, uncommon in people of African ancestry</li>"
 "<li>Usually both ears eventually, although often starting on one side</li></ul>\n"
 "<h2>Symptoms</h2>\n"
 "<ul><li><b>Gradual hearing loss</b> over years, typically starting with low-pitched sounds</li>"
 "<li><b>Paracusis of Willis:</b> hearing better in noisy surroundings than in quiet ones. People notice they manage well in a busy restaurant and poorly at a quiet dinner table, which is the opposite of almost every other kind of hearing loss and is a strong clue.</li>"
 "<li><b>Tinnitus,</b> commonly</li>"
 "<li><b>A soft speaking voice,</b> because the person's own voice is conducted through bone and sounds loud to them</li>"
 "<li><b>Mild unsteadiness</b> in a minority</li>"
 "<li><b>Normal-looking eardrum,</b> which is why it is missed; occasionally a pink blush through the drum from increased vascularity</li></ul>\n"
 "<h2>How it is diagnosed</h2>\n"
 "<ul><li><b>Audiometry</b> showing conductive loss with an air-bone gap, often with the characteristic Carhart notch, a dip in bone conduction around 2000 Hz that resolves after successful surgery</li>"
 "<li><b>Tympanometry</b> normal in shape but with absent stapedial reflexes, which is highly suggestive</li>"
 "<li><b>Tuning fork tests:</b> Rinne negative on the affected side, Weber lateralising to it</li>"
 "<li><b>CT of the temporal bones</b> where the picture is unclear or surgery is planned</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Hearing aids,</b> which work very well in conductive loss and are a completely reasonable long-term choice. Nobody is obliged to have surgery.</li>"
 "<li><b>Stapedotomy or stapedectomy:</b> the fixed stapes is bypassed with a small prosthesis through a laser-made opening in the footplate. Day surgery through the ear canal, with no visible incision.</li>"
 "<li><b>Results:</b> most series close the air-bone gap to within 10 to 20 decibels in around 9 in 10 ears. Better outcomes in those under 50 and with a purely conductive loss. The risk that matters is a small chance, usually quoted around 1 per cent, of significant sensorineural hearing loss in that ear, which is why the worse-hearing ear is operated first.</li>"
 "<li><b>Sodium fluoride and bisphosphonates</b> have been used to slow the bone process, with weak evidence</li>"
 "<li><b>Cochlear implantation</b> for advanced disease with severe sensorineural involvement</li></ul>\n"
 "<h2>See a doctor if</h2>\n"
 "<ul><li>Your hearing is declining and you are under 50</li>"
 "<li>You hear better in noisy places than quiet ones</li>"
 "<li>Hearing changed during or after a pregnancy</li>"
 "<li>There is a family history of early hearing loss or stapes surgery</li></ul>\n",
 [("What is otosclerosis?", "Abnormal bone growth that fixes the stapes, the smallest bone in the body, so sound can no longer be transmitted to the inner ear. It causes gradual conductive hearing loss."),
  ("Why do I hear better in noisy places?", "This is called paracusis of Willis. People raise their voices in noise, and because the loss is conductive the louder speech becomes easier to hear. It is a useful clue to otosclerosis."),
  ("Does pregnancy make it worse?", "It often does. Otosclerosis is about twice as common in women and is frequently first noticed or accelerated during pregnancy."),
  ("Can surgery fix it?", "Usually. Stapedotomy bypasses the fixed bone with a small prosthesis and closes most of the hearing gap in around 9 in 10 ears. There is a small risk, about 1 per cent, of significant hearing loss in that ear."),
  ("Do I have to have surgery?", "No. Hearing aids work very well for conductive hearing loss and are a reasonable long-term choice."),
  ("Is it inherited?", "Often. About half of people have a family history, and it is passed on in an autosomal dominant pattern with incomplete penetrance.")],
 [],
 [OTO],
 [("Tinnitus", "/tinnitus/"), ("Ear infection", "/ear-infection/"), ("Ear barotrauma", "/ear-barotrauma/")],
 groups=["Ears and nose"],
 blurb="Hearing loss in your thirties that is better in a noisy room: the stapes has been cemented in place.",
 search="otosclerosis stapes fixation conductive hearing loss paracusis Willis Carhart notch stapedotomy stapedectomy prosthesis pregnancy tinnitus")

fact("decompression-sickness", "Decompression Sickness: Bubbles Coming Out of Solution",
 "Decompression sickness explained: nitrogen bubbles forming after a dive or a rapid ascent, why joint pain is called the bends, the skin and spinal forms, and why oxygen comes before anything else.",
 "Decompression sickness", "Decompression sickness",
 "Breathe compressed air at depth and nitrogen dissolves into the tissues. Come up too fast and it comes out of solution as bubbles, in the joints, the spinal cord, the skin and the lungs. It is the reason divers ascend slowly, and the reason a diver with vague symptoms is a time-critical problem rather than a wait-and-see one.",
 "<h2>The physics</h2>\n"
 "<p>Gas dissolves in liquid in proportion to pressure. At 30 metres the pressure is four times that at the surface, so four times as much nitrogen dissolves in blood and tissue. Ascending reduces the pressure, and if it falls faster than the lungs can clear the nitrogen, bubbles form in situ.</p>\n"
 "<p>Decompression illness is the umbrella term, and covers two things: <b>decompression sickness</b> from bubbles forming out of dissolved gas, and <b>arterial gas embolism</b>, where alveolar gas is forced into the arterial circulation, usually from breath-holding during ascent. The two are treated the same way, which is why the distinction matters less than the recognition.</p>\n"
 "<h2>What it looks like</h2>\n"
 "<ul><li><b>Joint pain, the bends:</b> deep, dull, boring pain, most often in shoulders and elbows, not relieved by position. The name comes from the stooped posture of nineteenth-century caisson workers.</li>"
 "<li><b>Skin, the creeps:</b> itching, mottled marbled skin, usually on the trunk, which can precede more serious features</li>"
 "<li><b>Spinal cord:</b> back pain, numbness, weakness, difficulty passing urine, progressing to paraplegia. This is the form that causes lasting disability and the one most often dismissed as a strained back.</li>"
 "<li><b>Cerebral and inner ear:</b> confusion, visual disturbance, vertigo, deafness</li>"
 "<li><b>The chokes:</b> chest pain, cough and breathlessness from pulmonary gas emboli, which is uncommon and serious</li>"
 "<li><b>Fatigue out of proportion</b> to the dive, which is a genuine and under-recognised symptom</li></ul>\n"
 "<p>Most cases appear within an hour of surfacing, the great majority within 24 hours. Symptoms can be vague, and the common error is attributing them to tiredness, dehydration or a pulled muscle.</p>\n"
 "<h2>What raises the risk</h2>\n"
 "<ul><li>Deep or long dives, repetitive dives, and rapid or uncontrolled ascent</li>"
 "<li>Missing decompression stops</li>"
 "<li>Flying too soon after diving: generally at least 12 to 24 hours, longer after repetitive or decompression diving</li>"
 "<li>Exertion, cold and dehydration</li>"
 "<li>A patent foramen ovale, present in around a quarter of people, which lets venous bubbles cross to the arterial side</li>"
 "<li>Altitude exposure, aviation and spaceflight, which produce the same problem in reverse</li></ul>\n"
 "<h2>What to do</h2>\n"
 "<ol><li><b>100 per cent oxygen</b> by the highest concentration mask available, immediately and continuously. This is the single most useful first-aid measure and it speeds nitrogen washout.</li>"
 "<li><b>Lie the person flat</b> and keep them warm; head-down positioning is no longer recommended</li>"
 "<li><b>Fluids,</b> oral if alert, intravenous if not</li>"
 "<li><b>Call the diver emergency service.</b> In Australia the Divers Emergency Service is on 1800 088 200, available 24 hours.</li>"
 "<li><b>Arrange recompression</b> in a hyperbaric chamber, which is the definitive treatment: pressure shrinks the bubbles and oxygen washes the nitrogen out</li>"
 "<li><b>Do not put the diver back in the water</b> to recompress. In-water recompression without proper equipment and training makes things worse.</li>"
 "<li><b>Air transport</b> must be at low altitude or in a pressurised cabin at sea-level pressure</li></ol>\n"
 "<p>Treatment is effective in most cases, although residual deficits can remain in serious ones even after several recompressions. Delay is the main determinant of a poor outcome, so err heavily toward calling.</p>\n"
 "<h2>Prevention</h2>\n"
 "<ul><li>Ascend slowly, no faster than the rate your computer or tables specify, and do safety stops</li>"
 "<li>Stay well inside the no-decompression limits rather than at the edge</li>"
 "<li>Hydrate, avoid alcohol, avoid heavy exertion straight after a dive</li>"
 "<li>Respect the surface interval before flying or driving to altitude</li>"
 "<li>Do not dive with a cold, and never hold your breath on ascent</li></ul>\n",
 [("What is decompression sickness?", "Illness caused by nitrogen bubbles forming in the tissues when pressure falls too quickly, usually after diving. It affects joints, skin, spinal cord, brain and lungs."),
  ("What are the bends?", "The joint pain form of decompression sickness: deep boring pain, often in the shoulders and elbows, named after the stooped posture of nineteenth-century caisson workers."),
  ("How soon do symptoms appear?", "Most within an hour of surfacing and the great majority within 24 hours. Vague fatigue, back pain or tingling after a dive should always be taken seriously."),
  ("What is the first aid?", "100 per cent oxygen immediately and continuously, lying flat and kept warm, with fluids, while arranging recompression. In Australia, call the Divers Emergency Service on 1800 088 200."),
  ("How long should I wait before flying after diving?", "Generally at least 12 to 24 hours, and longer after repetitive or decompression diving. Flying too soon is a common cause of symptoms appearing."),
  ("Can it be treated?", "Yes. Recompression in a hyperbaric chamber is effective in most cases, but delay worsens the outcome, so call early rather than waiting to see.")],
 [],
 [DCI],
 [("Ear barotrauma", "/ear-barotrauma/"), ("Drowning", "/drowning/"), ("Travel vaccines", "/travel-vaccines/")],
 groups=["Travel and outdoors", "Lungs and breathing"],
 blurb="Nitrogen coming out of solution after a dive: oxygen first, then recompression, and never wait to see.",
 search="decompression sickness the bends divers caisson disease nitrogen bubbles arterial gas embolism hyperbaric recompression Divers Emergency Service flying after diving")

fact("chagas-disease", "Chagas Disease: The Kissing Bug and a Heart That Fails Decades Later",
 "Chagas disease explained: a parasite spread by triatomine bugs in Latin America, a silent infection for twenty years, then heart failure, arrhythmia and a dilated oesophagus or colon.",
 "Chagas disease", "Chagas disease",
 "A parasite carried by night-biting triatomine bugs across Latin America. The acute infection is usually mild or unnoticed. Then nothing happens for twenty or thirty years, until a third of those infected develop a cardiomyopathy with dangerous rhythm disturbance, or a hugely dilated oesophagus or colon.",
 "<h2>How it spreads</h2>\n"
 "<p><i>Trypanosoma cruzi</i> is carried by triatomine bugs, known as kissing bugs because they bite the face at night. The bug defecates while feeding, and the parasite enters through the bite wound or mucous membranes when the person rubs the site. Other routes matter a great deal in practice:</p>\n"
 "<ul><li><b>Mother to child in pregnancy,</b> which is how most cases outside endemic areas now arise</li>"
 "<li><b>Blood transfusion and organ transplantation,</b> now screened for in most countries with significant migrant populations</li>"
 "<li><b>Oral transmission</b> through contaminated food or juice, which causes outbreaks with a more severe acute illness</li>"
 "<li><b>Laboratory accidents</b></li></ul>\n"
 "<p>It is endemic across Mexico, Central and South America, with autochthonous cases now also described in the southern United States. Cases in Australia are in people who have migrated from endemic areas, and screening in that group is worthwhile precisely because the disease is silent for decades.</p>\n"
 "<h2>The three phases</h2>\n"
 "<ul><li><b>Acute,</b> lasting weeks to a couple of months: usually mild or asymptomatic, sometimes fever, swollen glands and liver. The classic Romana sign, painless swelling of one eyelid where the parasite entered, is uncommon but memorable.</li>"
 "<li><b>Indeterminate,</b> often twenty to thirty years: no symptoms, normal ECG and chest X-ray, but positive serology. Most infected people stay in this phase indefinitely.</li>"
 "<li><b>Chronic,</b> in roughly 30 to 40 per cent:<ul>"
 "<li><b>Cardiac,</b> the most important form: dilated cardiomyopathy with heart failure, conduction block, ventricular arrhythmias, left ventricular apical aneurysm, mural thrombus and stroke. Sudden cardiac death is common and may be the first event.</li>"
 "<li><b>Digestive:</b> megaoesophagus, causing difficulty swallowing and regurgitation, and megacolon, causing severe constipation and volvulus. Caused by destruction of the enteric nervous system.</li></ul></li></ul>\n"
 "<p>The combination of right bundle branch block with left anterior fascicular block on an ECG in someone from Latin America is close to a signature.</p>\n"
 "<h2>Diagnosis</h2>\n"
 "<ul><li><b>Acute:</b> parasites visible on a blood film, or PCR</li>"
 "<li><b>Chronic:</b> two different serological tests, since no single assay is accurate enough on its own</li>"
 "<li><b>Screening</b> is recommended for anyone who lived in an endemic area, has a family member with Chagas disease, lived in a house built of natural materials in Latin America, or recalls kissing bug bites</li>"
 "<li><b>ECG, echocardiogram and Holter monitoring</b> for anyone who tests positive, repeated periodically through the indeterminate phase</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Antiparasitic treatment</b> remains limited to benznidazole and nifurtimox. Both are poorly tolerated, with frequent rash, neuropathy and gastrointestinal effects, and courses run for two months.</li>"
 "<li><b>Clearly indicated</b> in acute infection, congenital infection, children and adolescents, and reactivation in immunosuppression</li>"
 "<li><b>Recommended</b> for adults in the indeterminate phase, particularly women of childbearing age, to prevent transmission to a future child</li>"
 "<li><b>Debated</b> in established cardiomyopathy, where a large trial reduced parasite load without clearly changing cardiac outcomes</li>"
 "<li><b>Heart failure and arrhythmia management</b> along standard lines, with a low threshold for pacemakers and defibrillators because conduction disease and sudden death are so prominent</li>"
 "<li><b>Anticoagulation</b> where there is apical aneurysm or thrombus</li>"
 "<li><b>Heart transplantation</b> is performed and has reasonable outcomes, with attention to reactivation under immunosuppression</li>"
 "<li><b>Surgery or dilatation</b> for megaoesophagus and megacolon</li></ul>\n",
 [("What is Chagas disease?", "An infection with the parasite Trypanosoma cruzi, spread by triatomine kissing bugs in Latin America. It is silent for decades and then damages the heart or the gut in about a third of those infected."),
  ("How do you catch it?", "Mainly through triatomine bug faeces entering a bite wound or the eyes. It also passes from mother to child, through blood transfusion or transplantation, and through contaminated food."),
  ("What does it do to the heart?", "It causes a dilated cardiomyopathy with heart failure, conduction block, dangerous ventricular arrhythmias and an apical aneurysm. Sudden cardiac death can be the first sign."),
  ("Who should be screened?", "Anyone who lived in an endemic area of Latin America, lived in a house of natural materials there, has a relative with Chagas disease, or recalls kissing bug bites."),
  ("Is there a treatment?", "Benznidazole and nifurtimox are the only antiparasitic drugs. They are clearly indicated in acute, congenital and childhood infection, and in adults without established heart disease, but their role once cardiomyopathy is established is debated."),
  ("Why is it important in a country like Australia?", "Because migrants from endemic areas may carry a silent infection for decades, and screening allows treatment and cardiac surveillance before the damage is done.")],
 [],
 [CHAG],
 [("Atrial fibrillation", "/atrial-fibrillation/"), ("Palpitations", "/palpitations/"), ("Travel vaccines", "/travel-vaccines/")],
 groups=["Infections", "Heart and lifestyle"],
 blurb="A bug bite in Latin America, nothing for thirty years, then a failing heart or a colon the size of a thigh.",
 search="Chagas disease Trypanosoma cruzi kissing bug triatomine chagasic cardiomyopathy megacolon megaoesophagus Romana sign benznidazole nifurtimox right bundle branch block")

fact("podoconiosis", "Podoconiosis: Elephantiasis From the Soil Itself",
 "Podoconiosis explained: swollen, hardened legs caused by walking barefoot on volcanic soil, how it differs from filarial elephantiasis, the stigma it carries, and why shoes prevent it entirely.",
 "Podoconiosis", "Podoconiosis",
 "A disabling swelling of the lower legs caused not by a parasite or an infection but by the soil. Microscopic silica and aluminium silicate particles from red volcanic clay pass through the skin of bare feet and damage the lymphatics. It is entirely preventable with footwear, and it affects millions of people who do not have any.",
 "<h2>What causes it</h2>\n"
 "<p>In highland areas with red clay soils of volcanic origin, mineral microparticles penetrate the skin of the sole, are taken up by lymphatic vessels and lodge in the lymph nodes. Over years they provoke an inflammatory reaction that obliterates the lymphatic drainage of the leg. Fluid and protein accumulate, the tissue fibroses, and the leg thickens.</p>\n"
 "<p>Not everyone exposed develops it, and familial clustering together with genetic studies points to a heritable immune susceptibility: it has been described as a soil-related inflammatory condition in genetically predisposed people.</p>\n"
 "<h2>Where it occurs</h2>\n"
 "<p>Highland tropical Africa, above all Ethiopia, which carries the largest burden, plus Uganda, Cameroon, Rwanda and others, as well as parts of Central America and northern India. It occurs where three things coincide: red volcanic clay, altitude above roughly 1,000 metres, high rainfall, and subsistence farming without shoes.</p>\n"
 "<h2>How it differs from filarial elephantiasis</h2>\n"
 "<ul><li><b>Podoconiosis starts in the foot</b> and ascends, usually stopping below the knee. Filarial lymphoedema more often involves the whole leg and can affect the groin and genitals.</li>"
 "<li><b>Usually both legs,</b> though often asymmetrically. Filarial disease is more often one-sided.</li>"
 "<li><b>No parasite:</b> blood tests for filarial antigen are negative, which is how the two are separated where both are endemic</li>"
 "<li><b>Occurs at altitude,</b> whereas the mosquitoes that transmit filariasis live lower down</li></ul>\n"
 "<h2>What people experience</h2>\n"
 "<ul><li>Early: itching and burning of the forefoot, a splayed appearance, and swelling that goes down overnight</li>"
 "<li>Later: fixed swelling, thickened skin, hard mossy nodules on the foot and shin, and loss of ankle movement</li>"
 "<li>Recurrent acute attacks of pain, fever and redness, which are the most disabling part day to day and cause repeated loss of work</li>"
 "<li>Profound stigma: in affected communities people are excluded from school, marriage, churches and markets, and the condition is frequently and wrongly believed to be contagious or a curse. The social harm often exceeds the physical.</li></ul>\n"
 "<h2>Treatment and prevention</h2>\n"
 "<p>This is one of the conditions where simple measures work extremely well, which is what makes its neglect so frustrating.</p>\n"
 "<ul><li><b>Shoes.</b> Consistent use of protective footwear prevents the condition entirely, and sustained footwear programmes are the core of prevention.</li>"
 "<li><b>Daily foot hygiene:</b> washing in cool water with soap, drying carefully between toes, applying an emollient and treating any fungal infection or wounds</li>"
 "<li><b>Compression bandaging and elevation</b></li>"
 "<li><b>Exercises</b> to maintain ankle movement and lymphatic flow</li>"
 "<li><b>Prompt treatment of acute attacks</b> with rest, elevation, analgesia and antibiotics where there is infection</li>"
 "<li><b>Surgery</b> to remove nodular and verrucous tissue in advanced cases</li>"
 "<li><b>Community education</b> to address the stigma, which is as much a part of treatment as the bandaging</li></ul>\n"
 "<p>Patient-led programmes in Ethiopia have shown that a simple package of hygiene, emollient, bandaging and shoes substantially reduces leg size and the frequency of acute attacks.</p>\n",
 [("What is podoconiosis?", "A non-infectious form of elephantiasis caused by mineral particles from red volcanic soil entering the skin of bare feet and destroying the lymphatic drainage of the leg."),
  ("How is it different from filarial elephantiasis?", "Podoconiosis starts in the foot and usually stops below the knee, affects both legs, occurs at altitude and involves no parasite. Filarial disease is often one-sided and can involve the groin."),
  ("Can it be prevented?", "Yes, completely. Consistent use of shoes prevents it, which is why footwear programmes are the core of prevention in affected regions."),
  ("Is it contagious?", "No. It is caused by soil particles and a heritable immune response, not by an infection. The widespread belief that it is contagious drives much of the stigma attached to it."),
  ("What treatment helps?", "Daily washing and drying of the feet, emollient, treating fungal infection, compression bandaging, elevation, exercises and prompt treatment of acute attacks. Surgery is used for advanced nodular disease."),
  ("Where does it occur?", "Highland tropical Africa, especially Ethiopia, plus parts of Central America and northern India, wherever red volcanic clay, altitude, high rainfall and barefoot farming coincide.")],
 [],
 [POD],
 [("Trench foot", "/trench-foot/"), ("Melioidosis", "/melioidosis/"), ("Travel vaccines", "/travel-vaccines/")],
 groups=["Skin", "Travel and outdoors"],
 blurb="Elephantiasis caused by the soil, not a parasite: entirely preventable with a pair of shoes.",
 search="podoconiosis non-filarial elephantiasis mossy foot volcanic soil silica lymphoedema Ethiopia barefoot footwear stigma")

fact("vasovagal-syncope", "Vasovagal Syncope: The Faint That Is Almost Always Harmless",
 "Vasovagal syncope explained: the warning signs before a faint, why lying flat matters, the counterpressure manoeuvres that abort it, and the red flags that mean it is something else.",
 "Vasovagal syncope", "Vasovagal syncope",
 "The common faint. A reflex drops the heart rate and dilates the blood vessels, the brain briefly loses its blood supply, and the person goes down. At least 1 in 5 people faint at some point. It is harmless in itself, and almost all the risk lies in whether the diagnosis is right.",
 "<h2>What happens</h2>\n"
 "<p>Standing still pools blood in the legs. In susceptible people the heart, under-filled and contracting hard, triggers an inappropriate reflex: sympathetic withdrawal and vagal surge. Blood vessels dilate and the heart slows, blood pressure falls, and cerebral perfusion drops below what consciousness requires. Lying down restores it within seconds, which is why recovery is so quick.</p>\n"
 "<h2>The typical story</h2>\n"
 "<ul><li><b>Triggers:</b> prolonged standing, heat, crowds, pain, the sight of blood, blood tests and injections, strong emotion, dehydration, getting up quickly after a meal, coughing, straining or passing urine</li>"
 "<li><b>Prodrome:</b> several seconds to a minute of warning. Light-headedness, nausea, sweating, feeling hot then cold, ringing in the ears, tunnel vision or greying out, and the person looks pale.</li>"
 "<li><b>The faint:</b> brief loss of consciousness, usually under a minute, with a limp body</li>"
 "<li><b>A few jerks are common</b> and do not mean a seizure. Convulsive syncope is often mislabelled epilepsy.</li>"
 "<li><b>Recovery is rapid</b> and orientation returns almost at once, although fatigue can last hours</li></ul>\n"
 "<h2>The features that mean it is not a simple faint</h2>\n"
 "<p>This is the part that matters. Seek urgent assessment if any of the following apply:</p>\n"
 "<ul><li><b>Fainting during exertion</b> rather than after it: this suggests a cardiac cause until proven otherwise</li>"
 "<li><b>No warning at all,</b> with injury from falling unprotected</li>"
 "<li><b>Fainting while lying down or sitting</b></li>"
 "<li><b>Palpitations before the faint</b></li>"
 "<li><b>Chest pain, breathlessness, or a severe headache</b> associated with it</li>"
 "<li><b>Family history of sudden death under 40,</b> drowning or unexplained accidents</li>"
 "<li><b>Known heart disease, or an abnormal ECG</b></li>"
 "<li><b>Age over 60 at first faint,</b> which raises the index of suspicion considerably</li></ul>\n"
 "<h2>What is checked</h2>\n"
 "<ul><li><b>A careful account of the event,</b> ideally from a witness, which carries more diagnostic weight than any test</li>"
 "<li><b>Lying and standing blood pressure</b> to look for orthostatic hypotension</li>"
 "<li><b>ECG</b> on everyone who faints, looking for conduction disease, pre-excitation, long QT, Brugada pattern and hypertrophy</li>"
 "<li><b>Full blood count and glucose</b> where relevant, and a pregnancy test where appropriate</li>"
 "<li><b>Echocardiography, ambulatory monitoring or tilt testing</b> only where the history or ECG raises concern, not routinely</li></ul>\n"
 "<h2>Managing it</h2>\n"
 "<ul><li><b>Recognise the prodrome and act on it.</b> Lie down and raise the legs at the first warning. Sitting is not as good, and standing and fighting it is how people get hurt.</li>"
 "<li><b>Counterpressure manoeuvres,</b> which can abort an episode: crossing the legs and tensing them, gripping one hand with the other and pulling the arms apart, or squeezing a rubber ball. These raise blood pressure within seconds and are worth practising.</li>"
 "<li><b>Fluid and salt:</b> aim for generous fluid intake and, if blood pressure allows and a doctor agrees, more salt</li>"
 "<li><b>Avoid known triggers</b> where practical, and warn staff before blood tests if you have fainted before, so you can lie down</li>"
 "<li><b>Review medication:</b> antihypertensives, diuretics, alpha blockers, nitrates and some antidepressants all contribute</li>"
 "<li><b>Compression stockings</b> for those who faint on prolonged standing</li>"
 "<li><b>Medication</b> such as fludrocortisone or midodrine for frequent disabling episodes, with modest evidence, and pacing reserved for the small group with documented prolonged asystole</li>"
 "<li><b>Driving:</b> national standards set a period off driving after a faint, which varies with the circumstances. Ask specifically.</li></ul>\n"
 "<h2>If someone faints in front of you</h2>\n"
 "<ul><li>Lie them flat and raise their legs; do not sit them up or prop them in a chair</li>"
 "<li>Loosen tight clothing and give them air</li>"
 "<li>Call an ambulance if they do not come round within a minute, are injured, have chest pain or breathlessness, or fainted during exercise</li></ul>\n",
 [("What is vasovagal syncope?", "The common faint. A reflex slows the heart and dilates the blood vessels, briefly reducing blood flow to the brain. At least 1 in 5 people experience it."),
  ("What are the warning signs?", "Light-headedness, nausea, sweating, feeling hot then cold, ringing in the ears and tunnel vision, usually over several seconds to a minute before the faint."),
  ("Can you stop a faint coming on?", "Often, yes. Lie down and raise the legs at the first warning, or use counterpressure manoeuvres: crossing and tensing the legs, or gripping your hands and pulling your arms apart."),
  ("Is jerking during a faint a seizure?", "Usually not. Brief jerks are common in fainting and are frequently mislabelled as epilepsy. Recovery of orientation is rapid after a faint and slow after a seizure."),
  ("When is fainting a warning sign?", "If it happens during exertion, while lying down, with no warning, with palpitations or chest pain, or if there is heart disease, an abnormal ECG or a family history of sudden death."),
  ("What should I do if someone faints?", "Lie them flat and raise their legs. Do not sit them up. Call an ambulance if they do not recover within a minute or fainted during exercise.")],
 [],
 [VVS],
 [("Palpitations", "/palpitations/"), ("Blood pressure", "/blood-pressure/"), ("POTS", "/pots/")],
 groups=["Heart and lifestyle", "Brain and nerves"],
 blurb="A harmless reflex faint, unless it happened during exercise, lying down, or with no warning at all.",
 search="vasovagal syncope faint neurally mediated reflex syncope prodrome counterpressure manoeuvre tilt test convulsive syncope exertional syncope red flags")

fact("adpkd", "Polycystic Kidney Disease: Cysts, Blood Pressure and Time",
 "Autosomal dominant polycystic kidney disease explained: inherited kidney cysts, the Mayo imaging class that predicts how fast it moves, intracranial aneurysms, and what tolvaptan actually does.",
 "Autosomal dominant polycystic kidney disease", "Autosomal dominant polycystic kidney disease",
 "The most common inherited kidney disease in the world. Cysts form and grow through adult life until the kidneys fail, usually in the fifties or sixties, and it accounts for 5 to 10 per cent of all kidney failure. What is new is that progression can be predicted and, for the fastest group, slowed.",
 "<h2>The basics</h2>\n"
 "<ul><li><b>Genes:</b> PKD1 in about 78 per cent and PKD2 in about 15 per cent. PKD1 disease progresses faster and reaches kidney failure around 20 years earlier on average.</li>"
 "<li><b>Inheritance:</b> autosomal dominant, so each child of an affected parent has a 50 per cent chance. Between 10 and 25 per cent of families have no affected parent, representing new mutations.</li>"
 "<li><b>Prevalence</b> is around 9 per 10,000 people.</li>"
 "<li><b>Usually diagnosed</b> between the ages of about 27 and 42, often through family screening or an incidental scan.</li></ul>\n"
 "<h2>What it causes</h2>\n"
 "<ul><li><b>High blood pressure,</b> in 70 to 80 per cent, often starting in the twenties or thirties and before any fall in kidney function. It is the single most modifiable factor.</li>"
 "<li><b>Flank or back pain,</b> from cyst growth, bleeding into a cyst, infection or stones</li>"
 "<li><b>Blood in the urine,</b> often after minor trauma or exertion</li>"
 "<li><b>Kidney stones,</b> in around a fifth</li>"
 "<li><b>Cyst infection,</b> which is difficult to treat and needs lipid-soluble antibiotics that penetrate cysts</li>"
 "<li><b>Liver cysts</b> in more than 90 per cent over the age of 35, occasionally large enough to cause discomfort or need intervention. Liver function is almost always preserved.</li>"
 "<li><b>Intracranial aneurysms</b> in 9 to 14 per cent, with a rupture rate of around 0.57 per 1,000 patient-years</li>"
 "<li><b>Progressive kidney failure:</b> about half of people need dialysis or a transplant by the age of 62</li></ul>\n"
 "<h2>Predicting how fast it will move</h2>\n"
 "<p>This is the real advance. The <b>Mayo Imaging Classification</b> uses total kidney volume adjusted for height and age to sort people from class 1A to 1E:</p>\n"
 "<ul><li><b>1A and 1B:</b> kidneys growing 1 to 5 per cent a year, slower progression</li>"
 "<li><b>1C to 1E:</b> growing 6 to 10 per cent a year, with kidney replacement therapy reached on average at 58 years for 1C, 52 for 1D and 43 for 1E</li></ul>\n"
 "<p>That classification decides both how tightly blood pressure is managed and who is offered specific treatment.</p>\n"
 "<h2>Management</h2>\n"
 "<ul><li><b>Blood pressure:</b> systolic below 120 mmHg for most, and below 110/75 for those in classes 1C to 1E who are under 50 with preserved kidney function. ACE inhibitors or angiotensin receptor blockers are first line.</li>"
 "<li><b>Dietary sodium under 2,000 mg a day,</b> weight management, and generous fluid intake above 2.5 litres daily, which suppresses vasopressin</li>"
 "<li><b>Tolvaptan,</b> a vasopressin V2 receptor antagonist, for those in classes 1C to 1E or losing more than 3 mL/min/1.73m2 of filtration a year. It slows the decline in kidney function by roughly 1 mL/min/1.73m2 per year. It causes marked thirst and frequent urination, and requires regular liver monitoring because of a risk of liver injury.</li>"
 "<li><b>Avoid long-term non-steroidal anti-inflammatories,</b> and manage stones and infections promptly</li>"
 "<li><b>Screening for intracranial aneurysm</b> with MR angiography where there is a family history of aneurysm or subarachnoid haemorrhage, a high-risk occupation, or before major surgery. Universal screening is not standard.</li>"
 "<li><b>Genetic counselling and family screening,</b> with a conversation about when to test, since diagnosis affects insurance and employment in some settings</li>"
 "<li><b>Transplantation</b> gives good outcomes, and the native kidneys are often left in place</li></ul>\n"
 "<h2>See a doctor if</h2>\n"
 "<ul><li>You have a parent or sibling with polycystic kidney disease and have never been assessed</li>"
 "<li>You develop sudden severe flank pain, fever, or blood in the urine</li>"
 "<li>You get a sudden, severe headache unlike any before, which needs emergency assessment for a bleed</li>"
 "<li>Your blood pressure is rising, even if you feel completely well</li></ul>\n",
 [("What is autosomal dominant polycystic kidney disease?", "An inherited condition in which cysts develop and grow in the kidneys through adult life, eventually causing kidney failure. It is the most common inherited kidney disease worldwide."),
  ("Will my children inherit it?", "Each child of an affected parent has a 50 per cent chance. Between 10 and 25 per cent of cases arise as new mutations with no affected parent."),
  ("When does kidney failure happen?", "About half of people need dialysis or a transplant by the age of 62, but this varies widely and depends on the gene involved and how fast the kidneys are growing."),
  ("What is the Mayo imaging classification?", "A way of grading how fast the disease is progressing, based on total kidney volume adjusted for height and age. Classes 1C to 1E progress fastest and reach kidney failure earliest."),
  ("Does tolvaptan work?", "It slows the decline in kidney function by roughly 1 mL/min/1.73m2 per year in those at high risk of rapid progression. It causes considerable thirst and urination and needs liver monitoring."),
  ("Should I be screened for a brain aneurysm?", "Not everyone. Screening with MR angiography is recommended where there is a family history of aneurysm or bleed, a high-risk occupation, or before major surgery.")],
 [],
 [PKD],
 [("Chronic kidney disease", "/chronic-kidney-disease/"), ("Blood pressure", "/blood-pressure/"), ("Kidney stones", "/kidney-stones/")],
 groups=["Kidneys and bladder"],
 blurb="Inherited kidney cysts that grow for decades: blood pressure first, and now a way to predict who progresses fast.",
 search="autosomal dominant polycystic kidney disease ADPKD PKD1 PKD2 Mayo imaging classification total kidney volume tolvaptan intracranial aneurysm liver cysts dialysis")

fact("holiday-heart-syndrome", "Holiday Heart Syndrome: Atrial Fibrillation After a Big Night",
 "Holiday heart syndrome explained: atrial fibrillation triggered by binge drinking in otherwise healthy people, why it clusters around weekends and holidays, and what the dose-response data show.",
 "Holiday heart syndrome", "Holiday heart syndrome",
 "An episode of atrial fibrillation in an otherwise healthy person after a bout of heavy drinking. Described in 1978 from a cluster of cases around weekends and public holidays, and still the reason emergency departments see a surge of palpitations on New Year's Day.",
 "<h2>What happens</h2>\n"
 "<p>Alcohol has several short-term effects on the atria that together make fibrillation more likely:</p>\n"
 "<ul><li><b>Shortened atrial refractory period</b> and slowed conduction, which favours re-entry</li>"
 "<li><b>Sympathetic activation</b> during drinking and in the hours after, especially during withdrawal and disrupted sleep</li>"
 "<li><b>Calcium handling:</b> work in animal models implicates leaky ryanodine receptors, the same channels involved in some inherited arrhythmias, with calcium escaping and triggering ectopic activity</li>"
 "<li><b>Electrolyte shifts and dehydration,</b> particularly magnesium and potassium</li>"
 "<li><b>Obstructive sleep apnoea,</b> worsened by alcohol, which independently provokes atrial fibrillation</li></ul>\n"
 "<h2>The pattern</h2>\n"
 "<ul><li>Palpitations, often starting overnight or on waking, after an evening of heavy drinking</li>"
 "<li>Breathlessness, chest discomfort, light-headedness or simply a sense of the heart racing irregularly</li>"
 "<li>Usually in someone with no known heart disease</li>"
 "<li>Most episodes revert to normal rhythm on their own within 24 hours</li>"
 "<li>Other arrhythmias occur too, including atrial flutter and frequent ectopics, but atrial fibrillation dominates</li></ul>\n"
 "<h2>What the evidence says about alcohol and atrial fibrillation</h2>\n"
 "<p>Holiday heart was once seen as a one-off curiosity in binge drinkers. The data have moved considerably since:</p>\n"
 "<ul><li><b>There is a dose-response relationship.</b> Regular moderate drinking raises the long-term risk of atrial fibrillation, with each additional standard drink a day adding measurable risk.</li>"
 "<li><b>Abstinence works.</b> A randomised trial of alcohol abstinence in regular drinkers with atrial fibrillation substantially reduced the recurrence and burden of the arrhythmia.</li>"
 "<li><b>No safe threshold has been identified</b> for atrial fibrillation specifically, unlike some other cardiovascular endpoints.</li>"
 "<li><b>Individual trigger patterns are real.</b> Many people can identify alcohol as reliably provoking their episodes, and that observation should be taken seriously rather than dismissed.</li></ul>\n"
 "<h2>What to do</h2>\n"
 "<ul><li><b>A first episode of an irregular fast heartbeat needs assessment,</b> not waiting it out at home. An ECG while it is happening is worth a great deal, because the rhythm may have reverted by the time anyone looks.</li>"
 "<li><b>Investigation</b> looks for the things that make it more than a one-off: thyroid function, electrolytes, blood count, an echocardiogram, and screening for sleep apnoea.</li>"
 "<li><b>Stroke risk is assessed on the same basis as any atrial fibrillation.</b> A reversible trigger does not exempt someone from the risk score; a first alcohol-related episode in a person with other risk factors still warrants that conversation.</li>"
 "<li><b>Rate or rhythm control</b> as appropriate, though many episodes revert spontaneously within a day.</li>"
 "<li><b>Address the alcohol,</b> which is the actual treatment. Reducing or stopping genuinely reduces recurrence, and that is a more useful conversation than a lecture about the one night.</li></ul>\n"
 "<h2>Go to an emergency department if</h2>\n"
 "<ul><li>Your heart is racing irregularly and you have chest pain, breathlessness or feel faint</li>"
 "<li>Palpitations last more than a few hours</li>"
 "<li>You have had a stroke or have heart disease and develop palpitations</li>"
 "<li>This is the first time your heart has done this</li></ul>\n",
 [("What is holiday heart syndrome?", "Atrial fibrillation triggered by heavy drinking in a person with no known heart disease. It was named for the clustering of cases around weekends and public holidays."),
  ("How much alcohol causes it?", "Classically a binge, but the relationship is dose-dependent. Regular moderate drinking also raises the long-term risk of atrial fibrillation, and no safe threshold has been identified."),
  ("Does it go away on its own?", "Most episodes revert to normal rhythm within 24 hours. Even so, a first episode should be assessed rather than waited out at home."),
  ("Does cutting down alcohol help?", "Yes. A randomised trial of alcohol abstinence in regular drinkers with atrial fibrillation substantially reduced how often the arrhythmia recurred and how long it lasted."),
  ("Do I still need a stroke risk assessment?", "Yes. A reversible trigger does not remove the stroke risk associated with atrial fibrillation, which is assessed on the usual risk factors."),
  ("What else is checked?", "Thyroid function, electrolytes, blood count, an echocardiogram and screening for obstructive sleep apnoea, which alcohol worsens and which independently provokes atrial fibrillation.")],
 [],
 [HHS],
 [("Atrial fibrillation", "/atrial-fibrillation/"), ("Alcohol", "/alcohol/"), ("Palpitations", "/palpitations/")],
 groups=["Heart and lifestyle"],
 blurb="A big night, then an irregular heart on New Year's Day: usually self-correcting, and the alcohol is the treatment.",
 search="holiday heart syndrome alcohol atrial fibrillation binge drinking palpitations New Year abstinence trial ryanodine receptor sleep apnoea")

fact("phossy-jaw", "Phossy Jaw: The Matchgirls' Disease",
 "Phossy jaw explained: phosphorus necrosis of the jaw in Victorian match factory workers, the strike that ended it, and the uncomfortable resemblance to modern bisphosphonate osteonecrosis.",
 "Phossy jaw", "Phossy jaw",
 "Between roughly 1858 and 1906, workers in match factories developed an agonising destruction of the jawbone. It glowed greenish-white in the dark, it killed about one in five of those affected, and it was caused by the white phosphorus in strike-anywhere matches. It took a strike by teenage factory workers to begin ending it.",
 "<h2>What happened to them</h2>\n"
 "<p>Match factories used white, or yellow, phosphorus. Workers called mixers, dippers and boxers stood over heated vats and breathed the fumes for twelve hours a day. Office staff in the same buildings were unaffected, which is what eventually pointed to the fumes rather than to anything else.</p>\n"
 "<ul><li>Toothache and swelling of the gums, usually starting in a tooth socket after an extraction</li>"
 "<li>Discharging sinuses through the cheek, and a foul, unmistakable smell</li>"
 "<li>Progressive exposure and death of the jawbone, often the mandible, with sequestration of dead bone</li>"
 "<li>Bone that fluoresced greenish-white in darkness</li>"
 "<li>Disfiguring surgery to remove the jaw, or death from sepsis and organ failure, with a reported mortality around 20 per cent</li></ul>\n"
 "<h2>The matchgirls' strike</h2>\n"
 "<p>In 1888, around 1,400 women and girls at the Bryant and May factory in Bow, East London walked out, after the journalist Annie Besant published an account of their conditions and the company tried to force workers to sign a denial. The strike succeeded, and it is remembered as a landmark in the organisation of unskilled labour.</p>\n"
 "<p>It did not by itself end phossy jaw. That took the development of a safe alternative, red phosphorus and later phosphorus sesquisulfide, and legislation: Britain's White Phosphorus Matches Prohibition Act of 1908 followed an international agreement at Berne in 1906, and other countries passed similar laws. Within a few years the disease effectively disappeared.</p>\n"
 "<h2>Why it is more than a historical footnote</h2>\n"
 "<p>A forensic analysis published in 2008 proposed that white phosphorus, combining with water, carbon dioxide and amino acids in the body, forms compounds chemically close to the amino bisphosphonates used today. On that account, phossy jaw was bisphosphonate-induced osteonecrosis of the jaw, almost a century before bisphosphonates were synthesised.</p>\n"
 "<p>The clinical resemblance is striking: both involve exposed, non-healing bone in the jaw, both are typically precipitated by a dental extraction, both affect the mandible more than the maxilla, and both are notoriously difficult to treat. Modern medication-related osteonecrosis of the jaw is seen with bisphosphonates and denosumab, overwhelmingly at the high doses used in cancer rather than the doses used for osteoporosis, where it is rare.</p>\n"
 "<h2>What it leaves behind</h2>\n"
 "<ul><li><b>Dental assessment before starting</b> high-dose bone-modifying treatment, and completing any needed extractions first</li>"
 "<li><b>Good oral hygiene and regular dental care</b> during treatment</li>"
 "<li><b>Telling your dentist</b> that you are on a bisphosphonate or denosumab before any extraction</li>"
 "<li><b>Keeping a sense of proportion:</b> for osteoporosis doses, the risk is very low and the fracture prevention benefit substantially outweighs it. The history is a reason for dental care, not for refusing treatment.</li></ul>\n"
 "<p>And a broader lesson: an occupational disease described in detail for fifty years, with an obvious cause and an available substitute, continued because the substitute cost more.</p>\n",
 [("What was phossy jaw?", "Destruction of the jawbone in match factory workers exposed to white phosphorus fumes, occurring from around 1858 to 1906. It caused abscesses, bone death and a mortality of about 20 per cent."),
  ("What caused it?", "White phosphorus, the ingredient in strike-anywhere matches. Workers who stood over heated vats were affected, while office staff in the same buildings were not."),
  ("What was the matchgirls' strike?", "A walkout by around 1,400 women and girls at the Bryant and May factory in London in 1888, after conditions were publicised by Annie Besant. It is a landmark in labour organising."),
  ("How was it eventually stopped?", "By replacing white phosphorus with safer alternatives and by legislation, including the international Berne agreement of 1906 and Britain's prohibition act of 1908."),
  ("Is it related to modern osteonecrosis of the jaw?", "It appears so. A forensic analysis proposed that white phosphorus forms compounds in the body resembling amino bisphosphonates, making phossy jaw an early form of bisphosphonate-related osteonecrosis."),
  ("Should I worry about bisphosphonates for osteoporosis?", "Osteonecrosis of the jaw is rare at osteoporosis doses and the fracture prevention benefit outweighs it. Have a dental check before starting, keep up dental care, and tell your dentist what you take.")],
 [],
 [PJ],
 [("Osteoporosis", "/osteoporosis/"), ("Early childhood caries", "/early-childhood-caries/"), ("Rare conditions", "/rare-conditions/")],
 groups=["Bones and joints", "Other"],
 blurb="Jawbone that glowed in the dark: a Victorian factory disease that turns out to be bisphosphonate osteonecrosis.",
 search="phossy jaw phosphorus necrosis mandible white phosphorus matches Bryant and May matchgirls strike Annie Besant bisphosphonate osteonecrosis MRONJ")
