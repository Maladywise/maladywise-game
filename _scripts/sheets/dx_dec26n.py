# Dxtective answers without fact sheets, batch N (11 Dec 2026).
# Run: python3 _scripts/gen_sheets.py _scripts/sheets/dx_dec26n.py
AO = ("Isselbacher EM et al. 2022 ACC/AHA guideline for the diagnosis and management of aortic disease. Circulation 2022;146:e334-482", "https://doi.org/10.1161/CIR.0000000000001106")
VTE = ("Khan F, Tritschler T, Kahn SR, Rodger MA. Venous thromboembolism. Lancet 2021;398:64-77", "https://doi.org/10.1016/S0140-6736(20)32658-1")
SAH = ("Robba C et al. Contemporary management of aneurysmal subarachnoid haemorrhage: an update for the intensivist. Intensive Care Med 2024;50:646-64", "https://doi.org/10.1007/s00134-024-07387-7")
AXS = ("Bittar M, Deodhar A. Axial spondyloarthritis: a review. JAMA 2025;333:408-20", "https://doi.org/10.1001/jama.2024.20917")
ALP = ("Torra R et al. Diagnosis, management and treatment of Alport syndrome: 2024 guideline on behalf of ERKNet, ERA and ESPN. Nephrol Dial Transplant 2025;40:1091-106", "https://doi.org/10.1093/ndt/gfae265")
TLE = ("Abe D et al. Epilepsy surgery for dominant-side mesial temporal lobe epilepsy without hippocampal sclerosis. J Clin Neurosci 2023;111:16-21", "https://doi.org/10.1016/j.jocn.2023.02.017")
PBC = ("European Association for the Study of the Liver. EASL clinical practice guidelines: diagnosis and management of patients with primary biliary cholangitis. J Hepatol 2017;67:145-72", "https://doi.org/10.1016/j.jhep.2017.03.022")
BIP = ("Yatham LN et al. CANMAT and ISBD 2018 guidelines for the management of patients with bipolar disorder. Bipolar Disord 2018;20:97-170", "https://doi.org/10.1111/bdi.12609")

fact("aortic-dissection", "Aortic Dissection: Tearing Pain That Moves",
 "Aortic dissection explained: a tear in the aortic wall causing sudden tearing chest or back pain, unequal pulses, why it is so often missed, and the difference between type A and type B.",
 "Aortic dissection", "Aortic dissection",
 "Blood tears into the wall of the aorta and strips its layers apart, creating a second channel. Pain is sudden, severe and often described as tearing or ripping. It is the great mimic of myocardial infarction, stroke and acute abdomen, and the consequences of treating it as one of those are catastrophic.",
 "<h2>What happens</h2>\n"
 "<p>A tear in the intima lets blood into the media, which separates along the length of the vessel. The false lumen can compress the true one, obstruct branch arteries, rupture into the pericardium causing tamponade, or tear back into the aortic valve causing acute regurgitation.</p>\n"
 "<ul><li><b>Type A</b> involves the ascending aorta. It is a surgical emergency with a mortality that rises by roughly 1 to 2 per cent per hour untreated.</li>"
 "<li><b>Type B</b> involves only the descending aorta. It is usually managed medically unless there is rupture or organ or limb ischaemia.</li></ul>\n"
 "<h2>Who is at risk</h2>\n"
 "<ul><li><b>Hypertension,</b> present in the great majority</li>"
 "<li><b>Connective tissue disorders:</b> Marfan, Loeys-Dietz, vascular Ehlers-Danlos, and familial thoracic aortic aneurysm</li>"
 "<li><b>Bicuspid aortic valve</b> and coarctation</li>"
 "<li><b>Pregnancy,</b> particularly the third trimester and peripartum period, especially with an underlying aortopathy</li>"
 "<li><b>Cocaine and amphetamine use,</b> and heavy weightlifting</li>"
 "<li><b>Inflammatory aortitis,</b> including giant cell and Takayasu arteritis</li>"
 "<li><b>Previous cardiac surgery or catheterisation</b></li></ul>\n"
 "<h2>How it presents</h2>\n"
 "<ul><li><b>Sudden severe pain,</b> maximal at onset, classically tearing or ripping. Chest pain for ascending, interscapular back pain for descending, and it may <b>migrate</b> as the dissection extends.</li>"
 "<li><b>Pulse deficit or a blood pressure difference between arms,</b> present in a minority but very suggestive when found</li>"
 "<li><b>New aortic regurgitation murmur</b></li>"
 "<li><b>Neurological deficits:</b> stroke, paraplegia from spinal artery involvement, or Horner syndrome</li>"
 "<li><b>Syncope,</b> often meaning tamponade</li>"
 "<li><b>Abdominal pain, limb ischaemia or acute kidney injury</b> from branch occlusion</li>"
 "<li><b>Painless dissection</b> in around 1 in 20, more often in those with diabetes or Marfan syndrome</li></ul>\n"
 "<h2>Why it is missed</h2>\n"
 "<p>Because it imitates commoner things. It is misdiagnosed as acute coronary syndrome, stroke, pulmonary embolism, renal colic or acute abdomen. Two particular traps:</p>\n"
 "<ul><li><b>It can cause a genuine myocardial infarction,</b> usually inferior, by shearing the right coronary ostium. Thrombolysis or anticoagulation then has disastrous consequences.</li>"
 "<li><b>A normal chest X-ray does not exclude it.</b> A widened mediastinum is absent in a substantial minority.</li></ul>\n"
 "<h2>Investigation</h2>\n"
 "<ul><li><b>CT angiography of the whole aorta,</b> the test of choice, and it should not be delayed for other investigations</li>"
 "<li><b>Transoesophageal echocardiography</b> where the patient is too unstable to move</li>"
 "<li><b>D-dimer</b> is usually raised and a normal value in low-risk patients argues against it, but it must not be used to rule it out when suspicion is high</li>"
 "<li><b>ECG and troponin,</b> which can be abnormal and misleading</li>"
 "<li><b>Blood pressure in both arms,</b> and examination of all pulses</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Lower the force of ejection first.</b> Intravenous beta blockade to bring the heart rate to around 60, then a vasodilator for blood pressure. Giving a vasodilator first causes reflex tachycardia and worsens the shear force on the wall.</li>"
 "<li><b>Analgesia,</b> generously, since pain itself drives blood pressure</li>"
 "<li><b>Urgent cardiothoracic surgery for type A</b></li>"
 "<li><b>Medical management for uncomplicated type B,</b> with thoracic endovascular repair for rupture, malperfusion or refractory pain</li>"
 "<li><b>Lifelong blood pressure control and imaging surveillance,</b> plus genetic assessment and family screening where an aortopathy is suspected</li></ul>\n"
 "<h2>Call an ambulance if</h2>\n"
 "<ul><li>You have sudden severe chest or back pain, worst at the very start</li>"
 "<li>The pain is tearing or ripping, or moves from chest to back or abdomen</li>"
 "<li>Chest pain comes with weakness, numbness, difficulty speaking or fainting</li>"
 "<li>You have Marfan syndrome or a known aortic aneurysm and develop sudden pain</li></ul>\n",
 [("What is an aortic dissection?", "A tear in the inner lining of the aorta that lets blood split the layers of the wall apart, creating a false channel that can block branches, rupture or damage the aortic valve."),
  ("What does it feel like?", "Sudden, severe pain that is worst at the very start, often described as tearing or ripping, in the chest or between the shoulder blades, and it may move as the tear extends."),
  ("Why is it so often missed?", "Because it mimics heart attack, stroke, pulmonary embolism and acute abdomen. It can even cause a genuine heart attack, after which thrombolysis would be disastrous."),
  ("Does a normal chest X-ray rule it out?", "No. A widened mediastinum is absent in a substantial minority, so CT angiography of the whole aorta is the test of choice."),
  ("What is the difference between type A and type B?", "Type A involves the ascending aorta and needs urgent surgery, with mortality rising by 1 to 2 per cent per hour untreated. Type B involves only the descending aorta and is usually managed medically."),
  ("Why are beta blockers given before blood pressure medicines?", "Because lowering blood pressure first causes a reflex rise in heart rate, which increases the shearing force on the aortic wall and can extend the dissection.")],
 [],
 [AO],
 [("Blood pressure", "/blood-pressure/"), ("Carotid artery dissection", "/carotid-artery-dissection/"), ("Atypical presentations", "/atypical-presentations/")],
 groups=["Heart and lifestyle"],
 blurb="Tearing pain that is worst at the first second and then moves: beta blocker first, CT the whole aorta.",
 search="aortic dissection type A type B tearing chest pain pulse deficit CT angiography beta blocker Marfan bicuspid valve widened mediastinum D-dimer")

fact("pulmonary-embolism", "Pulmonary Embolism: A Clot That Reaches the Lungs",
 "Pulmonary embolism explained: breathlessness and chest pain from a clot in the lung arteries, how Wells and D-dimer are used, when a CT is needed, and how long anticoagulation lasts.",
 "Pulmonary embolism", "Pulmonary embolism",
 "A clot, usually from a deep vein in the leg, travels to the lung arteries and blocks blood flow. It causes sudden breathlessness and chest pain, but it is notorious for presenting vaguely, and it remains a leading cause of preventable hospital death.",
 "<h2>Where the clot comes from</h2>\n"
 "<p>Most arise from deep vein thrombosis in the legs or pelvis. Pulmonary embolism and deep vein thrombosis are two presentations of the same disease, venous thromboembolism, and risk factors are shared.</p>\n"
 "<ul><li><b>Immobility:</b> surgery, hospital admission, plaster casts, long-haul travel</li>"
 "<li><b>Cancer,</b> which both increases clot risk and may be revealed by one</li>"
 "<li><b>Pregnancy and the six weeks after delivery,</b> and oestrogen-containing contraception or hormone therapy</li>"
 "<li><b>Previous venous thromboembolism,</b> the strongest single predictor</li>"
 "<li><b>Inherited thrombophilia,</b> obesity, smoking, increasing age</li>"
 "<li><b>No identifiable provoking factor</b> in a substantial proportion, which affects how long treatment continues</li></ul>\n"
 "<h2>Symptoms</h2>\n"
 "<ul><li><b>Sudden breathlessness,</b> the commonest symptom</li>"
 "<li><b>Pleuritic chest pain,</b> sharp and worse on breathing in</li>"
 "<li><b>Cough, sometimes with blood</b></li>"
 "<li><b>Fast heart rate and fast breathing</b></li>"
 "<li><b>Leg swelling or calf pain</b> in a minority</li>"
 "<li><b>Syncope or collapse</b> with a large central clot, and shock in massive embolism</li>"
 "<li><b>Nothing specific at all</b> in many, particularly older people, in whom the only sign may be unexplained breathlessness or a fall in oxygen saturation</li></ul>\n"
 "<h2>How it is worked up</h2>\n"
 "<p>Testing is driven by pre-test probability, because scanning everyone finds clots that would never have mattered while missing the point in those at genuine risk.</p>\n"
 "<ul><li><b>Wells or revised Geneva score</b> to classify probability</li>"
 "<li><b>PERC rule</b> in very low risk patients, which can exclude the diagnosis without any test</li>"
 "<li><b>D-dimer</b> in low or intermediate probability: a normal result excludes it. Age-adjusted thresholds reduce unnecessary scanning in older people. A raised D-dimer is not diagnostic: it rises in infection, surgery, pregnancy, cancer and inflammation.</li>"
 "<li><b>CT pulmonary angiography</b> for high probability or a raised D-dimer</li>"
 "<li><b>Ventilation-perfusion scanning</b> where contrast or radiation to breast tissue is a concern, including in pregnancy</li>"
 "<li><b>Echocardiography</b> in shock, looking for right ventricular strain, which can justify immediate treatment</li>"
 "<li><b>Troponin and BNP</b> for risk stratification rather than diagnosis</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Anticoagulation,</b> usually a direct oral anticoagulant such as apixaban or rivaroxaban, started as soon as the diagnosis is likely rather than waiting for confirmation in high-probability cases</li>"
 "<li><b>Low molecular weight heparin</b> in pregnancy and in many people with cancer, and warfarin where DOACs are unsuitable, including severe kidney impairment and antiphospholipid syndrome</li>"
 "<li><b>Thrombolysis</b> for massive embolism with shock, and catheter-directed treatment in selected intermediate-high risk patients</li>"
 "<li><b>Outpatient management</b> for low-risk patients identified with tools such as the PESI score, which is now routine in many services</li>"
 "<li><b>Duration:</b> at least three months. Provoked by a transient factor such as surgery, three months is usually enough. Unprovoked or ongoing risk such as active cancer, extended or indefinite treatment, with periodic reassessment of bleeding risk.</li>"
 "<li><b>Compression stockings</b> for post-thrombotic symptoms, and follow-up for persistent breathlessness, which may indicate chronic thromboembolic pulmonary hypertension</li></ul>\n"
 "<h2>Call an ambulance if</h2>\n"
 "<ul><li>You become suddenly short of breath, particularly with chest pain worse on breathing in</li>"
 "<li>You cough up blood</li>"
 "<li>You feel faint, collapse or your lips turn blue</li>"
 "<li>One leg becomes swollen and painful and you then become breathless</li></ul>\n",
 [("What is a pulmonary embolism?", "A clot, usually from a deep vein in the leg or pelvis, that travels to the lung arteries and blocks blood flow, causing breathlessness and chest pain."),
  ("What does a raised D-dimer mean?", "Not much on its own. It rises in infection, surgery, pregnancy, cancer and inflammation. Its value is that a normal result in a low-risk person excludes the diagnosis."),
  ("How is it diagnosed?", "By assessing pre-test probability with a score such as Wells, then using D-dimer in lower-risk patients and CT pulmonary angiography where probability is high or D-dimer is raised."),
  ("How long is treatment?", "At least three months. If provoked by a temporary factor such as surgery, that is usually enough. If unprovoked or with ongoing risk, treatment is often extended indefinitely."),
  ("Can it be treated at home?", "Yes, for low-risk patients identified with scoring tools, outpatient treatment with a direct oral anticoagulant is now routine in many services."),
  ("What if I am still breathless months later?", "Persistent breathlessness should be assessed, as a small proportion develop chronic thromboembolic pulmonary hypertension, which is treatable.")],
 [],
 [VTE],
 [("Blood tests", "/blood-tests/"), ("Contraception", "/contraception/"), ("Atypical presentations", "/atypical-presentations/")],
 groups=["Lungs and breathing", "Heart and lifestyle"],
 blurb="Sudden breathlessness with pleuritic pain: score first, then D-dimer or CT, and start treating before you are sure.",
 search="pulmonary embolism PE venous thromboembolism Wells score PERC rule D-dimer CT pulmonary angiogram apixaban rivaroxaban thrombolysis PESI provoked unprovoked")

fact("subarachnoid-haemorrhage", "Subarachnoid Haemorrhage: The Worst Headache of Your Life",
 "Subarachnoid haemorrhage explained: a thunderclap headache from a ruptured aneurysm, why a normal CT after six hours is not enough, and the vasospasm that comes days later.",
 "Subarachnoid haemorrhage", "Subarachnoid haemorrhage",
 "Bleeding into the space around the brain, usually from a ruptured berry aneurysm. The headache is sudden and maximal within seconds, which is what distinguishes it. Around a third of people die and many survivors are left disabled, and the outcome depends heavily on how quickly it is recognised.",
 "<h2>The headache</h2>\n"
 "<p>The feature that matters is <b>time to peak intensity</b>, not severity. A thunderclap headache reaches maximum within a minute, usually within seconds. People describe being hit on the head, or the worst headache of their life.</p>\n"
 "<ul><li>Often during exertion, straining or sexual activity, though it can occur at rest</li>"
 "<li>Vomiting, neck stiffness, photophobia, which develop over hours</li>"
 "<li>Brief loss of consciousness or a seizure at onset in a proportion</li>"
 "<li>Focal deficits, or a third nerve palsy with a dilated pupil from a posterior communicating artery aneurysm</li>"
 "<li><b>Sentinel headache:</b> a smaller warning bleed days or weeks before, present in up to a fifth and routinely dismissed as migraine. Recognising it is the single biggest opportunity to change the outcome.</li></ul>\n"
 "<h2>Risk factors</h2>\n"
 "<ul><li>Hypertension and smoking, the two main modifiable ones</li>"
 "<li>Family history in a first-degree relative</li>"
 "<li>Autosomal dominant polycystic kidney disease, Ehlers-Danlos and other connective tissue disorders</li>"
 "<li>Heavy alcohol use, and cocaine or amphetamine use</li>"
 "<li>Women more often than men, with incidence rising after middle age</li></ul>\n"
 "<h2>Investigation, and the six-hour rule</h2>\n"
 "<ul><li><b>Non-contrast CT head,</b> which is close to 100 per cent sensitive within six hours of onset when read by an experienced radiologist on a modern scanner</li>"
 "<li><b>After six hours, sensitivity falls,</b> and a normal CT does not exclude it. The next step is <b>lumbar puncture</b> at least 12 hours after onset, looking for <b>xanthochromia</b>, the yellow discolouration from breakdown of haemoglobin, which distinguishes a true bleed from a traumatic tap.</li>"
 "<li><b>CT angiography</b> to find the aneurysm once blood is confirmed</li>"
 "<li><b>Digital subtraction angiography</b> where CT angiography is negative but the bleeding pattern suggests an aneurysm</li>"
 "<li><b>Do not be reassured by a resolving headache.</b> Many patients feel better by the time they are seen.</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Transfer to a neurosurgical centre</b> and admission to intensive care</li>"
 "<li><b>Secure the aneurysm within 24 to 72 hours,</b> by endovascular coiling or surgical clipping, because rebleeding is most likely early and is usually fatal</li>"
 "<li><b>Nimodipine</b> orally for 21 days, which improves neurological outcome and is one of the few drugs with clear benefit here</li>"
 "<li><b>Blood pressure control</b> before the aneurysm is secured, then careful maintenance of perfusion afterwards</li>"
 "<li><b>Analgesia and antiemetics,</b> and management of raised intracranial pressure and hydrocephalus, which often needs an external ventricular drain</li></ul>\n"
 "<h2>What happens in the second week</h2>\n"
 "<p><b>Delayed cerebral ischaemia</b>, associated with vasospasm, typically develops between days 4 and 14. It causes new neurological deficits or a drop in conscious level and is a major cause of disability in people who survived the initial bleed. Patients are monitored closely through this period with transcranial Doppler and repeated neurological assessment, and treated with induced hypertension and sometimes endovascular therapy.</p>\n"
 "<p>Other later problems include hydrocephalus, hyponatraemia from cerebral salt wasting or SIADH, seizures, and cardiac stunning resembling takotsubo cardiomyopathy.</p>\n"
 "<h2>Afterwards</h2>\n"
 "<p>Fatigue, poor concentration, memory difficulty, mood change and headache are extremely common in survivors and persist for months to years, even in those with a good physical recovery. They are consistently underestimated. Rehabilitation, return-to-work planning and psychological support matter as much as the surgery did.</p>\n"
 "<p>Screening of first-degree relatives is considered where two or more are affected, or in polycystic kidney disease.</p>\n"
 "<h2>Call an ambulance if</h2>\n"
 "<ul><li>A headache reaches maximum intensity within seconds to a minute</li>"
 "<li>A severe headache comes with vomiting, neck stiffness, confusion or a seizure</li>"
 "<li>A headache starts during exertion or straining and is unlike any before</li>"
 "<li>You had a sudden severe headache days ago that settled: still get it assessed</li></ul>\n",
 [("What is a thunderclap headache?", "A headache that reaches maximum intensity within seconds to a minute. Time to peak matters more than severity, and it is the feature that prompts urgent investigation."),
  ("Is a normal CT enough to rule it out?", "Only within six hours of onset. After that, sensitivity falls and a lumbar puncture at least 12 hours after onset, looking for xanthochromia, is needed."),
  ("What is a sentinel headache?", "A smaller warning bleed days or weeks before the main event, occurring in up to a fifth of patients and often dismissed as migraine. Recognising it is the best chance to prevent the major bleed."),
  ("Why is nimodipine given?", "It improves neurological outcome after subarachnoid haemorrhage and is given orally for 21 days. It is one of the few drugs with clear benefit in this condition."),
  ("What happens in the second week?", "Delayed cerebral ischaemia associated with vasospasm typically develops between days 4 and 14, causing new deficits, which is why patients stay monitored in hospital."),
  ("Why do survivors feel so unwell months later?", "Fatigue, poor concentration, memory problems and mood change are very common even after a good physical recovery, and are consistently underestimated.")],
 [],
 [SAH],
 [("Tension-type headache", "/tension-headache/"), ("Migraine", "/migraine/"), ("Polycystic kidney disease", "/adpkd/")],
 groups=["Brain and nerves"],
 blurb="Maximal within seconds, not minutes: CT within six hours, and after that a lumbar puncture.",
 search="subarachnoid haemorrhage thunderclap headache berry aneurysm xanthochromia lumbar puncture CT six hours nimodipine vasospasm delayed cerebral ischaemia sentinel bleed")

fact("ankylosing-spondylitis", "Ankylosing Spondylitis: Back Pain That Improves With Exercise",
 "Axial spondyloarthritis explained: inflammatory back pain in young adults that is worse with rest and better with movement, the years-long diagnostic delay, and the treatments that changed it.",
 "Ankylosing spondylitis", "Ankylosing spondylitis",
 "Inflammatory arthritis of the spine and sacroiliac joints, starting in young adulthood. The defining feature is a back pain that behaves backwards: worse with rest, worse at night, better with movement. It takes an average of several years to diagnose, largely because that pattern is not asked about.",
 "<h2>Inflammatory back pain</h2>\n"
 "<p>Five features, and most people with the condition have at least four:</p>\n"
 "<ul><li><b>Onset before the age of 45,</b> usually in the twenties</li>"
 "<li><b>Insidious onset</b> over months rather than a sudden injury</li>"
 "<li><b>Improvement with exercise,</b> not with rest</li>"
 "<li><b>No improvement with rest</b></li>"
 "<li><b>Night pain</b> that wakes the person in the second half of the night, often forcing them to get up and move around</li></ul>\n"
 "<p>Morning stiffness lasting more than 30 minutes, and often hours, is the other hallmark. Mechanical back pain does the opposite in every respect, which is why these questions are worth asking directly.</p>\n"
 "<h2>Beyond the spine</h2>\n"
 "<ul><li><b>Buttock pain,</b> alternating from side to side, from sacroiliitis</li>"
 "<li><b>Enthesitis:</b> inflammation where tendons insert into bone, especially the Achilles tendon and plantar fascia</li>"
 "<li><b>Dactylitis:</b> a whole finger or toe swollen like a sausage</li>"
 "<li><b>Peripheral arthritis,</b> usually asymmetrical and in the lower limbs</li>"
 "<li><b>Acute anterior uveitis</b> in up to 40 per cent: a painful red eye with blurred vision and light sensitivity, which is a same-day ophthalmology problem and is often the first manifestation</li>"
 "<li><b>Psoriasis and inflammatory bowel disease,</b> which share the same disease family</li>"
 "<li><b>Fatigue,</b> which patients often rank as the worst symptom</li></ul>\n"
 "<h2>Diagnosis</h2>\n"
 "<ul><li><b>There is no single test.</b> Diagnosis rests on the clinical pattern supported by imaging and blood tests.</li>"
 "<li><b>MRI of the sacroiliac joints,</b> which shows bone marrow oedema before any X-ray change. The term <b>non-radiographic axial spondyloarthritis</b> covers people with the disease and a normal X-ray, who were previously told they had nothing.</li>"
 "<li><b>X-ray</b> changes of sacroiliitis take years to appear, which is a major reason for diagnostic delay, particularly in women</li>"
 "<li><b>HLA-B27,</b> positive in around 80 to 90 per cent of those with ankylosing spondylitis, but also in up to 8 per cent of the general population. It supports the diagnosis and does not make it.</li>"
 "<li><b>CRP and ESR,</b> raised in only about half</li></ul>\n"
 "<p>Women are diagnosed later and more often have peripheral and non-radiographic disease, which has historically led to it being considered a male condition. It is not.</p>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Exercise is the foundation,</b> not an adjunct: daily stretching, posture and mobility work, with supervised physiotherapy and hydrotherapy. It is the one intervention that affects long-term function.</li>"
 "<li><b>Non-steroidal anti-inflammatories,</b> first line and often strikingly effective, sometimes used continuously</li>"
 "<li><b>Biologics</b> where NSAIDs are insufficient: TNF inhibitors or IL-17 inhibitors, which have transformed outcomes. JAK inhibitors are a further option.</li>"
 "<li><b>Conventional DMARDs such as methotrexate do not work for axial disease,</b> though they may help peripheral arthritis</li>"
 "<li><b>Stop smoking,</b> which worsens disease activity, spinal damage and treatment response</li>"
 "<li><b>Monitor</b> for osteoporosis and vertebral fracture, which occur even in a fused and apparently rigid spine, and for cardiovascular risk</li>"
 "<li><b>Tell any anaesthetist</b> about neck involvement, as intubation can be difficult</li></ul>\n"
 "<h2>See a doctor if</h2>\n"
 "<ul><li>You are under 45 with back pain lasting more than three months that is better with movement and worse with rest</li>"
 "<li>You wake in the second half of the night with back pain and have to get up</li>"
 "<li>Morning stiffness lasts more than 30 minutes</li>"
 "<li>You get a painful red eye, which needs same-day assessment</li></ul>\n",
 [("What is ankylosing spondylitis?", "Inflammatory arthritis of the spine and sacroiliac joints, now described within axial spondyloarthritis. It starts in young adulthood and causes back pain that improves with movement."),
  ("How is inflammatory back pain different?", "It starts before 45, comes on gradually, is worse with rest and at night, better with exercise, and comes with morning stiffness lasting more than 30 minutes."),
  ("Why does diagnosis take so long?", "Because X-ray changes take years to appear and the pattern of pain is not routinely asked about. MRI shows the inflammation far earlier."),
  ("Does a positive HLA-B27 mean I have it?", "No. It is positive in up to 8 per cent of the general population. It supports the diagnosis in the right clinical picture but does not make it."),
  ("Do women get it?", "Yes. Women are diagnosed later and more often have peripheral and non-radiographic disease, which led to it being wrongly considered a male condition."),
  ("What is the most important treatment?", "Exercise. Daily stretching, posture and mobility work, with physiotherapy, is the intervention that most affects long-term function, alongside anti-inflammatories and biologics.")],
 [],
 [AXS],
 [("Back pain", "/back-pain/"), ("Psoriasis", "/psoriasis/"), ("Inflammatory bowel disease", "/inflammatory-bowel-disease/")],
 groups=["Bones and joints"],
 blurb="Back pain under 45 that wakes you at 4am and eases once you move: ask the five questions.",
 search="ankylosing spondylitis axial spondyloarthritis inflammatory back pain HLA-B27 sacroiliitis MRI non-radiographic enthesitis uveitis TNF inhibitor IL-17 exercise")

fact("alport-syndrome", "Alport Syndrome: Kidneys, Ears and Eyes From One Collagen Fault",
 "Alport syndrome explained: inherited type IV collagen faults causing blood in the urine from childhood, progressive kidney failure and hearing loss, and why early ACE inhibitors matter.",
 "Alport syndrome", "Alport syndrome",
 "An inherited fault in type IV collagen, a protein that forms the filtering membrane of the kidney and also sits in the inner ear and the eye. Persistent blood in the urine from childhood is the earliest sign, and without treatment it progresses to kidney failure, often before middle age.",
 "<h2>The collagen</h2>\n"
 "<p>Type IV collagen forms a mesh in basement membranes. In the glomerulus, three chains, alpha-3, alpha-4 and alpha-5, assemble into the mature filtering membrane. A fault in any of them prevents that assembly, leaving a thin, irregular membrane that leaks blood and, over years, progressively fails.</p>\n"
 "<ul><li><b>X-linked</b> (COL4A5), around 80 per cent. Males are severely affected. Females, once dismissed as carriers, are now recognised as having a real disease with a lifetime risk of kidney failure, and the old term benign familial haematuria has been retired for them.</li>"
 "<li><b>Autosomal recessive</b> (COL4A3 or COL4A4), severe in both sexes</li>"
 "<li><b>Autosomal dominant</b> (heterozygous COL4A3 or COL4A4), milder and far more common than previously realised, and a significant cause of adult chronic kidney disease</li></ul>\n"
 "<h2>What it causes</h2>\n"
 "<ul><li><b>Kidneys:</b> persistent microscopic haematuria from early childhood, often with visible haematuria during intercurrent infections. Proteinuria develops later and marks the start of progression, followed by hypertension and declining kidney function.</li>"
 "<li><b>Ears:</b> bilateral sensorineural hearing loss, beginning in the high frequencies in late childhood or adolescence. It is never congenital, and its appearance supports the diagnosis.</li>"
 "<li><b>Eyes:</b> <b>anterior lenticonus</b>, a conical bulging of the lens that is essentially pathognomonic, plus dot-and-fleck retinopathy and, less often, corneal erosions</li>"
 "<li><b>Aortic aneurysm and leiomyomatosis</b> in rare contiguous gene deletions</li></ul>\n"
 "<h2>Diagnosis</h2>\n"
 "<ul><li><b>Genetic testing</b> is now first line and has replaced biopsy in most cases. It also establishes the inheritance pattern, which determines who else in the family needs testing.</li>"
 "<li><b>Urinalysis</b> for haematuria and quantified proteinuria</li>"
 "<li><b>Audiometry</b> and <b>ophthalmology review</b></li>"
 "<li><b>Kidney biopsy</b> where genetics is unavailable or inconclusive, with electron microscopy showing the characteristic thin and then lamellated, basket-weave basement membrane</li>"
 "<li><b>Family screening:</b> any relative with persistent haematuria should be assessed. Persistent haematuria in a child is never dismissed as nothing.</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<p>The central message of current guidelines is that treatment should start <b>early</b>, before kidney function declines.</p>\n"
 "<ul><li><b>ACE inhibitors or angiotensin receptor blockers,</b> started as soon as proteinuria appears and, in high-risk genotypes, even earlier. Delaying kidney failure by years, and in some cases decades, is achievable.</li>"
 "<li><b>SGLT2 inhibitors,</b> increasingly used as additional kidney protection</li>"
 "<li><b>Blood pressure control, salt restriction and avoidance of nephrotoxic drugs</b></li>"
 "<li><b>Hearing aids</b> and regular audiometry; hearing loss does not reverse with kidney treatment</li>"
 "<li><b>Dialysis and transplantation</b> when needed, with good transplant outcomes. A very small number develop anti-GBM disease in the graft, because the new kidney's collagen is recognised as foreign.</li>"
 "<li><b>Avoid using affected relatives as living donors,</b> which requires the family's genetic status to be known</li>"
 "<li><b>Genetic counselling,</b> including for women with X-linked disease, who need monitoring rather than reassurance</li></ul>\n",
 [("What is Alport syndrome?", "An inherited fault in type IV collagen, which forms the kidney's filtering membrane and is also found in the inner ear and eye, causing blood in the urine, progressive kidney failure and hearing loss."),
  ("What is the earliest sign?", "Persistent microscopic blood in the urine from early childhood, sometimes with visible blood during infections. It should never be dismissed as nothing."),
  ("Are female carriers affected?", "Yes. Women with X-linked Alport syndrome have a real disease with a lifetime risk of kidney failure, and the term benign familial haematuria has been retired for them."),
  ("What are the eye findings?", "Anterior lenticonus, a conical bulging of the lens, is essentially diagnostic. Dot-and-fleck retinopathy is also common."),
  ("How is it treated?", "With ACE inhibitors or angiotensin receptor blockers started early, often before kidney function declines, which can delay kidney failure by years. SGLT2 inhibitors are increasingly added."),
  ("Is the hearing loss reversible?", "No. It is sensorineural, begins in the high frequencies in late childhood or adolescence, and needs hearing aids and regular audiometry.")],
 [],
 [ALP],
 [("Chronic kidney disease", "/chronic-kidney-disease/"), ("Polycystic kidney disease", "/adpkd/"), ("Tinnitus", "/tinnitus/")],
 groups=["Kidneys and bladder", "Ears and nose"],
 blurb="Blood in a child's urine that nobody should shrug at: collagen, kidneys, ears and a lens that bulges.",
 search="Alport syndrome COL4A5 COL4A3 COL4A4 type IV collagen haematuria sensorineural hearing loss anterior lenticonus basket weave basement membrane ACE inhibitor")

fact("temporal-lobe-epilepsy", "Temporal Lobe Epilepsy: Seizures That Start as a Feeling",
 "Temporal lobe epilepsy explained: a rising sensation in the stomach, déjà vu and lip-smacking automatisms, hippocampal sclerosis, and why surgery is underused.",
 "Temporal lobe epilepsy", "Temporal lobe epilepsy",
 "The commonest form of focal epilepsy in adults. Seizures often begin with a distinctive aura, a rising feeling in the stomach, an intense sense of familiarity or dread, and then progress to a blank stare with repetitive movements. People are frequently told it is anxiety, reflux or dissociation for years.",
 "<h2>What a seizure looks like</h2>\n"
 "<ul><li><b>Aura</b>, which is itself a focal aware seizure:<ul>"
 "<li>A rising epigastric sensation, like being in a lift: the commonest</li>"
 "<li>Intense déjà vu, or jamais vu, a sense that familiar surroundings are strange</li>"
 "<li>Sudden fear or dread, which is why it is mistaken for panic</li>"
 "<li>An unpleasant smell or taste</li>"
 "<li>A dreamy state or feeling detached</li></ul></li>"
 "<li><b>Then impaired awareness:</b> a blank stare, unresponsiveness, lasting one to two minutes</li>"
 "<li><b>Automatisms:</b> lip-smacking, chewing, swallowing, fumbling with the hands, picking at clothing. One hand may fumble while the other is held stiffly, which lateralises the seizure.</li>"
 "<li><b>Post-ictal confusion</b> for minutes to half an hour, and difficulty finding words if the dominant temporal lobe is involved. This slow recovery is a key distinction from absence seizures, which stop abruptly.</li>"
 "<li><b>Progression to a tonic-clonic seizure</b> in some</li></ul>\n"
 "<h2>Causes</h2>\n"
 "<ul><li><b>Hippocampal sclerosis,</b> scarring and shrinkage of the hippocampus, the single commonest cause, often with a history of prolonged febrile seizures in early childhood</li>"
 "<li><b>Focal cortical dysplasia</b> and other developmental malformations</li>"
 "<li><b>Low-grade tumours</b> such as ganglioglioma and DNET</li>"
 "<li><b>Cavernous malformations and vascular lesions</b></li>"
 "<li><b>Previous encephalitis, head injury or neurosurgery</b></li>"
 "<li><b>Autoimmune encephalitis,</b> an important and treatable cause of new temporal lobe seizures with memory and psychiatric change in adults</li></ul>\n"
 "<h2>Diagnosis</h2>\n"
 "<ul><li><b>A careful account from a witness,</b> which carries more weight than any test</li>"
 "<li><b>EEG,</b> often with sleep deprivation and prolonged or ambulatory recording. A normal routine EEG does not exclude epilepsy.</li>"
 "<li><b>MRI with an epilepsy protocol,</b> including thin coronal sequences through the hippocampi. A standard brain MRI frequently misses hippocampal sclerosis, which is a common reason people are told their scan is normal.</li>"
 "<li><b>Neuropsychological assessment,</b> which often shows verbal memory difficulty with dominant-sided disease</li>"
 "<li><b>Video-EEG monitoring</b> where the diagnosis is uncertain or surgery is being considered</li>"
 "<li><b>Autoimmune and paraneoplastic antibodies</b> in adult-onset cases with rapid memory change</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Antiseizure medication</b> first: lamotrigine, levetiracetam, carbamazepine or lacosamide among others. Around two-thirds become seizure free.</li>"
 "<li><b>Drug-resistant epilepsy</b> is defined as failure of two appropriate, adequately trialled medications. At that point the chance that a third drug will produce seizure freedom is low, and referral to a specialist epilepsy centre is indicated.</li>"
 "<li><b>Surgery.</b> Anterior temporal lobectomy or selective amygdalohippocampectomy renders a majority of appropriately selected patients seizure free, far outperforming further medication trials. It remains substantially underused, with average delays of two decades between seizure onset and surgery.</li>"
 "<li><b>Memory risk</b> is weighed carefully for dominant-side surgery, and outcomes are also studied in patients without hippocampal sclerosis, where results are more variable</li>"
 "<li><b>Laser interstitial thermal therapy</b> as a less invasive alternative in some centres</li>"
 "<li><b>Neurostimulation</b> where resection is not suitable</li>"
 "<li><b>Address the rest:</b> depression and anxiety are common and under-treated, driving licensing rules apply, and sudden unexpected death in epilepsy risk is reduced by achieving seizure control</li></ul>\n",
 [("What does a temporal lobe seizure feel like?", "It often starts with a rising feeling in the stomach, intense déjà vu, sudden fear or an odd smell, then a blank stare with lip-smacking or fumbling, followed by confusion."),
  ("Why is it mistaken for anxiety?", "Because the aura can be a sudden sense of fear or detachment lasting seconds, which resembles a panic attack. The repetitive movements and post-seizure confusion are the clues."),
  ("What is hippocampal sclerosis?", "Scarring and shrinkage of the hippocampus, the commonest cause of temporal lobe epilepsy, often associated with prolonged febrile seizures in early childhood."),
  ("My MRI was normal, so is it epilepsy?", "Possibly. A standard brain MRI frequently misses hippocampal sclerosis. An epilepsy protocol MRI with thin slices through the hippocampi is needed."),
  ("When should surgery be considered?", "After two appropriate medications have failed. Surgery renders a majority of selected patients seizure free and is substantially underused, with delays often of two decades."),
  ("Can it start in adulthood?", "Yes, and new temporal lobe seizures with memory or psychiatric change in an adult should prompt testing for autoimmune encephalitis, which is treatable.")],
 [],
 [TLE],
 [("Juvenile myoclonic epilepsy", "/juvenile-myoclonic-epilepsy/"), ("Vasovagal syncope", "/vasovagal-syncope/"), ("Migraine", "/migraine/")],
 groups=["Brain and nerves"],
 blurb="A rising feeling in the stomach and intense déjà vu, then a blank stare: not anxiety, and often operable.",
 search="temporal lobe epilepsy aura epigastric rising deja vu automatisms lip smacking hippocampal sclerosis epilepsy protocol MRI drug resistant anterior temporal lobectomy video EEG")

fact("primary-biliary-cholangitis", "Primary Biliary Cholangitis: Itch and Fatigue With an Abnormal Liver Test",
 "Primary biliary cholangitis explained: an autoimmune attack on small bile ducts causing itch and fatigue, the antimitochondrial antibody, and the treatments beyond ursodeoxycholic acid.",
 "Primary biliary cholangitis", "Primary biliary cholangitis",
 "An autoimmune disease in which the small bile ducts inside the liver are slowly destroyed. Most people are found through a raised alkaline phosphatase on a routine blood test. The symptoms that matter to patients, itch and fatigue, correlate poorly with how advanced the liver disease is.",
 "<h2>Who and what</h2>\n"
 "<ul><li>Around 9 in 10 patients are women, typically diagnosed between 40 and 60</li>"
 "<li>Associated with other autoimmune conditions, especially Sjogren's syndrome, thyroid disease, coeliac disease and scleroderma</li>"
 "<li>The old name, primary biliary cirrhosis, was changed because most patients never develop cirrhosis. The name change was driven by patients and is a genuine improvement.</li></ul>\n"
 "<h2>Symptoms</h2>\n"
 "<ul><li><b>Fatigue</b> in around half, often disabling, and not related to the stage of liver disease or to treatment response</li>"
 "<li><b>Itch,</b> typically worse at night and on the palms and soles, and disproportionate to the appearance of the skin. It can be severe enough to dominate a person's life and is often undertreated.</li>"
 "<li><b>Dry eyes and mouth</b></li>"
 "<li><b>Right upper abdominal discomfort</b></li>"
 "<li><b>Later:</b> jaundice, xanthelasma, osteoporosis, fat-soluble vitamin deficiency, and the complications of cirrhosis including varices</li>"
 "<li><b>Many are asymptomatic</b> at diagnosis</li></ul>\n"
 "<h2>Diagnosis</h2>\n"
 "<p>Two of the following three are sufficient, and biopsy is usually unnecessary:</p>\n"
 "<ul><li><b>Raised alkaline phosphatase</b> of liver origin, confirmed with GGT</li>"
 "<li><b>Antimitochondrial antibody</b> at a significant titre, present in around 95 per cent and highly specific</li>"
 "<li><b>Compatible histology</b> on biopsy, showing non-suppurative destructive cholangitis</li></ul>\n"
 "<p>Where the antibody is negative, PBC-specific antinuclear antibodies (anti-sp100, anti-gp210) help. Ultrasound is done to exclude biliary obstruction. Overlap with autoimmune hepatitis is recognised and changes treatment.</p>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Ursodeoxycholic acid</b> for everyone, lifelong, which improves liver biochemistry, delays progression and improves transplant-free survival. It does not improve fatigue or itch.</li>"
 "<li><b>Assess the response at 12 months</b> using established criteria. Around 30 to 40 per cent respond inadequately and need more.</li>"
 "<li><b>Second line:</b> obeticholic acid, or fibrates such as bezafibrate, which have shown benefit in inadequate responders. Newer PPAR agonists have since been developed.</li>"
 "<li><b>Itch:</b> cholestyramine first, then rifampicin, naltrexone or sertraline. This is worth pursuing properly rather than accepting as inevitable.</li>"
 "<li><b>Fatigue:</b> no effective drug, but screen for and treat the treatable contributors, including thyroid disease, anaemia, depression and sleep disturbance</li>"
 "<li><b>Bone density monitoring and treatment,</b> fat-soluble vitamin replacement, and lipid review, noting that the raised cholesterol here does not carry the usual cardiovascular risk</li>"
 "<li><b>Surveillance</b> for varices and, in cirrhosis, six-monthly liver cancer screening</li>"
 "<li><b>Transplantation</b> for decompensated disease or intractable itch, with excellent outcomes though the disease can recur in the graft</li></ul>\n"
 "<h2>See a doctor if</h2>\n"
 "<ul><li>You have persistent itch without a rash, particularly at night</li>"
 "<li>A blood test shows a raised alkaline phosphatase that has not been explained</li>"
 "<li>You have unexplained fatigue with another autoimmune condition</li>"
 "<li>You become jaundiced, or your urine darkens and stools pale</li></ul>\n",
 [("What is primary biliary cholangitis?", "An autoimmune disease in which the small bile ducts inside the liver are slowly destroyed, usually found through a raised alkaline phosphatase on a blood test."),
  ("Why was the name changed from cirrhosis?", "Because most people never develop cirrhosis, and the old name was both inaccurate and distressing. The change was driven by patients."),
  ("How is it diagnosed?", "By two of: a raised alkaline phosphatase of liver origin, a positive antimitochondrial antibody, and compatible liver biopsy. Biopsy is usually unnecessary."),
  ("What treats the itch?", "Cholestyramine first, then rifampicin, naltrexone or sertraline. Ursodeoxycholic acid does not help the itch, and the itch is often undertreated."),
  ("Does ursodeoxycholic acid work?", "Yes, for the liver. It improves biochemistry, delays progression and improves transplant-free survival, but does not improve fatigue or itch. Response is assessed at 12 months."),
  ("What if the response is inadequate?", "Around 30 to 40 per cent respond inadequately and are offered second-line treatment such as obeticholic acid or a fibrate.")],
 [],
 [PBC],
 [("Fatty liver", "/fatty-liver/"), ("Sjogren's syndrome", "/sjogrens-syndrome/"), ("High ALT", "/blood-tests/high-alt/")],
 groups=["Gut", "Other"],
 blurb="Itch at night and an unexplained alkaline phosphatase: the antibody usually settles it without a biopsy.",
 search="primary biliary cholangitis PBC antimitochondrial antibody alkaline phosphatase pruritus fatigue ursodeoxycholic acid obeticholic acid bezafibrate cholestyramine")

fact("bipolar-disorder-mania", "Mania in Bipolar Disorder: When Everything Speeds Up",
 "Mania explained: elevated or irritable mood with reduced need for sleep, racing thoughts and risk-taking, why antidepressants alone can make it worse, and what treatment looks like.",
 "Bipolar disorder (mania)", "Mania in bipolar disorder",
 "A period of abnormally elevated or irritable mood with a marked increase in energy and activity, lasting at least a week. Judgement, sleep and insight all go at once, which is what makes it dangerous. It is also treatable, and recognising it changes the whole approach to someone's depression.",
 "<h2>What mania looks like</h2>\n"
 "<ul><li><b>Elevated, expansive or irritable mood.</b> Irritable mania is common and is frequently missed because people expect euphoria.</li>"
 "<li><b>Markedly increased energy and activity,</b> which is now central to the definition rather than an extra</li>"
 "<li><b>Reduced need for sleep:</b> three hours and feeling refreshed, as opposed to insomnia with exhaustion. This distinction is one of the most useful questions to ask.</li>"
 "<li><b>Rapid, pressured speech</b> that is difficult to interrupt</li>"
 "<li><b>Racing thoughts and flight of ideas</b></li>"
 "<li><b>Grandiosity,</b> which may become delusional</li>"
 "<li><b>Distractibility</b> and starting many things without finishing them</li>"
 "<li><b>Risk-taking:</b> spending, driving, sexual behaviour, business decisions, which is where lasting damage is done</li>"
 "<li><b>Psychosis</b> in a substantial proportion, with delusions or hallucinations</li>"
 "<li><b>Loss of insight,</b> which is the rule rather than the exception and makes voluntary treatment difficult</li></ul>\n"
 "<p><b>Hypomania</b> is the same picture, milder, lasting at least four days, without psychosis and without marked impairment. Bipolar I requires a manic episode; bipolar II requires hypomania plus major depression.</p>\n"
 "<h2>Why it matters for depression</h2>\n"
 "<p>Most people with bipolar disorder present when depressed, and bipolar depression looks much like unipolar depression. The consequences of missing it are real:</p>\n"
 "<ul><li><b>Antidepressants given alone</b> can precipitate mania or a mixed state, or accelerate cycling</li>"
 "<li><b>Average delay to diagnosis</b> is years, often many</li>"
 "<li><b>Asking about past highs</b> is therefore part of assessing any depression: periods of needing little sleep and feeling unusually energetic, productive or confident, noticed by others</li>"
 "<li><b>Clues</b> favouring bipolar depression include onset in the teens or early twenties, recurrent episodes, psychomotor slowing with increased sleep and appetite, psychotic features, a family history, and previous antidepressant-induced agitation</li></ul>\n"
 "<h2>Other causes to exclude</h2>\n"
 "<p>Mania is not always bipolar disorder. Consider substances (stimulants, cocaine), corticosteroids, thyrotoxicosis, delirium, frontal lobe disease, and post-partum onset, which is a psychiatric emergency.</p>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Acute mania:</b> stop any antidepressant, and start lithium, valproate, or an atypical antipsychotic such as quetiapine, olanzapine, risperidone, aripiprazole or asenapine. Combining lithium or valproate with an antipsychotic is more effective than either alone in severe mania.</li>"
 "<li><b>Benzodiazepines</b> short term for agitation and to restore sleep, which is itself therapeutic</li>"
 "<li><b>Electroconvulsive therapy</b> for severe, treatment-resistant or life-threatening mania, and in pregnancy</li>"
 "<li><b>Admission,</b> sometimes involuntary, where there is risk to the person or others or a complete loss of insight</li>"
 "<li><b>Maintenance:</b> lithium remains the best-evidenced option, with the strongest evidence for reducing suicide, requiring monitoring of levels, kidney, thyroid and calcium. Valproate is avoided in anyone who could become pregnant. Lamotrigine protects mainly against depression.</li>"
 "<li><b>Psychoeducation, routine and sleep,</b> which matter as much as medication: regular sleep-wake times, recognising early warning signs, a written plan agreed while well, and involving a trusted person</li>"
 "<li><b>Practical protection</b> during episodes, including arrangements about money and credit, agreed in advance</li></ul>\n"
 "<h2>Seek help urgently if someone</h2>\n"
 "<ul><li>Has not slept for days and does not feel tired</li>"
 "<li>Is making decisions wildly out of character, especially with money or driving</li>"
 "<li>Believes things that are not true, or is hearing voices</li>"
 "<li>Is at risk of harming themselves or others</li></ul>\n"
 "<p>In Australia, Lifeline is on 13 11 14 and the Suicide Call Back Service on 1300 659 467. In an emergency, call 000.</p>\n",
 [("What is mania?", "A period of at least a week of abnormally elevated or irritable mood with markedly increased energy and activity, reduced need for sleep, racing thoughts, grandiosity and risk-taking."),
  ("How is reduced need for sleep different from insomnia?", "In mania a person sleeps three hours and feels refreshed and energetic. In insomnia they cannot sleep and feel exhausted. It is one of the most useful questions to ask."),
  ("Why do antidepressants matter?", "Given alone in bipolar disorder they can precipitate mania or a mixed state. This is why past highs are asked about when assessing any depression."),
  ("What is the difference between mania and hypomania?", "Hypomania is milder, lasts at least four days, has no psychosis and does not cause marked impairment. Bipolar I involves mania, bipolar II hypomania plus depression."),
  ("How is acute mania treated?", "By stopping any antidepressant and starting lithium, valproate or an atypical antipsychotic, often in combination for severe episodes, with short-term benzodiazepines to restore sleep."),
  ("What keeps someone well afterwards?", "Maintenance medication, most often lithium, together with regular sleep, psychoeducation, recognising early warning signs and a plan agreed while well.")],
 [],
 [BIP],
 [("Depression", "/depression/"), ("Lithium toxicity", "/lithium-toxicity/"), ("Sleep", "/sleep/")],
 groups=["Brain and nerves", "Other"],
 blurb="Three hours' sleep and feeling great: the question that separates mania from insomnia.",
 search="mania bipolar disorder hypomania reduced need for sleep pressured speech grandiosity lithium valproate quetiapine antidepressant induced mania CANMAT psychoeducation")
