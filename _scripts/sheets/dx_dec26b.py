# Dxtective answers without fact sheets, batch B (11 Dec 2026).
# Run: python3 _scripts/gen_sheets.py _scripts/sheets/dx_dec26b.py
EAI = ("Poddighe D et al. Paediatric erythema ab igne: clinical aspects and diagnostic issues. Eur J Pediatr 2023;182:4807-32", "https://doi.org/10.1007/s00431-023-05155-1")
PHPT = ("Jawaid I, Rajesh S. Hyperparathyroidism (primary): NICE guideline. Br J Gen Pract 2020;70:362-3", "https://doi.org/10.3399/bjgp20X710717")
GCA = ("Pepper K. Giant cell arteritis. Postgrad Med 2023;135(sup1):22-32", "https://doi.org/10.1080/00325481.2023.2190288")
SPL = ("Choi JH et al. Management of lumbar spondylolysis in the adolescent athlete: a review of over 200 cases. Spine J 2022;22:1628-33", "https://doi.org/10.1016/j.spinee.2022.04.011")
CAD = ("Salehi Omran S. Cervical artery dissection. Continuum (Minneap Minn) 2023;29:540-65", "https://doi.org/10.1212/CON.0000000000001233")
ERG = ("Srisuma S, Lavonas EJ, Wananukul W. Ergotism and factitious hypotension from ergotamine with CYP3A4 inhibitors. Clin Toxicol 2014;52:674-7", "https://doi.org/10.3109/15563650.2014.933230")
FAB = ("Pieroni M et al. Cardiac involvement in Fabry disease. J Am Coll Cardiol 2021;77:922-36", "https://doi.org/10.1016/j.jacc.2020.12.024")
RRV = ("Liu X, Tharmarajah K, Taylor A. Ross River virus disease: clinical presentation, pathogenesis and therapeutic strategies. Microbes Infect 2017;19:496-504", "https://doi.org/10.1016/j.micinf.2017.07.001")

fact("erythema-ab-igne", "Erythema Ab Igne: The Rash From Heat, Not Burns",
 "Erythema ab igne: a net-like brown and red pattern on skin from repeated low-level heat, from heat packs, car heaters, fires and laptops. Harmless-looking, but a marker of hidden pain and very rarely of skin cancer.",
 "Erythema ab igne", "Erythema ab igne",
 "A lacy, net-like pattern of brown and red on the skin, caused by heat that is warm enough to damage but never hot enough to burn. Latin for ‘redness from fire’. The rash is the easy part: the question it raises is why someone has been pressing heat against that spot for weeks.",
 "<h2>What it looks like</h2>\n"
 "<p>A reticulated, or net-like, pattern that follows the mesh of small blood vessels in the skin. Early on it is pink and blanches when pressed. With repeated exposure it becomes fixed brown pigmentation, sometimes with fine scale, small dilated vessels and a slight burning or itch. It sits exactly where the heat sat, so the shape is a clue: a rectangle across the lower back, a band on the shins, a patch on one thigh.</p>\n"
 "<h2>Where the heat comes from</h2>\n"
 "<ul><li><b>Heat packs and wheat bags</b> held against back, abdominal or period pain, often nightly for weeks</li>"
 "<li><b>Hot water bottles and electric blankets</b></li>"
 "<li><b>Open fires, wood heaters and column heaters</b>, classically across the shins of people who sit close in winter</li>"
 "<li><b>Car seat heaters and dashboard vents</b></li>"
 "<li><b>Laptops</b> resting on thighs, the version that has become common in teenagers</li>"
 "<li><b>Occupational heat:</b> bakers, foundry and kitchen workers, historically the main cause</li></ul>\n"
 "<h2>Why it happens</h2>\n"
 "<p>Skin tolerates heat between about 43 and 47 degrees without blistering, but repeated exposure at that level damages the superficial blood vessels and the elastic fibres around them, and triggers pigment production. The vessels dilate permanently, which is what produces the net. It is a cumulative injury, not a single burn.</p>\n"
 "<h2>The part worth knowing</h2>\n"
 "<p>The rash is a sign that someone has been self-treating pain for a long time, and the pain is usually the thing that needs attention: chronic back pain, endometriosis, pancreatic or other abdominal pain. Anyone with erythema ab igne over the abdomen deserves a proper look at why.</p>\n"
 "<p>Very rarely, long-standing patches develop squamous cell carcinoma or Merkel cell carcinoma within them, usually after decades of exposure. A thickened, ulcerated or growing area inside an old patch should be examined.</p>\n"
 "<h2>What it is not</h2>\n"
 "<ul><li><b>Not livedo reticularis.</b> Livedo is bluish, blanches more readily, is usually symmetrical on both legs and is driven by cold or by a vascular condition, not by a local heat source.</li>"
 "<li><b>Not vasculitis.</b> There is no purpura, no palpable lumpiness and no systemic illness. Children with it are sometimes sent for a full immunology panel that was never needed.</li>"
 "<li><b>Not a burn.</b> No blistering, and the onset is over weeks.</li>"
 "<li><b>Not cellulitis.</b> It is not hot, tender, spreading or febrile.</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<p>Stop the heat. Early redness fades over weeks to months. Established brown pigmentation often fades slowly and sometimes not completely. There is no reliable treatment to speed it up, so the useful work is finding a better way to manage the underlying pain and watching old patches for change.</p>\n",
 [("What is erythema ab igne?", "A net-like brown and red skin pattern caused by repeated exposure to heat that is not hot enough to burn, such as a heat pack, car seat heater, open fire or laptop."),
  ("Is erythema ab igne dangerous?", "The rash itself is harmless. It matters because it shows someone has been using heat on pain for a long time, and because very long-standing patches can rarely develop skin cancer within them."),
  ("Does erythema ab igne go away?", "Early redness usually fades over weeks to months once the heat stops. Established brown pigmentation fades slowly and may not clear completely."),
  ("How is it different from livedo reticularis?", "Livedo is bluish, symmetrical, usually on both legs and triggered by cold or a vascular condition. Erythema ab igne is brown and red, sits exactly where the heat source was, and often has the heat source’s shape."),
  ("Can a laptop cause erythema ab igne?", "Yes. A laptop resting on the thighs for long periods produces the classic pattern, and it is now one of the commonest causes in teenagers and young adults.")],
 [],
 [EAI],
 [("Chronic pain", "/chronic-pain/"), ("Burns and scalds", "/burns-and-scalds/"), ("Endometriosis", "/endometriosis/")],
 groups=["Skin"],
 blurb="A net-like brown rash from repeated low-level heat: harmless in itself, but a marker of pain someone has been treating alone.",
 search="erythema ab igne heat rash reticulated hyperpigmentation heat pack wheat bag laptop toasted skin syndrome fire shins")

fact("primary-hyperparathyroidism", "Primary Hyperparathyroidism: High Calcium and What It Does",
 "Primary hyperparathyroidism explained: a parathyroid adenoma driving calcium up, the bones, stones, abdominal groans and psychic moans, who needs surgery, and why most cases are now found on a blood test.",
 "Primary hyperparathyroidism", "Primary hyperparathyroidism",
 "One of the four parathyroid glands starts making parathyroid hormone without being asked, pulling calcium out of the bones and into the blood. It is the commonest cause of a high calcium in someone who is otherwise well, and most cases today are found on a routine blood test rather than from symptoms.",
 "<h2>What the parathyroids do</h2>\n"
 "<p>Four glands the size of grains of rice sit behind the thyroid. They sense blood calcium and release parathyroid hormone (PTH) when it drops, which pulls calcium from bone, holds on to it in the kidney and activates vitamin D to absorb more from the gut. In primary hyperparathyroidism one gland stops listening to the feedback. In about 85 out of 100 cases it is a single benign adenoma; the rest are multi-gland enlargement, and parathyroid cancer is very rare.</p>\n"
 "<h2>Symptoms</h2>\n"
 "<p>The old mnemonic is bones, stones, abdominal groans and psychic moans. Most people now have none of that, but the ones who do report:</p>\n"
 "<ul><li><b>Bones:</b> aches, fractures from little force, thinning on a bone density scan, particularly at the forearm</li>"
 "<li><b>Stones:</b> kidney stones, passing a lot of urine, thirst</li>"
 "<li><b>Abdominal:</b> constipation, nausea, reflux, pancreatitis</li>"
 "<li><b>Mood and thinking:</b> low mood, irritability, poor concentration, fatigue that people often put down to age</li></ul>\n"
 "<h2>How it is diagnosed</h2>\n"
 "<ul><li><b>A raised calcium with a raised or inappropriately normal PTH.</b> That combination is the diagnosis. A high calcium with a suppressed PTH points elsewhere, most often to cancer.</li>"
 "<li><b>Albumin-adjusted or ionised calcium,</b> because about half of blood calcium is bound to protein</li>"
 "<li><b>Vitamin D, kidney function and 24-hour urine calcium,</b> to exclude the mimics</li>"
 "<li><b>Bone density scan and kidney imaging,</b> which often reveal silent damage and change the decision about surgery</li>"
 "<li><b>Localisation scans</b> (ultrasound, sestamibi, 4D CT) only once surgery is planned, to find the culprit gland</li></ul>\n"
 "<h2>The mimic worth knowing</h2>\n"
 "<p><b>Familial hypocalciuric hypercalcaemia</b> produces an almost identical blood picture but is a harmless inherited variant of the calcium sensor, and surgery does not help it. It is separated out by a low urine calcium excretion. Lithium and thiazide diuretics also raise calcium and PTH, and are worth reviewing before anyone operates.</p>\n"
 "<h2>Treatment</h2>\n"
 "<p><b>Surgery</b> to remove the overactive gland is the only cure, and it is usually a day procedure with a success rate above 95 per cent in experienced hands. It is recommended when calcium is well above the upper limit, or when there is osteoporosis, a vertebral fracture, kidney stones, reduced kidney function or high urine calcium, or in people under 50.</p>\n"
 "<p><b>If surgery is not done,</b> calcium and kidney function are monitored, bone density is checked every one to two years, vitamin D is kept replete, fluid intake kept up and thiazides reviewed. Cinacalcet lowers calcium where surgery is not possible, but it does not protect bone. Bisphosphonates or denosumab are used for the bone loss itself.</p>\n",
 [("What is primary hyperparathyroidism?", "A parathyroid gland making too much parathyroid hormone on its own, which raises blood calcium. In most cases it is caused by a single benign adenoma."),
  ("What are the symptoms of high calcium?", "Many people have none. Others get fatigue, low mood, poor concentration, constipation, thirst, passing a lot of urine, bone aches, fractures or kidney stones."),
  ("Do I need surgery for primary hyperparathyroidism?", "Surgery is advised if calcium is well above normal, if there is osteoporosis, a vertebral fracture, kidney stones or reduced kidney function, or if you are under 50. Otherwise monitoring is reasonable."),
  ("Can high calcium be caused by something else?", "Yes. Cancer is the main alternative, and it usually produces a high calcium with a suppressed parathyroid hormone. Lithium, thiazide diuretics and familial hypocalciuric hypercalcaemia are the other common explanations."),
  ("Is parathyroid surgery major surgery?", "Usually not. Removing a single adenoma is commonly a day procedure through a small incision, and cures more than 95 out of 100 people.")],
 [],
 [PHPT],
 [("Osteoporosis", "/osteoporosis/"), ("Kidney stones", "/kidney-stones/"), ("Blood tests", "/blood-tests/")],
 groups=["Hormones", "Blood and nutrition"],
 blurb="A rogue parathyroid gland pushing calcium up: often silent, often found on a routine blood test, and cured by removing one gland.",
 search="primary hyperparathyroidism hypercalcaemia high calcium PTH parathyroid adenoma parathyroidectomy bones stones groans moans")

fact("giant-cell-arteritis", "Giant Cell Arteritis: The Headache That Can Take Your Sight",
 "Giant cell arteritis (temporal arteritis): new headache, scalp tenderness, jaw claudication and sudden vision loss in people over 50. Why steroids start before the biopsy, and how tocilizumab changed treatment.",
 "Giant cell arteritis", "Giant cell arteritis",
 "Inflammation of the medium and large arteries, above all the branches of the carotid that run over the temples. It essentially never occurs under 50. Untreated, it can block the blood supply to the optic nerve and take the sight of one eye within days, which is why treatment starts before the diagnosis is confirmed.",
 "<h2>Symptoms</h2>\n"
 "<ul><li><b>New headache,</b> usually over one or both temples, in someone over 50 who does not normally get headaches</li>"
 "<li><b>Scalp tenderness:</b> it hurts to brush the hair or rest the head on a pillow</li>"
 "<li><b>Jaw claudication:</b> aching in the jaw muscles part-way through chewing that eases with rest. This is the most specific symptom there is.</li>"
 "<li><b>Visual symptoms:</b> transient loss in one eye, double vision, or sudden painless permanent loss</li>"
 "<li><b>Systemic features:</b> fever, weight loss, night sweats, profound fatigue</li>"
 "<li><b>Polymyalgia rheumatica:</b> aching and stiffness of shoulders and hips, present in around half</li>"
 "<li><b>Large vessel disease:</b> arm claudication, unequal pulses or blood pressures, and over years thoracic aortic aneurysm</li></ul>\n"
 "<h2>How it is diagnosed</h2>\n"
 "<ul><li><b>Inflammatory markers:</b> ESR and CRP are usually high, often strikingly so. Normal markers make it unlikely but do not exclude it.</li>"
 "<li><b>Temporal artery ultrasound,</b> looking for a non-compressible halo around the vessel wall. Fast and increasingly the first test.</li>"
 "<li><b>Temporal artery biopsy,</b> still the reference standard. Skip lesions mean a negative biopsy does not settle the question.</li>"
 "<li><b>CT or PET imaging of the aorta</b> where large vessel involvement is suspected.</li></ul>\n"
 "<h2>Why treatment cannot wait</h2>\n"
 "<p>Vision loss from giant cell arteritis is usually permanent, and once one eye has gone the other is at high risk within days. So high-dose glucocorticoids are started on clinical suspicion, the same day, and investigations follow. A biopsy stays informative for one to two weeks after steroids begin, so starting treatment does not forfeit the diagnosis.</p>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Prednisone</b> at high dose, or intravenous methylprednisolone if sight is already affected, then a slow taper over a year or more</li>"
 "<li><b>Tocilizumab,</b> an interleukin-6 blocker, which in randomised trials kept more people in remission on far less steroid. It is now a standard steroid-sparing option.</li>"
 "<li><b>Methotrexate</b> as an alternative steroid-sparing drug</li>"
 "<li><b>Low-dose aspirin</b> is often added, though the evidence is weak</li>"
 "<li><b>Bone and glucose protection:</b> calcium, vitamin D and a bisphosphonate, with blood sugar monitoring, because the steroid course is long</li></ul>\n"
 "<h2>See a doctor urgently if</h2>\n"
 "<ul><li>You are over 50 with a new, persistent headache, especially over the temples</li>"
 "<li>Your jaw aches when you chew and settles when you stop</li>"
 "<li>You lose vision in one eye, even briefly, or see double: this is a same-day emergency</li></ul>\n",
 [("What is giant cell arteritis?", "Inflammation of medium and large arteries, especially those over the temples. It occurs almost exclusively in people over 50 and can cause permanent vision loss if untreated."),
  ("What are the warning signs of giant cell arteritis?", "A new headache over the temples, tender scalp, aching in the jaw while chewing, and any loss or doubling of vision, usually with fever, weight loss or fatigue."),
  ("Why are steroids started before the biopsy?", "Because vision loss is usually permanent and the second eye can follow within days. A biopsy remains informative for one to two weeks after steroids start, so nothing is lost by treating first."),
  ("Is giant cell arteritis related to polymyalgia rheumatica?", "Yes. About half of people with giant cell arteritis also have polymyalgia rheumatica, with aching and stiffness in the shoulders and hips."),
  ("How long is the treatment?", "Steroids are tapered over a year or more, and relapses are common. Tocilizumab or methotrexate are often added so that less steroid is needed overall.")],
 [],
 [GCA],
 [("Polymyalgia rheumatica", "/polymyalgia/"), ("Tension-type headache", "/tension-headache/"), ("Migraine", "/migraine/")],
 groups=["Bones and joints", "Brain and nerves"],
 blurb="New temple headache over 50 with a tender scalp or aching jaw: steroids go in the same day, because the sight loss is permanent.",
 search="giant cell arteritis temporal arteritis GCA jaw claudication scalp tenderness amaurosis tocilizumab polymyalgia ESR CRP")

fact("spondylolysis", "Spondylolysis: The Stress Fracture Behind Teenage Back Pain",
 "Spondylolysis explained: a stress fracture of the pars interarticularis, usually at L5, in adolescent athletes. Why one-legged extension hurts, what imaging to use, and why most heal without surgery.",
 "Spondylolysis", "Spondylolysis",
 "A stress fracture through the pars interarticularis, the narrow bridge of bone at the back of a vertebra, almost always the lowest one. It is the commonest identifiable cause of persistent low back pain in a teenage athlete, and it is routinely missed because teenage back pain gets called a strain.",
 "<h2>What is breaking</h2>\n"
 "<p>Each vertebra has a slim isthmus of bone linking its upper and lower joint surfaces. Repeated extension and rotation loads that isthmus, and in a growing spine the bone fails before the soft tissue does. About 85 out of 100 cases are at L5, most of the rest at L4. If the defect occurs on both sides the vertebra can slip forward, which is isthmic spondylolisthesis.</p>\n"
 "<h2>Who gets it</h2>\n"
 "<ul><li>Adolescents, peaking around 15 years</li>"
 "<li>Sports that repeatedly arch and twist the back: gymnastics, diving, fast bowling, tennis serving, dance, gridiron, weight training, rowing</li>"
 "<li>It is found on imaging in roughly 6 in 100 adults, most of whom never had symptoms, so a defect on a scan is not automatically the source of pain</li></ul>\n"
 "<h2>Symptoms</h2>\n"
 "<ul><li>Low back pain on one side, dull and aching, building over weeks rather than starting with one event</li>"
 "<li>Worse with arching backwards, serving, bowling, tumbling or walking downhill; better with rest</li>"
 "<li>Pain on standing on one leg and leaning back, the one-legged hyperextension test</li>"
 "<li>Tight hamstrings and a reluctance to bend forward</li>"
 "<li>Leg pain and numbness are uncommon and suggest a slip or another diagnosis</li></ul>\n"
 "<h2>Imaging</h2>\n"
 "<p>Plain X-rays miss many early cases. MRI is now preferred first because it shows marrow oedema in the pars before any crack appears and avoids radiation, which matters in a 15-year-old. CT defines a chronic defect and whether it has healed, but delivers a substantial dose. The practical point is that a normal X-ray does not rule it out.</p>\n"
 "<h2>Treatment</h2>\n"
 "<p Almost all cases are treated without surgery. The core is stopping the aggravating sport for about three months, then a staged return.</p>\n"
 "<ul><li><b>Rest from the loading sport,</b> not rest from all movement</li>"
 "<li><b>A brace</b> in some protocols, usually a thoracolumbosacral orthosis, though whether it changes healing is debated</li>"
 "<li><b>Rehabilitation</b> focused on deep abdominal and gluteal control, hip flexor and hamstring length, and bowling or serving technique</li>"
 "<li><b>Graded return to sport,</b> typically around three to six months, guided by symptoms rather than by a repeat scan</li>"
 "<li><b>Surgery</b> is rarely needed, for pain that persists past six to twelve months of good rehabilitation or for a significant slip</li></ul>\n"
 "<p>Return to sport is excellent, above 90 in 100, even though follow-up scans show the bone itself unites in only about half. Pain resolution and bony union are not the same thing.</p>\n",
 [("What is spondylolysis?", "A stress fracture of the pars interarticularis, the narrow bridge of bone at the back of a vertebra, usually the lowest lumbar vertebra. It is a common cause of back pain in adolescent athletes."),
  ("What is the difference between spondylolysis and spondylolisthesis?", "Spondylolysis is the break in the bone. Spondylolisthesis is when the vertebra then slips forward, which can happen if the defect is on both sides."),
  ("How is spondylolysis diagnosed?", "Clinically by one-sided back pain that worsens on arching backwards, confirmed on MRI, which shows changes in the bone before a crack is visible. A normal X-ray does not rule it out."),
  ("Can you return to sport after spondylolysis?", "Yes. More than 90 out of 100 young athletes return to their sport, usually after about three months out and a staged rehabilitation programme."),
  ("Does the bone have to heal for the pain to settle?", "No. Follow-up scans show bony union in only about half of cases, yet most people become pain free and return to full activity.")],
 [],
 [SPL],
 [("Back pain", "/back-pain/"), ("Exercise handouts", "/exercises/"), ("Sciatica", "/sciatica/")],
 groups=["Bones and joints", "Babies and children"],
 blurb="A pars stress fracture, usually at L5, behind persistent one-sided back pain in a teenage athlete.",
 search="spondylolysis pars interarticularis stress fracture spondylolisthesis adolescent athlete back pain L5 one-legged hyperextension")

fact("carotid-artery-dissection", "Carotid Artery Dissection: Stroke in Young People",
 "Carotid and vertebral artery dissection explained: a tear in the artery wall causing neck pain, headache, a droopy eyelid and stroke in young adults, often after minor neck movement or trauma.",
 "Carotid artery dissection", "Carotid artery dissection",
 "A tear in the inner lining of a neck artery lets blood track into the wall itself. The wall balloons, the channel narrows and clot forms on the tear, which can then travel to the brain. It is one of the leading causes of stroke in people under 50, and it usually announces itself with pain days before any stroke.",
 "<h2>What happens</h2>\n"
 "<p>Blood enters the layers of the arterial wall through a tear in the intima and forms a haematoma within it. That does two things: it squeezes the lumen from inside, reducing flow, and it exposes a raw surface where platelets gather. Most strokes from dissection are embolic, from clot thrown downstream, rather than from the narrowing itself. Dissection can affect the internal carotid in the neck or the vertebral artery, and both are often grouped together as cervical artery dissection.</p>\n"
 "<h2>Symptoms</h2>\n"
 "<ul><li><b>Pain first:</b> one-sided neck pain or headache, often described as unlike any previous headache. In vertebral dissection the pain is at the back of the neck and head.</li>"
 "<li><b>Horner syndrome:</b> a drooping eyelid and small pupil on the same side, without sweating loss on the face, from pressure on the sympathetic fibres running with the artery</li>"
 "<li><b>Pulsatile tinnitus</b> or a whooshing noise in the ear</li>"
 "<li><b>Cranial nerve problems:</b> a deviated tongue, altered taste or swallowing trouble</li>"
 "<li><b>Stroke or transient ischaemic attack:</b> weakness, speech disturbance or visual loss, typically hours to days after the pain starts</li></ul>\n"
 "<p>That gap between pain and stroke is the whole point. Recognising dissection during the painful phase is the chance to prevent the stroke.</p>\n"
 "<h2>What triggers it</h2>\n"
 "<ul><li>Often nothing identifiable</li>"
 "<li>Minor neck trauma or sudden movement: a fall, a tackle, heavy lifting, vigorous coughing or vomiting, painting a ceiling, a roller coaster</li>"
 "<li>Neck manipulation has been associated with vertebral dissection, although whether it causes the tear or whether people seek treatment for pain already caused by one is genuinely unsettled</li>"
 "<li>Underlying connective tissue differences such as fibromuscular dysplasia, Ehlers-Danlos or Marfan syndrome in a minority</li>"
 "<li>Recent infection and migraine are both associated</li></ul>\n"
 "<h2>Diagnosis and treatment</h2>\n"
 "<p>CT angiography or MR angiography of the neck shows the classic findings: a long tapered narrowing, an intimal flap, a double lumen or blood within the wall. Plain CT of the head is not enough.</p>\n"
 "<ul><li><b>Antithrombotic therapy</b> for three to six months. Randomised comparisons have found no clear difference between aspirin and anticoagulation, so either is reasonable.</li>"
 "<li><b>Thrombolysis or clot retrieval</b> is still considered for an acute stroke caused by dissection.</li>"
 "<li><b>Stenting or surgery</b> only for ongoing symptoms despite medical treatment, or an enlarging aneurysm.</li>"
 "<li><b>Avoid heavy lifting, straining and neck manipulation</b> while the artery heals. Most arteries remodel over three to six months and the recurrence risk afterwards is low.</li></ul>\n"
 "<h2>Go to an emergency department if</h2>\n"
 "<ul><li>You have sudden severe neck pain or a headache unlike any you have had before, particularly after a jolt or sudden movement</li>"
 "<li>One eyelid droops or one pupil becomes small alongside that pain</li>"
 "<li>You develop any weakness, numbness, slurred speech, double vision or loss of vision</li></ul>\n",
 [("What is carotid artery dissection?", "A tear in the inner lining of the carotid artery in the neck, letting blood into the artery wall. It narrows the artery and creates a surface where clots form, which can travel to the brain and cause a stroke."),
  ("What does carotid dissection feel like?", "Usually one-sided neck pain or a headache unlike previous headaches, sometimes with a drooping eyelid and small pupil on the same side, or a whooshing noise in the ear."),
  ("Can neck manipulation cause a dissection?", "An association exists, particularly for the vertebral artery, but cause and effect are hard to separate because neck pain from an existing dissection is itself a reason people seek manipulation."),
  ("How is carotid dissection treated?", "With aspirin or anticoagulation for three to six months. Randomised trials have not shown one to be clearly better. Stenting or surgery is reserved for ongoing problems."),
  ("Does the artery heal?", "Usually. Most dissected arteries remodel over three to six months, and the risk of another dissection after that is low.")],
 [],
 [CAD],
 [("Migraine", "/migraine/"), ("Tension-type headache", "/tension-headache/"), ("Atypical presentations", "/atypical-presentations/")],
 groups=["Heart and lifestyle", "Brain and nerves"],
 blurb="A tear in a neck artery: pain and a droopy eyelid first, stroke days later, which is the window to prevent it.",
 search="carotid artery dissection vertebral artery dissection cervical artery dissection stroke young adults Horner syndrome neck pain intimal flap")

fact("ergotism", "Ergotism: Saint Anthony's Fire, Then and Now",
 "Ergotism explained: ergot alkaloid poisoning causing severe vasospasm and gangrene. The rye fungus behind medieval epidemics, and the modern version from migraine ergotamine plus a CYP3A4 inhibitor.",
 "Ergotism", "Ergotism",
 "Poisoning by ergot alkaloids, which clamp blood vessels shut. Historically it came from rye infected with a fungus and swept through whole villages as burning limb pain, blackened extremities and convulsions. Today it comes from a migraine tablet taken with the wrong antibiotic or antifungal.",
 "<h2>The historical disease</h2>\n"
 "<p>The fungus <i>Claviceps purpurea</i> replaces rye grains with dark sclerotia packed with alkaloids. Milled into flour, they poisoned everyone who ate the bread. Epidemics across medieval Europe produced two patterns: a gangrenous one, with burning pain and limbs that turned black and fell away, and a convulsive one, with spasms, hallucinations and delirium. It was called Saint Anthony’s fire after the order whose hospitals cared for sufferers, and the burning sensation gave us the name.</p>\n"
 "<p>The fungus also produces the precursor from which LSD was later synthesised, which is why ergotism is a recurring candidate explanation for episodes of mass hysteria, the Salem witch trials among them. The evidence for that is thin and the idea is best treated as unproven.</p>\n"
 "<h2>The modern disease</h2>\n"
 "<p>Ergotamine and dihydroergotamine are still used for migraine, and methylergometrine for postpartum haemorrhage. All are broken down by the liver enzyme CYP3A4. Block that enzyme and levels climb many-fold:</p>\n"
 "<ul><li><b>Macrolide antibiotics:</b> erythromycin, clarithromycin</li>"
 "<li><b>Azole antifungals:</b> itraconazole, ketoconazole, voriconazole</li>"
 "<li><b>HIV protease inhibitors</b> and some hepatitis C antivirals</li>"
 "<li><b>Grapefruit juice,</b> in quantity</li></ul>\n"
 "<p>In one case series from a poison centre, 9 of 12 cases of severe ergotism were triggered by exactly this interaction. Two people needed partial foot amputation and two died.</p>\n"
 "<h2>What it looks like</h2>\n"
 "<ul><li><b>Cold, pale, painful limbs</b> with absent pulses, usually the legs</li>"
 "<li><b>Cramping calf pain on walking</b> that progresses to pain at rest</li>"
 "<li><b>Blood pressure that reads as very low or unmeasurable</b> at the arm, because the artery itself is in spasm rather than because the person is shocked. Giving fluids or vasopressors for that false reading makes things worse.</li>"
 "<li><b>Nausea, vomiting, headache</b></li>"
 "<li><b>Confusion, seizures or stroke</b> where cerebral vessels are involved</li>"
 "<li><b>Angina or bowel ischaemia</b> from coronary or mesenteric spasm</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<p>Stop the ergot and stop the interacting drug. The aim is then to open the vessels: intravenous vasodilators such as nitroprusside or nitroglycerin, calcium channel blockers, and in severe cases intra-arterial vasodilators or prostacyclin. Anticoagulation is often given because clot forms in the stagnant segments. Angiography shows the smooth, symmetrical, tapering narrowing that distinguishes spasm from atherosclerosis.</p>\n"
 "<h2>The practical lesson</h2>\n"
 "<p>Anyone prescribed an ergot-containing migraine treatment needs to know that a routine course of clarithromycin or itraconazole can turn it dangerous. It is a good argument for triptans or the newer CGRP medicines instead.</p>\n",
 [("What is ergotism?", "Poisoning by ergot alkaloids, which cause severe constriction of blood vessels. It produces burning limb pain, cold pulseless limbs and sometimes gangrene, seizures or hallucinations."),
  ("What causes ergotism today?", "Almost always an interaction: an ergotamine migraine tablet taken with a drug that blocks the liver enzyme CYP3A4, such as clarithromycin, erythromycin or an azole antifungal."),
  ("Why was it called Saint Anthony's fire?", "After the hospital order of Saint Anthony, which cared for sufferers during medieval epidemics, and for the burning pain in the limbs that the poisoning causes."),
  ("Is ergotism treatable?", "Yes, if recognised early. The ergot and the interacting drug are stopped and vasodilators are given to open the constricted arteries. Delay can cost a limb."),
  ("Did ergot cause the Salem witch trials?", "It has been proposed, because ergot alkaloids can cause convulsions and hallucinations, but the historical evidence is weak and the theory remains unproven.")],
 [],
 [ERG],
 [("Migraine", "/migraine/"), ("Medicines", "/medicines/"), ("Rare conditions", "/rare-conditions/")],
 groups=["Other", "Brain and nerves"],
 blurb="Ergot alkaloids clamping arteries shut: once a rye-fungus epidemic, now a migraine tablet plus the wrong antibiotic.",
 search="ergotism ergot Claviceps purpurea Saint Anthony's fire ergotamine CYP3A4 clarithromycin vasospasm gangrene convulsive")

fact("fabry-disease", "Fabry Disease: The Enzyme Gap Behind Burning Hands and Early Stroke",
 "Fabry disease explained: X-linked alpha-galactosidase A deficiency causing burning pain in hands and feet, angiokeratomas, no sweating, kidney failure, thickened heart and early stroke, with enzyme replacement therapy.",
 "Fabry disease", "Fabry disease",
 "A rare inherited condition in which a missing enzyme lets a fatty molecule build up inside cells throughout the body. It starts in childhood as burning pain in the hands and feet, and ends decades later in the kidneys, the heart and the brain. It is one of the few causes of early stroke and unexplained heart thickening that has a specific treatment.",
 "<h2>What goes wrong</h2>\n"
 "<p>The enzyme alpha-galactosidase A clears a lipid called globotriaosylceramide from lysosomes. Without enough of it, that lipid accumulates in the cells lining blood vessels, in kidney filtering cells, in heart muscle, in nerve cells and in the cornea. The vessel lining is the key site: much of the damage is vascular.</p>\n"
 "<p>The gene sits on the X chromosome. Males are usually affected earlier and more severely, but because of variable X inactivation females are not merely carriers and many develop significant disease, often later. Calling women carriers has led to real harm through missed diagnoses.</p>\n"
 "<h2>How it shows up, by age</h2>\n"
 "<ul><li><b>Childhood and teens:</b> burning or tingling pain in the hands and feet, flaring with fever, heat or exercise, often dismissed as growing pains or attention-seeking; reduced or absent sweating with poor heat tolerance; abdominal pain and diarrhoea after meals; unexplained fatigue</li>"
 "<li><b>Skin:</b> angiokeratomas, small dark red raised spots clustered around the hips, buttocks, groin and navel</li>"
 "<li><b>Eyes:</b> a whorled corneal opacity visible on slit lamp that does not affect vision but is a useful marker</li>"
 "<li><b>Young adulthood:</b> protein in the urine, progressing to kidney failure; thickened heart muscle; transient ischaemic attack or stroke, often before the age of 50</li>"
 "<li><b>Later:</b> heart failure, arrhythmias and conduction disease, which are now the commonest causes of death</li>"
 "<li><b>Hearing:</b> tinnitus and sudden or progressive hearing loss</li></ul>\n"
 "<h2>How it is diagnosed</h2>\n"
 "<ul><li><b>Enzyme activity</b> in blood or on a dried blood spot. Reliable in males; often normal in affected females, so a normal level does not exclude it in a woman.</li>"
 "<li><b>Genetic testing</b> of the GLA gene, which is what confirms it in females and clarifies which variant is present</li>"
 "<li><b>Lyso-Gb3</b> as a biomarker of disease activity</li>"
 "<li><b>Family testing,</b> which is the highest-yield investigation in medicine here: each new diagnosis usually uncovers several relatives</li></ul>\n"
 "<p>It is routinely found among people already labelled with hypertrophic cardiomyopathy, unexplained chronic kidney disease or cryptogenic stroke, which is why those groups are now screened.</p>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Enzyme replacement therapy</b> (agalsidase) by infusion every two weeks, which clears the stored lipid from vessel linings and slows progression, best when started before organ damage is established</li>"
 "<li><b>Migalastat,</b> an oral chaperone that stabilises the person’s own enzyme, for those with an amenable variant</li>"
 "<li><b>Organ protection:</b> ACE inhibitors or angiotensin receptor blockers for protein in the urine, dialysis or transplantation for kidney failure, heart failure and arrhythmia management, stroke prevention</li>"
 "<li><b>Pain management</b> for the neuropathic pain, which often responds to carbamazepine, gabapentinoids or similar agents</li>"
 "<li><b>Genetic counselling</b> for the wider family</li></ul>\n",
 [("What is Fabry disease?", "A rare inherited condition in which a missing enzyme, alpha-galactosidase A, lets a fatty molecule accumulate in cells throughout the body, damaging blood vessels, kidneys, heart, nerves and brain."),
  ("What are the first signs of Fabry disease?", "Usually burning or tingling pain in the hands and feet in childhood, with reduced sweating, poor heat tolerance, abdominal pain and clusters of small dark red spots on the skin."),
  ("Do women get Fabry disease?", "Yes. It is X-linked but women are not simply carriers. Many develop significant kidney, heart or brain involvement, often later than men, and their enzyme level can be normal."),
  ("Is there a treatment for Fabry disease?", "Yes. Enzyme replacement therapy by infusion, and for some genetic variants an oral chaperone medicine called migalastat, alongside treatment to protect the kidneys, heart and brain."),
  ("Why does Fabry disease cause stroke so early?", "Because the stored lipid builds up in the cells lining blood vessels, which makes the vessels themselves abnormal. Stroke and transient ischaemic attack often occur before the age of 50.")],
 [],
 [FAB],
 [("Chronic kidney disease", "/chronic-kidney-disease/"), ("Atypical presentations", "/atypical-presentations/"), ("Rare conditions", "/rare-conditions/")],
 groups=["Brain and nerves", "Heart and lifestyle"],
 blurb="A missing enzyme that damages blood vessels: burning hands in childhood, then kidneys, heart and stroke before 50.",
 search="Fabry disease alpha-galactosidase A GLA globotriaosylceramide angiokeratoma acroparaesthesia enzyme replacement agalsidase migalastat lysosomal storage")

fact("ross-river-virus", "Ross River Virus: Australia's Commonest Mosquito-Borne Illness",
 "Ross River virus explained: fever, rash and joint pain from Australian mosquitoes, how long the aching really lasts, why there is no test early on, and what actually helps.",
 "Ross River virus", "Ross River virus",
 "The most common mosquito-borne infection in Australia, caused by an alphavirus that lives in kangaroos and wallabies and reaches people through mosquitoes. It produces fever, rash and a bout of joint pain that is far more stubborn than people expect, and there is no antiviral and no vaccine.",
 "<h2>Where it comes from</h2>\n"
 "<p>The virus cycles between macropods, chiefly kangaroos and wallabies, and mosquitoes. Several mosquito species transmit it, including saltmarsh and freshwater breeders, which is why outbreaks follow rain, flooding and high tides. Cases occur across the whole continent, with peaks in the wet season in the north and in late summer and autumn in the south. There is no person-to-person spread.</p>\n"
 "<h2>Symptoms</h2>\n"
 "<ul><li><b>Joint pain and swelling,</b> the dominant feature: wrists, knees, ankles, fingers and feet, symmetrical, worst in the morning. People often cannot grip a kettle or walk comfortably.</li>"
 "<li><b>Fever, headache and profound fatigue</b></li>"
 "<li><b>A maculopapular rash,</b> often on the trunk and limbs, sometimes including the palms and soles, appearing around the time the joints start</li>"
 "<li><b>Muscle aches, tender lymph nodes</b></li>"
 "<li>Incubation is usually 7 to 9 days, and can be up to three weeks</li></ul>\n"
 "<p>Many infections cause nothing at all. Among those who do get ill, the pattern varies, and joint pain without rash is common.</p>\n"
 "<h2>How long it lasts</h2>\n"
 "<p>This is the part that is routinely understated. Fever and rash settle within a week or two, but joint pain and fatigue commonly persist for three to six months, and a minority have symptoms beyond a year. It does not destroy joints and it does not become chronic arthritis, but telling someone they will be better in a fortnight sets them up for a miserable surprise. Prolonged symptoms are not a sign of ongoing infection.</p>\n"
 "<h2>Diagnosis</h2>\n"
 "<p>Blood serology. IgM alone is not enough, because it can stay positive for a year or more after an infection and false positives occur, so a rising IgG between paired samples is what confirms it. Early in the illness serology may be negative and needs repeating. PCR is only useful in the first few days and is not routinely available.</p>\n"
 "<h2>Treatment</h2>\n"
 "<p>There is no antiviral and no vaccine, so treatment is symptomatic:</p>\n"
 "<ul><li><b>Simple analgesia and anti-inflammatories</b> for the joints</li>"
 "<li><b>Gentle, graded movement</b> rather than complete rest, which stiffens joints further; hydrotherapy suits many people</li>"
 "<li><b>Pacing</b> through the fatigue, with an honest conversation about the likely timeline and about work or study adjustments</li>"
 "<li><b>Steroids are generally avoided,</b> and prolonged symptoms do not call for antibiotics or antivirals</li></ul>\n"
 "<h2>Prevention</h2>\n"
 "<ul><li>Repellent containing DEET or picaridin on exposed skin, reapplied as directed</li>"
 "<li>Long, loose, light-coloured clothing at dawn and dusk</li>"
 "<li>Insect screens, and empty standing water around the house: pot plant bases, buckets, gutters, old tyres</li>"
 "<li>Extra care after heavy rain or flooding, and near saltmarsh, wetlands and bushland</li></ul>\n",
 [("What is Ross River virus?", "An alphavirus spread to people by mosquitoes from kangaroos and wallabies. It is the commonest mosquito-borne infection in Australia and causes fever, rash and joint pain."),
  ("How long does Ross River virus last?", "Fever and rash settle within one to two weeks, but joint pain and fatigue commonly persist for three to six months, and sometimes beyond a year."),
  ("Is there a treatment for Ross River virus?", "No antiviral and no vaccine. Treatment is pain relief, anti-inflammatories, gentle graded movement and pacing through the fatigue."),
  ("Does Ross River virus cause permanent joint damage?", "No. The joint pain can be prolonged and debilitating, but it does not destroy joints or progress to chronic arthritis."),
  ("How is Ross River virus diagnosed?", "By blood serology. A single positive IgM is not enough, because it can persist for a year or more, so paired samples showing a rising IgG are used to confirm it."),
  ("Can you catch Ross River virus from another person?", "No. It only spreads through mosquito bites.")],
 [],
 [RRV],
 [("Mosquito bites", "/bites-and-stings/"), ("ME/CFS", "/me-cfs/"), ("Travel vaccines", "/travel-vaccines/")],
 groups=["Infections", "Travel and outdoors"],
 blurb="Australia's commonest mosquito-borne illness: fever and rash for a fortnight, aching joints for months.",
 search="Ross River virus RRV epidemic polyarthritis alphavirus mosquito Australia joint pain rash serology IgM Barmah Forest")
