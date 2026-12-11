# Dxtective answers without fact sheets, batch A (11 Dec 2026).
# Run: python3 _scripts/gen_sheets.py _scripts/sheets/dx_dec26a.py
WHO = ("WHO: Nipah virus", "https://www.who.int/news-room/fact-sheets/detail/nipah-virus")
CDC = ("CDC: Nipah virus (NiV)", "https://www.cdc.gov/nipah-virus/about/index.html")
ANG = ("Ang BSP, Lim TCC, Wang L. Nipah virus infection. J Clin Microbiol 2018;56:e01875-17", "https://doi.org/10.1128/JCM.01875-17")
ADI = ("Aditi, Shariff M. Nipah virus infection: a review. Epidemiol Infect 2019;147:e95", "https://doi.org/10.1017/S0950268819000086")
FAU = ("Faus-Cotino J, Reina G, Pueyo J. Nipah virus: a multidimensional update. Viruses 2024;16:179", "https://doi.org/10.3390/v16020179")
HEN = ("Australian Government Department of Agriculture: Hendra virus", "https://www.agriculture.gov.au/biosecurity-trade/pests-diseases-weeds/animal/hendra-virus")
QLD = ("Queensland Health: Hendra virus infection", "https://www.health.qld.gov.au/clinical-practice/guidelines-procedures/diseases-infection/diseases/hendra-virus")

fact("nipah-virus", "Nipah Virus: The Bat Virus That Kills Most People It Infects",
 "Nipah virus explained: a bat-borne paramyxovirus causing encephalitis with a 40 to 75 per cent death rate, spread by pigs, raw date palm sap and person-to-person contact, and its Australian cousin Hendra virus.",
 "Nipah virus", "Nipah virus",
 "Nipah virus is a bat-borne virus that causes a rapidly progressive brain infection. Between 40 and 75 out of every 100 people infected die, there is no licensed treatment or vaccine, and it is on the World Health Organization’s short list of pathogens most likely to cause the next epidemic. Its close relative, Hendra virus, lives in Australian flying foxes.",
 "<h2>Where it came from</h2>\n"
 "<p>In late 1998 pig farmers in peninsular Malaysia began turning up with fever and encephalitis. It was assumed to be Japanese encephalitis, so the response was mosquito spraying and vaccination, and it did not work. The outbreak was eventually traced to a new paramyxovirus, named after Kampung Sungai Nipah, the village where the first isolate was taken. Containing it required culling more than a million pigs. There were 265 human cases and 105 deaths, and Malaysia has had none since 1999.</p>\n"
 "<p>The reservoir turned out to be fruit bats of the genus <i>Pteropus</i>, the flying foxes. Orchards planted around piggeries brought bats and pigs together: bats dropped part-eaten fruit, pigs ate it, and the virus amplified in the pigs before reaching the farmers.</p>\n"
 "<h2>How people catch it</h2>\n"
 "<ul><li><b>Through an animal host.</b> The Malaysian pattern: bat to pig to human, through close contact with sick pigs.</li>"
 "<li><b>Raw date palm sap.</b> The Bangladesh pattern, and the commonest route today. Sap is collected overnight in open clay pots tied to the tree; bats drink from the pots and contaminate the sap, which is then drunk fresh and unpasteurised.</li>"
 "<li><b>Person to person.</b> Through respiratory secretions, saliva and urine, mainly to family members and health workers caring for someone severely ill. This does not happen in the Malaysian strain but is well documented in Bangladesh and India.</li>"
 "<li><b>Not by mosquitoes</b>, and not from eating cooked meat.</li></ul>\n"
 "<h2>What the illness looks like</h2>\n"
 "<p>Incubation is usually 4 to 14 days. It starts as fever, headache, muscle aches, sore throat and vomiting, then moves to the brain over a day or two:</p>\n"
 "<ul><li><b>Drowsiness, confusion and coma</b>, often progressing within 24 to 48 hours</li>"
 "<li><b>Brainstem signs:</b> abnormal pupils, abnormal eye movements, a vasomotor storm of high blood pressure and fast heart rate</li>"
 "<li><b>Segmental myoclonus:</b> rhythmic jerking of the neck, shoulder or diaphragm muscles, a distinctive finding in this infection</li>"
 "<li><b>Absent reflexes and limb weakness</b></li>"
 "<li><b>Severe breathing trouble</b> in the Bangladesh and India strain, which gives a pneumonia-like picture as well as encephalitis</li></ul>\n"
 "<p>MRI shows scattered small lesions through the white matter, a pattern that reflects infection of the small blood vessels rather than one territory of brain.</p>\n"
 "<h2>The part worth knowing</h2>\n"
 "<p>Around 1 in 5 survivors is left with lasting neurological problems: personality change, seizures or cognitive difficulty. More unusually, the virus can hide and come back. <b>Relapsed and late-onset encephalitis</b> has appeared months and in some cases years after the first illness, or after an infection that caused no brain symptoms at all. That delayed form behaves differently from the first illness, with lesions in the grey matter rather than scattered through the white.</p>\n"
 "<h2>Treatment</h2>\n"
 "<p>There is no approved antiviral and no licensed human vaccine. Care is supportive, in intensive care where that is available, with strict infection control because of person-to-person spread.</p>\n"
 "<ul><li><b>Ribavirin</b> was used in the Malaysian outbreak and appeared to reduce deaths, but the comparison was not randomised and the benefit is unproven.</li>"
 "<li><b>m102.4</b>, a monoclonal antibody against the viral attachment protein, has been given on compassionate grounds to people exposed to Hendra and Nipah, and has reached early human trials.</li>"
 "<li><b>Vaccines</b> against the henipavirus G protein are in development, and a horse vaccine against Hendra virus has been licensed in Australia since 2012.</li></ul>\n"
 "<h2>The Australian connection</h2>\n"
 "<p>Nipah has never been recorded in Australia, but its closest relative has. <b>Hendra virus</b> was identified in the Brisbane suburb of Hendra in 1994 after an outbreak that killed 14 racehorses and their trainer. It lives in the same flying foxes, spills over into horses, and reaches people through close contact with sick horses, usually when their secretions are handled without protection. Human cases are very rare, with seven recorded and four deaths, but the pattern is the same: a bat virus using a domestic animal as a stepping stone.</p>\n"
 "<p>This is why the horse vaccine matters, and why vets handling a horse with unexplained fever and neurological or respiratory signs in eastern Australia treat it as a possible Hendra case until proven otherwise.</p>\n"
 "<h2>If you are travelling</h2>\n"
 "<ul><li>Do not drink raw date palm sap, palm wine or other unpasteurised sap in Bangladesh, eastern India or neighbouring areas</li>"
 "<li>Avoid fruit that has been part-eaten or found on the ground where flying foxes feed</li>"
 "<li>Avoid contact with sick pigs and with bat roosts</li>"
 "<li>If you develop fever and confusion within three weeks of returning from an affected area, seek medical care and say where you have been</li></ul>\n",
 [("What is Nipah virus?", "A bat-borne paramyxovirus that causes a rapidly progressive encephalitis, often with severe breathing trouble. It was first identified in Malaysia in 1998 and now causes near-annual outbreaks in Bangladesh and periodic outbreaks in India."),
  ("How deadly is Nipah virus?", "Between 40 and 75 out of every 100 people infected die, varying by outbreak and by how much intensive care is available. About 1 in 5 survivors has lasting neurological problems."),
  ("How does Nipah virus spread?", "From fruit bats, either directly through raw date palm sap contaminated by bats, or through an intermediate animal such as pigs. It also spreads person to person through respiratory secretions and saliva, mainly to carers and family."),
  ("Is there a vaccine or treatment for Nipah virus?", "Not for humans. Care is supportive. Ribavirin and the monoclonal antibody m102.4 have been used but are unproven, and vaccines are still in development. A Hendra virus vaccine for horses has been available in Australia since 2012."),
  ("Is Nipah virus in Australia?", "No. Its close relative Hendra virus is, living in Australian flying foxes and spilling over into horses and occasionally the people handling them."),
  ("What are the first symptoms of Nipah virus?", "Fever, headache, muscle aches, sore throat and vomiting, usually 4 to 14 days after exposure, followed within a day or two by drowsiness, confusion and coma.")],
 [("WHO Nipah virus fact sheet", WHO[1], "Global situation, transmission and outbreak response"),
  ("Queensland Health: Hendra virus", QLD[1], "The Australian henipavirus, for horse owners and vets")],
 [WHO, CDC, ANG, ADI, FAU, HEN, QLD],
 [("Bird flu", "/bird-flu/"), ("Measles", "/measles/"), ("Travel vaccines", "/travel-vaccines/"), ("Rare conditions", "/rare-conditions/")],
 groups=["Infections", "Travel and outdoors"],
 blurb="A bat-borne brain infection that kills 40 to 75 per cent of those it infects, with no vaccine and an Australian cousin in Hendra virus.",
 search="Nipah virus NiV henipavirus encephalitis Pteropus flying fox date palm sap Hendra Malaysia Bangladesh Kerala paramyxovirus")
