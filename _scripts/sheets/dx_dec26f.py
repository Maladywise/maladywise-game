# Dxtective answers without fact sheets, batch F (11 Dec 2026).
# Run: python3 _scripts/gen_sheets.py _scripts/sheets/dx_dec26f.py
BARO = ("Lindfors OH et al. Middle ear barotraumas in commercial aircrew. Aerosp Med Hum Perform 2021;92:182-9", "https://doi.org/10.3357/AMHP.5738.2021")
ECC = ("Soares RC et al. Methods for prevention of early childhood caries: overview of systematic reviews. Int J Paediatr Dent 2021;31:394-421", "https://doi.org/10.1111/ipd.12766")
CBS = ("Collerton D et al. Understanding visual hallucinations: a new synthesis. Neurosci Biobehav Rev 2023;150:105208", "https://doi.org/10.1016/j.neubiorev.2023.105208")
CHIK = ("Rama K et al. Clinical outcomes of chikungunya: a systematic literature review and meta-analysis. PLoS Negl Trop Dis 2024;18:e0012254", "https://doi.org/10.1371/journal.pntd.0012254")
MS = ("Al-Sabeq B, Chamsi-Pasha MA. Imaging in mitral stenosis. Curr Opin Cardiol 2020;35:445-53", "https://doi.org/10.1097/HCO.0000000000000760")
CPVT = ("Kim CW et al. Catecholaminergic polymorphic ventricular tachycardia. Cardiol Rev 2020;28:325-31", "https://doi.org/10.1097/CRD.0000000000000302")
EPI = ("Penella A et al. Acute infectious supraglottitis in adults: epidemiology, management, outcomes and predictors of airway intervention. Eur Arch Otorhinolaryngol 2022;279:4033-41", "https://doi.org/10.1007/s00405-022-07365-z")
AACG = ("Flores-Sanchez BC, Tatham AJ. Acute angle closure glaucoma. Br J Hosp Med 2019;80:C174-9", "https://doi.org/10.12968/hmed.2019.80.12.C174")

fact("ear-barotrauma", "Ear Barotrauma: Why Your Ears Hurt on Descent",
 "Ear barotrauma explained: why the pain comes on the way down rather than up, how to equalise properly, what not to do with a blocked nose, and when a burst eardrum needs review.",
 "Ear barotrauma", "Ear barotrauma",
 "The middle ear is a sealed box that only connects to the outside through the Eustachian tube. Change the pressure around you faster than that tube can keep up and the eardrum is pushed inwards. It is the commonest medical problem in aviation, and the reason the pain always starts on descent.",
 "<h2>Why descent, not ascent</h2>\n"
 "<p>On the way up, air in the middle ear expands and escapes outwards through the Eustachian tube fairly passively: the tube opens easily in that direction. On the way down, outside pressure rises and the tube has to be actively opened to let air in. If it will not open, the pressure difference sucks the eardrum inwards, which hurts and eventually tears blood vessels or the drum itself.</p>\n"
 "<p>The same physics applies underwater, only much faster: the greatest pressure change by proportion is in the first few metres, which is where most diving ear injuries happen.</p>\n"
 "<h2>Symptoms</h2>\n"
 "<ul><li>Fullness, blocking and increasing pain in one or both ears during descent</li>"
 "<li>Muffled hearing afterwards, which can persist for days</li>"
 "<li>Popping, crackling, ringing</li>"
 "<li>Blood behind the eardrum, seen on examination as a dark or bulging drum</li>"
 "<li><b>Perforation:</b> sudden sharp pain followed by relief, sometimes with bloody discharge</li>"
 "<li><b>Vertigo,</b> which in a diver is a warning sign of unequal pressures between the two ears or of inner ear injury</li></ul>\n"
 "<p>In a survey of commercial aircrew, 85 per cent reported having had middle ear barotrauma in flight, and nearly half had taken sick leave for it. It is far from trivial for people who fly for a living.</p>\n"
 "<h2>How to equalise</h2>\n"
 "<ul><li><b>Swallowing, yawning, chewing.</b> The simplest methods, and enough for most people. Keeping a baby feeding or sucking on descent works the same way.</li>"
 "<li><b>Valsalva:</b> pinch the nose and blow gently against it. Gently is the operative word; forceful blowing can injure the inner ear.</li>"
 "<li><b>Toynbee:</b> pinch the nose and swallow. Often more effective and safer than Valsalva.</li>"
 "<li><b>Start early and repeat often</b> on the way down, rather than waiting until it hurts. Once the tube has locked shut it is far harder to open.</li>"
 "<li><b>Stay awake for descent.</b> Sleeping through it is a common reason people wake up with a painful ear.</li></ul>\n"
 "<h2>Flying or diving with a cold</h2>\n"
 "<p>An upper respiratory infection swells the Eustachian tube lining and is the clearest risk factor. In the aircrew survey, people with three or more upper respiratory infections a year had around nine times the odds of barotrauma.</p>\n"
 "<ul><li><b>Flying with a heavy cold</b> is uncomfortable but usually manageable with a decongestant spray shortly before descent and careful equalising. Ask a pharmacist, and be aware this is not for everyone.</li>"
 "<li><b>Diving with a cold is not.</b> The pressure changes are far greater, decongestants can wear off at depth and leave air trapped on ascent, and vertigo underwater is dangerous. Do not dive congested.</li>"
 "<li><b>Children</b> have shorter, more horizontal Eustachian tubes and are more affected. Feed or offer a drink on descent, and consider analgesia beforehand if they have had trouble previously.</li></ul>\n"
 "<h2>Treatment and when to see someone</h2>\n"
 "<p>Most cases settle by themselves over days to a couple of weeks. Analgesia, a decongestant for a few days and avoiding further pressure changes is the usual approach. See a doctor if:</p>\n"
 "<ul><li>Hearing loss persists beyond a week, or is severe</li>"
 "<li>There is discharge or bleeding from the ear, which suggests perforation and means keeping the ear dry</li>"
 "<li>You have vertigo, especially after diving, which needs same-day assessment for inner ear barotrauma</li>"
 "<li>Pain continues after the flight or dive rather than easing</li>"
 "<li>You get it with every flight, where a look at nasal and Eustachian tube function is worthwhile</li></ul>\n",
 [("Why do my ears hurt when the plane lands?", "Because on descent the pressure outside rises and the Eustachian tube must open actively to let air into the middle ear. If it does not, the eardrum is pulled inwards, which hurts."),
  ("How do I equalise my ears?", "Swallow, yawn or chew, or pinch your nose and swallow (the Toynbee manoeuvre), or pinch your nose and blow gently (Valsalva). Start early in the descent and repeat often."),
  ("Can I fly with a cold?", "It is uncomfortable but usually possible, with a decongestant spray before descent and careful equalising. Diving with a cold is a different matter and should be avoided."),
  ("How long does ear barotrauma take to settle?", "Most cases improve over several days to a couple of weeks. Persistent hearing loss beyond a week should be checked."),
  ("What if my eardrum bursts?", "The pain often eases suddenly and there may be bloody discharge. Most perforations heal by themselves, but the ear must be kept dry and it should be reviewed."),
  ("Why is it worse for children?", "Their Eustachian tubes are shorter and more horizontal, so they equalise less easily. Feeding or offering a drink during descent helps.")],
 [],
 [BARO],
 [("Ear infection", "/ear-infection/"), ("Tinnitus", "/tinnitus/"), ("Travel vaccines", "/travel-vaccines/")],
 groups=["Ears and nose", "Travel and outdoors"],
 blurb="The Eustachian tube cannot keep up on the way down, and the drum gets pulled in: equalise early and often.",
 search="ear barotrauma aeroplane ear descent Eustachian tube Valsalva Toynbee equalise diving perforated eardrum flying with a cold aircrew")

fact("early-childhood-caries", "Early Childhood Caries: Tooth Decay Before School",
 "Early childhood caries explained: why bottles at bedtime and constant snacking rot baby teeth, why baby teeth matter, and the prevention that actually has evidence behind it.",
 "Early childhood caries", "Early childhood caries",
 "Tooth decay in children under six, and one of the most common chronic diseases of childhood. It can take hold within months of the first tooth appearing, it concentrates heavily in disadvantaged families, and it is the leading reason young Australian children have a general anaesthetic.",
 "<h2>What it looks like</h2>\n"
 "<ul><li><b>Earliest sign:</b> dull white chalky lines along the gum margin of the upper front teeth, which are demineralised enamel and are still reversible</li>"
 "<li><b>Then:</b> yellow or brown discolouration, softening, and visible cavities</li>"
 "<li><b>Advanced:</b> the upper front teeth broken down to brown stumps, with the lower front teeth often spared because the tongue covers them during feeding</li>"
 "<li><b>Symptoms:</b> pain, difficulty eating, disturbed sleep, irritability, facial swelling and abscess</li></ul>\n"
 "<h2>How it happens</h2>\n"
 "<p>Bacteria, chiefly mutans streptococci, ferment sugars into acid that dissolves enamel. Three things make a young child's mouth especially vulnerable:</p>\n"
 "<ul><li><b>Newly erupted enamel is less mineralised</b> and dissolves more easily</li>"
 "<li><b>Frequency matters more than quantity.</b> Each sugar exposure drops the mouth's pH for 20 to 40 minutes. Sipping juice through the day, or grazing on snacks, keeps the mouth acidic almost continuously.</li>"
 "<li><b>Night feeding and sleeping with a bottle</b> is the classic pattern, because saliva flow almost stops during sleep and milk or juice pools around the upper front teeth for hours.</li></ul>\n"
 "<p>Bacteria are usually acquired from carers, through shared spoons, dummies cleaned in an adult's mouth and similar. A carer's own untreated decay is a real risk factor for the child.</p>\n"
 "<h2>Why baby teeth matter</h2>\n"
 "<p>A persistent idea is that they will fall out anyway. They will, but in the meantime:</p>\n"
 "<ul><li>They hurt, and dental pain disturbs sleep, eating and school readiness</li>"
 "<li>Infection can spread to the face and, rarely, become serious</li>"
 "<li>Early loss crowds the adult teeth and leads to orthodontic problems</li>"
 "<li>Decay in baby teeth strongly predicts decay in adult teeth</li>"
 "<li>Treatment in very young children often requires general anaesthesia, which carries its own risks and costs</li></ul>\n"
 "<h2>Prevention with evidence behind it</h2>\n"
 "<p>A systematic overview found the evidence base is thinner than it should be, but the measures that came out positive were:</p>\n"
 "<ul><li><b>Toothbrushing twice a day from the first tooth,</b> with fluoride toothpaste of more than 1000 parts per million, which means standard family toothpaste in a smear for under-threes rather than special low-fluoride products for the children at highest risk. Spit, do not rinse.</li>"
 "<li><b>Fluoride varnish</b> applied by a health professional, particularly for higher-risk children</li>"
 "<li><b>An early first dental visit,</b> around the first birthday or within six months of the first tooth</li>"
 "<li><b>Advice on diet and feeding,</b> especially stopping bottles in bed and limiting sugary drinks</li>"
 "<li><b>Oral health programmes during pregnancy and through maternal and child health nursing,</b> which reach families before the problem starts</li>"
 "<li><b>Fluoridated water,</b> which remains one of the most effective population measures there is</li></ul>\n"
 "<h2>Practical rules for families</h2>\n"
 "<ul><li>No bottle in bed, and no bottle beyond about 12 months</li>"
 "<li>Water between meals; juice and cordial are occasional, not daily, and never in a bottle or sipper cup carried around</li>"
 "<li>Brush an adult's way until the child can write their own name reliably; children cannot brush effectively alone</li>"
 "<li>Lift the lip once a month and look along the gum line of the upper front teeth for white lines</li>"
 "<li>Do not clean a dummy in your own mouth</li>"
 "<li>Treat the carers' teeth too</li></ul>\n"
 "<h2>See a dentist if</h2>\n"
 "<ul><li>You see white, yellow or brown marks along the gum line</li>"
 "<li>Your child complains of tooth pain, or avoids cold or chewing on one side</li>"
 "<li>There is any swelling of the face or gum, which needs same-day care</li>"
 "<li>Your child has not had a dental check and is over 12 months old</li></ul>\n",
 [("What is early childhood caries?", "Tooth decay in children under six. It often starts as white chalky lines along the gum margin of the upper front teeth and can progress to cavities within months."),
  ("Does a bottle at bedtime cause tooth decay?", "Yes. Saliva flow almost stops during sleep, so milk or juice pools around the upper front teeth for hours. It is the classic cause of the pattern."),
  ("Do baby teeth matter if they fall out anyway?", "Yes. They hurt, can become infected, guide the adult teeth into place, and decay in baby teeth strongly predicts decay in adult teeth."),
  ("What toothpaste should a toddler use?", "A smear of standard fluoride toothpaste, over 1000 parts per million, twice a day from the first tooth, spitting rather than rinsing. Lower-fluoride children's pastes are less protective."),
  ("When should a child first see a dentist?", "Around the first birthday, or within six months of the first tooth appearing, rather than waiting until there is a problem."),
  ("Can tooth decay be reversed?", "The earliest stage can. White chalky demineralised enamel can remineralise with fluoride and better habits. Once there is a cavity it needs dental treatment.")],
 [],
 [ECC],
 [("Fever in children", "/fever-in-children/"), ("Thrush", "/thrush/"), ("Baby reflux", "/baby-reflux/")],
 groups=["Babies and children", "Other"],
 blurb="Chalky white lines along the gum line of a toddler's front teeth: the first sign, and the reversible one.",
 search="early childhood caries ECC baby bottle tooth decay nursing caries fluoride varnish toothpaste 1000 ppm lift the lip dental general anaesthetic")

fact("charles-bonnet-syndrome", "Charles Bonnet Syndrome: Seeing Things When Sight Fails",
 "Charles Bonnet syndrome explained: vivid visual hallucinations in people losing their vision, why insight is preserved, and why telling someone it is not madness is the main treatment.",
 "Charles Bonnet syndrome", "Charles Bonnet syndrome",
 "People losing their sight sometimes see things that are not there: patterns, faces, figures in costume, miniature people, landscapes. They know the images are not real. It is caused by the visual brain losing its input, not by psychiatric illness or dementia, and most people never tell anyone because they are afraid of what it means.",
 "<h2>What people see</h2>\n"
 "<p>The hallucinations are purely visual. There is no voice, no smell, no sensation accompanying them, which is one of the features separating this from other causes.</p>\n"
 "<ul><li><b>Simple forms:</b> grids, lattices, brickwork patterns, coloured shapes, repeating geometric designs</li>"
 "<li><b>Complex forms:</b> faces, often distorted; people in elaborate or old-fashioned dress; children; animals; detailed landscapes and buildings</li>"
 "<li><b>Lilliputian figures:</b> small people, a particularly characteristic finding</li>"
 "<li>Images are usually silent, often in colour, may move, and can last seconds to hours</li>"
 "<li>They appear more in low light, in quiet surroundings, when tired, and when inactive</li></ul>\n"
 "<h2>Who it affects</h2>\n"
 "<p>Anyone with significant vision loss, at any age, from any cause: macular degeneration, glaucoma, diabetic eye disease, cataract, stroke affecting the visual pathways. It occurs in a substantial minority of people with serious visual impairment, and it is under-reported because people keep quiet about it.</p>\n"
 "<p>It can also start after an eye operation improves vision, or after one eye is patched, because what matters is the change in visual input rather than its absolute level.</p>\n"
 "<h2>Why the brain does this</h2>\n"
 "<p>The visual cortex is built to predict and interpret. Deprived of reliable input, it continues generating activity and that activity is experienced as images. Various models have been proposed and recently drawn together into a shared framework, but the core idea of release phenomena, the brain filling an informational vacuum, is well established. It is the visual equivalent of musical ear syndrome, where people with hearing loss hear music.</p>\n"
 "<h2>How it is distinguished from other causes</h2>\n"
 "<ul><li><b>Insight is preserved.</b> People know the images are not real, even while they look convincing.</li>"
 "<li><b>Purely visual,</b> with no voices, no paranoia, no other hallucinatory senses</li>"
 "<li><b>No delusional interpretation.</b> The person is not building beliefs around them.</li>"
 "<li><b>Not Lewy body dementia,</b> where hallucinations come with cognitive fluctuation, parkinsonism and sleep disturbance</li>"
 "<li><b>Not delirium,</b> which has clouded consciousness and an acute medical cause</li>"
 "<li><b>Not medication or alcohol withdrawal,</b> which should still be considered</li></ul>\n"
 "<p>Loss of insight, or hallucinations in another sense, means it is something else and needs reassessment.</p>\n"
 "<h2>What helps</h2>\n"
 "<p>The most effective intervention is explanation. Being told this has a name, is caused by the eyes and not the mind, happens to many people losing their sight, and does not mean dementia, removes most of the distress. Many people have lived with it silently for years believing they are losing their mind.</p>\n"
 "<ul><li><b>Improve the vision where possible:</b> treat cataract, optimise glasses and low vision aids</li>"
 "<li><b>Increase light levels,</b> since episodes cluster in dim conditions</li>"
 "<li><b>Interrupt an episode:</b> blinking rapidly, moving the eyes from side to side, standing up, turning on a light, or changing activity</li>"
 "<li><b>Stay socially and mentally active;</b> episodes cluster during inactivity and isolation</li>"
 "<li><b>Medication is rarely used</b> and antipsychotics are generally avoided, with modest and inconsistent evidence against meaningful side effects</li>"
 "<li><b>Tell the family,</b> so that a visible episode is not misread as confusion</li></ul>\n"
 "<h2>Tell your doctor if</h2>\n"
 "<ul><li>You are seeing things and know they are not real: it is worth naming, and it is common</li>"
 "<li>You start to believe the images are real, or hear voices, which means a different assessment is needed</li>"
 "<li>Your vision changes suddenly</li>"
 "<li>The images are distressing or frightening rather than merely odd</li></ul>\n",
 [("What is Charles Bonnet syndrome?", "Visual hallucinations in people with significant sight loss, caused by the visual brain losing its normal input. The person knows the images are not real."),
  ("Does it mean I am going mad?", "No. It is not a psychiatric illness and not dementia. It is a response of the visual brain to reduced input, and insight is preserved throughout."),
  ("What sort of things do people see?", "Patterns and lattices, faces often distorted, people in old-fashioned dress, small figures, animals and detailed landscapes. The images are silent and often in colour."),
  ("How do I stop an episode?", "Blinking rapidly, moving the eyes from side to side, standing up, turning on a light or changing activity will often interrupt it. Episodes are more frequent in dim light and when inactive."),
  ("Is there a treatment?", "Explanation is the main treatment, and it relieves most of the distress. Improving vision where possible and increasing light levels help. Medication is rarely used."),
  ("When is it not Charles Bonnet syndrome?", "If insight is lost, if there are voices or other hallucinated senses, or if there is confusion, parkinsonism or fluctuating cognition, another cause should be considered.")],
 [],
 [CBS],
 [("Dry eye", "/dry-eye/"), ("Lowering your dementia risk", "/dementia-prevention/"), ("Tinnitus", "/tinnitus/")],
 groups=["Brain and nerves", "Other"],
 blurb="Vivid images in people losing their sight, with insight intact: naming it is most of the treatment.",
 search="Charles Bonnet syndrome visual hallucinations vision loss macular degeneration release hallucinations lilliputian insight preserved not dementia")

fact("chikungunya", "Chikungunya: The Virus That Bends You Over",
 "Chikungunya explained: sudden fever and severe joint pain from Aedes mosquitoes, why the aching can last for years, how it differs from dengue, and the new vaccines.",
 "Chikungunya", "Chikungunya",
 "A mosquito-borne alphavirus whose name, from a Makonde word, means roughly to become contorted, describing the stooped posture of someone whose joints hurt that much. The fever lasts days. The joint pain, in a large minority, lasts months or years.",
 "<h2>Where and how</h2>\n"
 "<p>Spread by <i>Aedes aegypti</i> and <i>Aedes albopictus</i>, the same day-biting mosquitoes that carry dengue and Zika. It is established across Africa, Asia, the Indian Ocean, the Pacific and the Americas, with large explosive outbreaks when it reaches a population with no immunity. Australian cases are almost entirely in returned travellers, but <i>Aedes aegypti</i> is present in parts of north Queensland, so local transmission is possible.</p>\n"
 "<p>Incubation is typically three to seven days, and there is no person-to-person spread.</p>\n"
 "<h2>The acute illness</h2>\n"
 "<ul><li><b>Joint pain in around 9 in 10</b>, which is what distinguishes it. Symmetrical, often severe, worst in the hands, wrists, ankles and feet, with swelling and morning stiffness. People describe being unable to open a bottle or walk.</li>"
 "<li><b>Fever in around 9 in 10</b>, often abrupt and high</li>"
 "<li><b>Rash,</b> usually maculopapular on the trunk and limbs</li>"
 "<li><b>Headache, muscle pain, fatigue, conjunctivitis</b></li>"
 "<li>About three-quarters of those infected develop symptoms, which is a higher proportion than many arboviruses</li>"
 "<li>Death is uncommon, around 3 in 1,000, concentrated in newborns, older people and those with chronic illness</li></ul>\n"
 "<h2>The long tail</h2>\n"
 "<p>This is the part that is underestimated. Pooled data put the chronic rate at around 44 per cent: persistent or relapsing joint pain and stiffness lasting months, and in some people years. It can resemble rheumatoid arthritis closely enough to be mistaken for it, and in a minority appears to unmask genuine inflammatory arthritis. Fatigue and low mood commonly accompany it.</p>\n"
 "<p>People need to be told this at the outset. Being promised recovery in a week and still being unable to grip a kettle six months later is its own kind of harm.</p>\n"
 "<h2>Chikungunya or dengue</h2>\n"
 "<p>They share mosquitoes, regions and the early picture, and can be caught together. Broadly:</p>\n"
 "<ul><li><b>Chikungunya:</b> joint pain dominates and persists, rash common, bleeding and shock rare</li>"
 "<li><b>Dengue:</b> severe muscle and bone pain, retro-orbital headache, low platelets, risk of plasma leak and bleeding, particularly around defervescence</li>"
 "<li><b>The practical rule:</b> treat a traveller with fever from an endemic area as possible dengue until it is excluded, because that is the one with a dangerous phase. Avoid aspirin and non-steroidal anti-inflammatories until dengue is ruled out.</li></ul>\n"
 "<h2>Diagnosis and treatment</h2>\n"
 "<ul><li><b>PCR</b> in the first week of illness, <b>serology</b> after that</li>"
 "<li><b>Test for dengue, Zika and malaria</b> in parallel, as the exposure is the same</li>"
 "<li><b>No antiviral.</b> Treatment is paracetamol, fluids and rest, with non-steroidal anti-inflammatories added once dengue is excluded</li>"
 "<li><b>For chronic joint disease:</b> graded exercise, physiotherapy, non-steroidal anti-inflammatories, and rheumatology referral where it persists. Disease-modifying drugs are used in some persistent cases.</li></ul>\n"
 "<h2>Prevention</h2>\n"
 "<ul><li><b>Mosquito avoidance during the day,</b> since these mosquitoes bite in daylight, especially early morning and late afternoon: repellent with DEET or picaridin, long clothing, screens and air conditioning</li>"
 "<li><b>Remove standing water</b> around accommodation: these mosquitoes breed in small containers, plant saucers and buckets</li>"
 "<li><b>Vaccines</b> against chikungunya have been licensed in several countries for travellers and people in outbreak settings. Availability and the groups they are recommended for vary, so this is a travel medicine conversation before departure.</li>"
 "<li><b>If you have had it,</b> immunity appears to be long lasting</li></ul>\n",
 [("What is chikungunya?", "A mosquito-borne viral illness causing sudden fever and severe joint pain. The name comes from a Makonde word describing the stooped posture of someone in that much pain."),
  ("How long does chikungunya last?", "The fever and rash settle within a week or two, but joint pain persists for months or years in roughly 44 per cent of people."),
  ("How is it different from dengue?", "Joint pain dominates and persists in chikungunya, while dengue causes severe muscle and bone pain, low platelets and a risk of bleeding or shock. Both are carried by the same mosquitoes."),
  ("Is there a treatment?", "No antiviral. Treatment is paracetamol, fluids and rest, with anti-inflammatories added once dengue has been excluded, and physiotherapy for persistent joint symptoms."),
  ("Is there a vaccine?", "Yes, chikungunya vaccines have been licensed in several countries for travellers and outbreak settings. Availability and recommendations vary, so discuss it at a travel medicine appointment."),
  ("Can you get chikungunya in Australia?", "Almost all Australian cases are in returned travellers, but the mosquito that carries it is present in parts of north Queensland, so local transmission is possible.")],
 [],
 [CHIK],
 [("Travel vaccines", "/travel-vaccines/"), ("Ross River virus", "/ross-river-virus/"), ("Bites and stings", "/bites-and-stings/")],
 groups=["Infections", "Travel and outdoors"],
 blurb="Sudden fever and joint pain so bad it bends you over, and in 4 of 10 people it is still there months later.",
 search="chikungunya Aedes aegypti albopictus alphavirus joint pain arthralgia chronic dengue differential travel vaccine mosquito Makonde")

fact("rheumatic-mitral-stenosis", "Rheumatic Mitral Stenosis: A Sore Throat, Decades Later",
 "Rheumatic mitral stenosis explained: a narrowed mitral valve decades after rheumatic fever, breathlessness and atrial fibrillation, and why it remains a major problem in Aboriginal and Torres Strait Islander communities.",
 "Rheumatic mitral stenosis", "Rheumatic mitral stenosis",
 "An untreated streptococcal throat infection in childhood provokes rheumatic fever; rheumatic fever scars the mitral valve; and twenty to forty years later the valve opening has narrowed to a slit. It is uncommon in most of Australia and far from uncommon in remote Aboriginal and Torres Strait Islander communities, where rates of acute rheumatic fever are among the highest in the world.",
 "<h2>How the valve narrows</h2>\n"
 "<p>The immune response to group A streptococcus cross-reacts with valve tissue. Over decades the leaflets thicken, the commissures where they meet fuse, and the chordae beneath shorten and fuse too. The opening becomes a fixed, fish-mouth slit. A normal mitral orifice is 4 to 6 square centimetres; symptoms usually begin below 1.5, and below 1.0 is severe.</p>\n"
 "<p>Blood then dams back: left atrial pressure rises, the atrium dilates, pressure transmits to the lungs, and eventually the right side of the heart fails.</p>\n"
 "<h2>Symptoms, and what brings them on</h2>\n"
 "<ul><li><b>Breathlessness on exertion,</b> progressing to breathlessness lying flat and waking at night</li>"
 "<li><b>Fatigue,</b> from a limited cardiac output</li>"
 "<li><b>Palpitations</b> from atrial fibrillation, which the stretched atrium makes almost inevitable in time</li>"
 "<li><b>Haemoptysis,</b> from rupture of engorged bronchial veins</li>"
 "<li><b>Hoarseness,</b> where the enlarged atrium presses on the recurrent laryngeal nerve: Ortner syndrome</li>"
 "<li><b>Right heart failure:</b> swollen legs, distended neck veins, an enlarged liver</li>"
 "<li><b>Malar flush,</b> dusky pink cheeks on a background of a low cardiac output</li></ul>\n"
 "<p>Because the narrowed valve limits filling time, anything that speeds the heart decompensates it abruptly. The classic precipitants are pregnancy, infection, exercise and the onset of atrial fibrillation. A woman can be entirely well until the second trimester and then deteriorate quickly, which is why pre-pregnancy assessment matters.</p>\n"
 "<h2>On examination</h2>\n"
 "<p>A loud first heart sound, an opening snap after the second sound, and a low-pitched rumbling mid-diastolic murmur at the apex, best heard with the bell, with the patient rolled onto the left side. It is one of the quietest and most easily missed murmurs in cardiology.</p>\n"
 "<h2>Investigation</h2>\n"
 "<ul><li><b>Echocardiography</b> is the cornerstone: valve area, gradient, pulmonary pressures, left atrial size, and a score of how suitable the valve is for balloon treatment</li>"
 "<li><b>Transoesophageal echo</b> before intervention, mainly to exclude clot in the left atrial appendage</li>"
 "<li><b>ECG:</b> atrial fibrillation, or a broad notched P wave of left atrial enlargement in sinus rhythm</li>"
 "<li><b>CT and cardiac MRI</b> where echo is suboptimal or discordant with the symptoms</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Anticoagulation</b> for atrial fibrillation, and this is one of the settings where warfarin is still required: the direct oral anticoagulants are not used in rheumatic mitral stenosis</li>"
 "<li><b>Rate control</b> with beta blockers, to lengthen diastole and improve filling</li>"
 "<li><b>Diuretics</b> for congestion</li>"
 "<li><b>Percutaneous balloon mitral valvuloplasty,</b> splitting the fused commissures with a balloon, which is the treatment of choice for a suitable valve without significant regurgitation or atrial clot</li>"
 "<li><b>Surgical repair or valve replacement</b> where the valve is too calcified or regurgitant</li>"
 "<li><b>Secondary prophylaxis</b> with regular benzathine penicillin injections to prevent further episodes of rheumatic fever, which is the measure that prevents progression and is too often interrupted</li></ul>\n"
 "<h2>The prevention that matters</h2>\n"
 "<p>All of this begins with a sore throat. Timely diagnosis and antibiotic treatment of group A streptococcal pharyngitis, skin sore treatment, housing, crowding and access to primary care are the real determinants. Australia has a national strategy and register-based programmes for exactly this reason, and rheumatic heart disease remains one of the starkest markers of health inequity in the country.</p>\n",
 [("What causes rheumatic mitral stenosis?", "Rheumatic fever following an untreated group A streptococcal infection. The immune response scars the mitral valve, and the opening narrows over the following two to four decades."),
  ("What are the symptoms?", "Breathlessness on exertion and lying flat, fatigue, palpitations from atrial fibrillation, and sometimes coughing blood or hoarseness from an enlarged left atrium."),
  ("Why does pregnancy make it worse?", "Pregnancy increases heart rate and blood volume. A narrowed valve needs a long diastole to fill, so a faster heart decompensates it, often in the second trimester."),
  ("How is it treated?", "Rate control, diuretics and anticoagulation, then balloon valvuloplasty for a suitable valve or surgical repair or replacement where it is too damaged."),
  ("Can direct oral anticoagulants be used?", "No. In rheumatic mitral stenosis with atrial fibrillation, warfarin is required rather than the direct oral anticoagulants."),
  ("Why does it still occur in Australia?", "Rates of acute rheumatic fever in remote Aboriginal and Torres Strait Islander communities are among the highest in the world, driven by crowding, housing and access to timely care.")],
 [],
 [MS],
 [("Atrial fibrillation", "/atrial-fibrillation/"), ("Palpitations", "/palpitations/"), ("Sore throat", "/sore-throat/")],
 groups=["Heart and lifestyle"],
 blurb="A childhood strep throat, then a valve narrowed to a slit thirty years later: still common where it should not be.",
 search="rheumatic mitral stenosis rheumatic heart disease acute rheumatic fever group A streptococcus opening snap diastolic murmur balloon valvuloplasty warfarin benzathine penicillin")

fact("cpvt", "CPVT: When Excitement Stops the Heart",
 "Catecholaminergic polymorphic ventricular tachycardia explained: fainting during exercise or fright in a child with a normal heart and normal ECG, the genes behind it, and why beta blockers are lifelong.",
 "Catecholaminergic polymorphic ventricular tachycardia", "Catecholaminergic polymorphic ventricular tachycardia",
 "A child faints while swimming, or during a fright, or in the middle of a race. The heart looks normal on every test at rest and the resting ECG is unremarkable. Under adrenaline, though, the heart muscle leaks calcium and fires off a chaotic rhythm. Untreated, it is one of the leading causes of sudden cardiac death in the young.",
 "<h2>What goes wrong</h2>\n"
 "<p>Each heartbeat depends on calcium being released from an internal store, the sarcoplasmic reticulum, and then recaptured. The gates on that store are ryanodine receptors, held closed in part by a protein called calsequestrin. In CPVT the gates leak, and adrenaline makes them leak more.</p>\n"
 "<p>Calcium escaping during diastole triggers delayed afterdepolarisations: extra electrical activity between beats. Enough of them and the ventricles fall into a characteristic bidirectional or polymorphic tachycardia, which can degenerate into ventricular fibrillation.</p>\n"
 "<ul><li><b>RYR2</b> mutations, usually autosomal dominant, account for most cases</li>"
 "<li><b>CASQ2</b> mutations, usually recessive, for a smaller proportion</li>"
 "<li>Several rarer genes have been identified, and some families have no identified variant</li></ul>\n"
 "<h2>How it presents</h2>\n"
 "<ul><li><b>Fainting during exercise or emotional stress,</b> typically first in childhood or adolescence, often around ages 7 to 12</li>"
 "<li><b>Swimming</b> is a classic trigger, as it is for long QT syndrome type 1</li>"
 "<li><b>Fright, anger or excitement</b> alone can be enough, including a sudden loud noise</li>"
 "<li><b>Seizure-like movements</b> during the faint, which is why many are first diagnosed with epilepsy and treated as such for years</li>"
 "<li><b>Sudden cardiac death</b> as the first presentation in a proportion of cases</li>"
 "<li><b>Family history</b> of sudden death, drowning, or unexplained fainting in young relatives</li></ul>\n"
 "<p>The essential clue is that everything is normal at rest. Resting ECG, echocardiogram and cardiac MRI are unremarkable, which is precisely why it gets missed and why a child who faints during exertion should never be reassured on the basis of a normal resting ECG alone.</p>\n"
 "<h2>How it is diagnosed</h2>\n"
 "<ul><li><b>Exercise stress testing,</b> the key investigation. Ventricular ectopy appears above a threshold heart rate, typically around 100 to 120 beats per minute, becoming bigeminy and then bidirectional ventricular tachycardia as the workload rises, and resolving on recovery.</li>"
 "<li><b>Ambulatory monitoring</b> during normal activity</li>"
 "<li><b>Genetic testing</b> of RYR2, CASQ2 and related genes, which also allows family screening</li>"
 "<li><b>Cascade screening of relatives,</b> with exercise testing and genetics, which is the highest-value step once a case is found</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Beta blockers,</b> lifelong, at full tolerated dose. Nadolol is preferred where available for its long duration of action. Missing doses is a recognised cause of events, so adherence is the single most important issue.</li>"
 "<li><b>Flecainide</b> added where beta blockade alone does not suppress the ectopy; it acts directly on the leaking ryanodine receptor as well as on sodium channels</li>"
 "<li><b>Left cardiac sympathetic denervation,</b> a surgical procedure removing part of the sympathetic chain, for people still having events</li>"
 "<li><b>Implantable cardioverter defibrillator</b> for survivors of cardiac arrest or those with events despite full treatment. It is used cautiously, because a shock releases adrenaline and can trigger a further arrhythmia.</li>"
 "<li><b>Exercise restriction,</b> traditionally strict, is now more individualised; moderate supervised exercise training is used in some centres, and the balance is an ongoing discussion with a specialist.</li>"
 "<li><b>Family screening and an emergency plan,</b> with household members trained in CPR and a defibrillator available where appropriate</li></ul>\n"
 "<h2>See a doctor urgently if a young person</h2>\n"
 "<ul><li>Faints during exercise, swimming or a sudden fright, rather than while standing still or getting up</li>"
 "<li>Has what looks like a seizure triggered by exertion or emotion</li>"
 "<li>Has a family history of sudden death, drowning or unexplained fainting under 40</li>"
 "<li>Has been diagnosed with epilepsy but the episodes only happen with exertion or emotion</li></ul>\n",
 [("What is CPVT?", "Catecholaminergic polymorphic ventricular tachycardia: an inherited condition in which adrenaline causes the heart muscle to leak calcium, triggering a dangerous rhythm during exercise or emotional stress."),
  ("Why is the resting ECG normal?", "Because the problem only appears under adrenaline. The heart is structurally normal and the resting ECG is unremarkable, so exercise testing is needed to reveal it."),
  ("What triggers an episode?", "Exercise, swimming, fright, anger or excitement. A sudden loud noise can be enough. Episodes almost never occur at rest."),
  ("Can it be mistaken for epilepsy?", "Frequently. Fainting with seizure-like movements leads many people to be diagnosed with epilepsy first. The clue is that episodes are triggered by exertion or emotion."),
  ("How is it treated?", "Lifelong beta blockers at full dose, often nadolol, with flecainide added if needed, and left cardiac sympathetic denervation or a defibrillator for those who still have events."),
  ("Should relatives be tested?", "Yes. Family members are offered exercise testing and genetic testing, because the condition is inherited and the first sign in an affected relative can be sudden death.")],
 [],
 [CPVT],
 [("Palpitations", "/palpitations/"), ("Atrial fibrillation", "/atrial-fibrillation/"), ("Atypical presentations", "/atypical-presentations/")],
 groups=["Heart and lifestyle", "Babies and children"],
 blurb="A normal heart and a normal ECG, until adrenaline makes it leak calcium and fire chaotically.",
 search="CPVT catecholaminergic polymorphic ventricular tachycardia RYR2 CASQ2 ryanodine receptor bidirectional VT exercise syncope swimming nadolol flecainide sudden cardiac death")

fact("epiglottitis", "Epiglottitis: The Airway That Closes in Hours",
 "Epiglottitis explained: severe sore throat with drooling and a muffled voice, why the vaccine changed who gets it, and why you do not examine the throat.",
 "Epiglottitis", "Epiglottitis",
 "Infection and swelling of the epiglottis, the flap of cartilage that covers the airway during swallowing. It can obstruct breathing within hours. The Hib vaccine nearly eliminated it in children, so it is now mostly an adult disease, and most doctors in training have never seen a case.",
 "<h2>What changed</h2>\n"
 "<p>Before the Haemophilus influenzae type b vaccine, epiglottitis was a classic paediatric emergency. Since routine immunisation, paediatric cases have fallen dramatically and the typical patient is now an adult in their forties or fifties. Adult cases have been rising again in several series. Causative organisms are now more varied: streptococci, staphylococci, other Haemophilus species, and in immunocompromised people fungi.</p>\n"
 "<p>Non-infectious causes matter too: thermal injury from hot food or drink, inhaled or ingested caustics, crack cocaine inhalation, and angioedema can produce the same picture.</p>\n"
 "<h2>Symptoms</h2>\n"
 "<ul><li><b>Severe sore throat and pain on swallowing</b> that is dramatically out of proportion to how the throat looks</li>"
 "<li><b>Muffled, hot potato voice</b>, the commonest presenting feature in adults</li>"
 "<li><b>Drooling,</b> because swallowing hurts too much</li>"
 "<li><b>Tripod or sniffing position:</b> sitting forward, hands on knees, neck extended, which maximises airway diameter</li>"
 "<li><b>Stridor,</b> a late and ominous sign</li>"
 "<li><b>Fever, rapid onset</b> over hours rather than days</li>"
 "<li><b>Respiratory distress,</b> which in adult series was present in nearly 4 in 10 at presentation</li></ul>\n"
 "<p>The classic shorthand is the four Ds: dysphagia, drooling, dysphonia and distress.</p>\n"
 "<h2>The rules</h2>\n"
 "<ul><li><b>Do not examine the throat with a tongue depressor</b> if epiglottitis is suspected, particularly in a child. It can precipitate complete obstruction.</li>"
 "<li><b>Do not lie the patient flat.</b> Let them sit in whatever position they have chosen.</li>"
 "<li><b>Keep the child with a parent and keep them calm.</b> Distress worsens obstruction.</li>"
 "<li><b>Do not send them off to radiology unaccompanied.</b> The lateral neck X-ray showing a swollen thumbprint epiglottis is a historical sign, not a priority: the diagnosis is clinical and imaging delays definitive airway assessment.</li>"
 "<li><b>Call for senior anaesthetic and ENT help early,</b> before the airway is lost. The examination that confirms it, flexible nasendoscopy, is done by someone able to secure the airway immediately.</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Airway first,</b> in theatre or a setting prepared for a surgical airway. Around 1 in 6 adults in one large series required intubation or tracheostomy.</li>"
 "<li><b>Intravenous antibiotics,</b> typically a third-generation cephalosporin such as ceftriaxone, with cover for staphylococci where indicated</li>"
 "<li><b>Corticosteroids</b> are commonly given to reduce swelling, though the evidence is limited</li>"
 "<li><b>Nebulised adrenaline</b> as a temporising measure in deterioration</li>"
 "<li><b>Drainage</b> of an epiglottic abscess if one has formed, which is a predictor of needing airway intervention</li>"
 "<li><b>Antibiotic prophylaxis for household contacts</b> where Hib is confirmed, and checking immunisation status</li></ul>\n"
 "<p>Smoking and hypersalivation at presentation also predict the need for airway intervention, alongside the presence of an abscess.</p>\n"
 "<h2>Call an ambulance if someone</h2>\n"
 "<ul><li>Has a severe sore throat with drooling or an inability to swallow their own saliva</li>"
 "<li>Has a muffled voice and difficulty breathing</li>"
 "<li>Is sitting forward, refusing to lie down, and struggling for breath</li>"
 "<li>Has noisy breathing with a sore throat, at any age</li></ul>\n"
 "<p>Do not try to look in their throat while waiting. Keep them sitting up and calm.</p>\n",
 [("What is epiglottitis?", "Infection and swelling of the epiglottis, the flap that covers the airway during swallowing. It can block breathing within hours and is a medical emergency."),
  ("What are the symptoms?", "Severe sore throat and pain on swallowing out of proportion to how the throat looks, a muffled voice, drooling, sitting forward and, late on, noisy breathing."),
  ("Why not look in the throat?", "Using a tongue depressor can precipitate complete airway obstruction, particularly in children. The diagnosis is clinical, confirmed by a specialist able to secure the airway."),
  ("Is epiglottitis still a children's disease?", "Rarely. The Hib vaccine nearly eliminated paediatric cases, and most cases are now in adults in their forties and fifties."),
  ("How is it treated?", "By securing the airway first, in a setting prepared for a surgical airway, then intravenous antibiotics such as ceftriaxone, often with steroids."),
  ("Can anything other than infection cause it?", "Yes. Thermal injury from hot food or drink, caustic ingestion, inhaled drugs and angioedema can all produce the same swelling.")],
 [],
 [EPI],
 [("Sore throat", "/sore-throat/"), ("Croup", "/croup/"), ("Fever in children", "/fever-in-children/")],
 groups=["Ears and nose", "Lungs and breathing"],
 blurb="A sore throat that hurts far more than it looks, with drooling and a muffled voice: do not look in the throat.",
 search="epiglottitis supraglottitis Haemophilus influenzae type b Hib vaccine drooling muffled voice tripod position stridor thumbprint sign airway emergency")

fact("acute-angle-closure-glaucoma", "Acute Angle-Closure Glaucoma: A Red Eye That Can Blind by Morning",
 "Acute angle-closure glaucoma explained: a painful red eye with a fixed mid-dilated pupil, haloes around lights, vomiting that misleads, and the medicines that can set it off.",
 "Acute angle-closure glaucoma", "Acute angle-closure glaucoma",
 "The drainage angle of the eye closes, pressure inside the eye rises steeply within hours, and the optic nerve begins to die. It presents as a severely painful red eye with blurred vision and haloes, often with headache and vomiting that send people down entirely the wrong diagnostic path.",
 "<h2>What happens</h2>\n"
 "<p>Fluid, the aqueous humour, is made behind the iris and drains through the trabecular meshwork in the angle where iris meets cornea. In eyes with a naturally narrow angle, the iris can press against the lens, blocking flow through the pupil. Pressure builds behind the iris, which bows forward and seals the drainage angle completely. This is pupillary block, the commonest mechanism.</p>\n"
 "<p>Intraocular pressure, normally 10 to 21 mmHg, can reach 50 or 70. At that pressure the optic nerve head is starved of blood and the cornea becomes waterlogged and cloudy.</p>\n"
 "<h2>Who is at risk</h2>\n"
 "<ul><li><b>Long-sighted people,</b> who have shorter eyes with shallower anterior chambers</li>"
 "<li><b>Older people,</b> as the lens thickens with age and pushes the iris forward</li>"
 "<li><b>Women,</b> around three times more often than men</li>"
 "<li><b>East and South-East Asian ancestry,</b> where angle closure is substantially more common</li>"
 "<li><b>Family history</b> of angle closure</li></ul>\n"
 "<h2>Symptoms</h2>\n"
 "<ul><li><b>Severe aching pain</b> in and around one eye</li>"
 "<li><b>Blurred vision</b> and <b>coloured haloes around lights,</b> from corneal oedema. The haloes are a very useful symptom to ask about.</li>"
 "<li><b>Red eye,</b> with redness most marked around the cornea</li>"
 "<li><b>A fixed, mid-dilated, oval pupil</b> that does not react to light</li>"
 "<li><b>A hazy, steamy cornea</b></li>"
 "<li><b>A rock-hard eye</b> on gentle comparison with the other side through closed lids</li>"
 "<li><b>Headache, nausea and vomiting,</b> which commonly dominate the presentation and lead to assessments for migraine, abdominal illness or intracranial pathology while the eye is overlooked</li></ul>\n"
 "<p>Episodes often start in the evening or in dim surroundings, such as a cinema, when the pupil is mid-dilated, which is the worst position for pupillary block.</p>\n"
 "<h2>Medicines that can trigger it</h2>\n"
 "<p>Anything that dilates the pupil or pushes the lens forward, in a susceptible eye:</p>\n"
 "<ul><li>Anticholinergics: oxybutynin, hyoscine, some antihistamines, tricyclic antidepressants</li>"
 "<li>Sympathomimetics: nebulised salbutamol and ipratropium reaching the eye, decongestants</li>"
 "<li>Some antidepressants and antipsychotics</li>"
 "<li>Topiramate, which causes a different mechanism of angle closure through ciliary body swelling, often in both eyes and in younger people</li>"
 "<li>Dilating drops used for retinal examination, occasionally</li></ul>\n"
 "<p>This is the reason for the warning on so many product information leaflets about glaucoma. It applies to narrow-angle glaucoma, not to the far commoner open-angle type.</p>\n"
 "<h2>Treatment</h2>\n"
 "<p>This is a same-day emergency. Treatment starts on suspicion and ophthalmology is contacted immediately.</p>\n"
 "<ul><li><b>Medical lowering of pressure:</b> acetazolamide, topical beta blocker, alpha agonist and steroid drops, and pilocarpine to constrict the pupil and pull the iris out of the angle, which works poorly until the pressure has come down</li>"
 "<li><b>Lying flat,</b> which lets the lens fall back slightly</li>"
 "<li><b>Analgesia and antiemetics,</b> because vomiting raises pressure further</li>"
 "<li><b>Laser peripheral iridotomy,</b> a small hole in the peripheral iris that creates a permanent bypass. This is the definitive treatment, and it is performed on the other eye too, because that eye has the same anatomy and a high risk of a future attack.</li>"
 "<li><b>Lens extraction</b> is increasingly used as a primary treatment, since removing the thickened lens deepens the angle</li></ul>\n"
 "<h2>Go to an emergency department or eye clinic immediately if</h2>\n"
 "<ul><li>One eye is painful and red with blurred vision</li>"
 "<li>You see coloured rings or haloes around lights</li>"
 "<li>You have a severe one-sided headache with a red eye, nausea or vomiting</li>"
 "<li>Your pupil looks oval or is not reacting</li></ul>\n"
 "<p>Sight lost to a delayed presentation does not come back.</p>\n",
 [("What is acute angle-closure glaucoma?", "A sudden blockage of fluid drainage inside the eye, causing the pressure to rise steeply within hours and damaging the optic nerve. It is an emergency."),
  ("What does it feel like?", "Severe aching pain in one eye with blurred vision, coloured haloes around lights, a red eye and often headache, nausea and vomiting."),
  ("Why do people get sent for the wrong tests?", "Because the headache and vomiting often dominate, so people are assessed for migraine, abdominal illness or a brain problem while the eye is overlooked."),
  ("Which medicines can trigger it?", "Anticholinergics such as oxybutynin and some antihistamines, sympathomimetics, some antidepressants, and topiramate. The risk applies to narrow angles, not to common open-angle glaucoma."),
  ("How is it treated?", "Pressure-lowering drops and tablets immediately, then laser peripheral iridotomy to create a permanent drainage bypass. The other eye is usually treated too."),
  ("Why treat the other eye?", "Because it has the same anatomy and a high risk of a future attack, so a preventive iridotomy is done before anything happens.")],
 [],
 [AACG],
 [("Conjunctivitis", "/conjunctivitis/"), ("Corneal abrasion", "/corneal-abrasion/"), ("Dry eye", "/dry-eye/")],
 groups=["Other", "Brain and nerves"],
 blurb="A painful red eye with haloes and a fixed oval pupil, often with vomiting that sends everyone the wrong way.",
 search="acute angle closure glaucoma red eye haloes mid-dilated pupil intraocular pressure pupillary block acetazolamide pilocarpine laser peripheral iridotomy topiramate")
