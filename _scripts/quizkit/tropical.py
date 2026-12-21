# -*- coding: utf-8 -*-
# Tropical medicine quiz (21 Dec 2026): the January theme in one sitting. 20 questions rather than the
# usual 12, because it is a recap of a whole month's arc, not a single condition. Easy to hard.
from anat import Q
from conds import C

ADV = ("Is this quiz medical advice?", "No. It\u2019s general education. See your GP about your own symptoms, or before you travel.")

CTA = ('<p class="qk-cta"><b>Want more?</b> Browse the <a href="/tropical/">tropical medicine hub</a>, '
       'then try today\u2019s <a href="/toxiquest/">Toxiquest</a> poisoning case.</p>')

TROP = C("tropical-medicine", "Tropical Medicine", "\U0001F334",
    "Free tropical medicine quiz: 20 questions on malaria, dengue, melioidosis, Irukandji, ciguatera, schistosomiasis, cholera and travel fever.",
    "Twenty questions on the diseases of hot places, easy to hard: the fevers that come home in the luggage, the stings on the reef, and the one diagnosis you never want to miss.",
    [
        Q("A traveller returns from Bali with a fever. What must be excluded first?", "Malaria", ["Dengue fever", "Typhoid", "Influenza"],
          "Any fever within twelve months of the tropics is malaria until a blood film says otherwise \u2014 however well the person looks, and even if they took prophylaxis."),
        Q("Which mosquito-borne illness is nicknamed \u2018break-bone fever\u2019?", "Dengue", ["Malaria", "Ross River virus", "Yellow fever"],
          "For the severe muscle and joint pain. The fever often dips and then returns, and it is the second infection with a different strain that carries the risk of severe dengue."),
        Q("What is the single most effective way to avoid most tropical infections?", "Avoiding mosquito bites", ["Taking antibiotics before travel", "Avoiding air conditioning", "Drinking bottled water only"],
          "Repellent, long sleeves at dusk and dawn, and a treated net cover malaria, dengue, chikungunya, Japanese encephalitis and Zika at once."),
        Q("Which test diagnoses malaria?", "A thick and thin blood film, or a rapid antigen test", ["A throat swab", "A stool culture", "A chest X-ray"],
          "A single negative film does not exclude it. Guidance is to repeat at 12 to 24 hours and again, up to three times, if suspicion remains."),
        Q("Dengue is spread by a mosquito that bites mainly when?", "During the day, especially early morning and late afternoon", ["Only at night", "Only at midnight", "Only indoors after dark"],
          "<i>Aedes aegypti</i> is a daytime biter, which is why night-time nets alone do not protect against dengue."),
        Q("Which medicine should be avoided in suspected dengue?", "Aspirin and other non-steroidal anti-inflammatories", ["Paracetamol", "Oral rehydration solution", "Antihistamines"],
          "They increase bleeding risk when platelets are falling. Paracetamol and fluids are the mainstay."),
        Q("Irukandji syndrome typically begins how long after the sting?", "About 20 to 40 minutes later", ["Instantly", "The next day", "A week later"],
          "The sting itself is often barely noticed. Then comes severe back and abdominal pain, sweating, vomiting, a sense of impending doom, and sometimes dangerous hypertension."),
        Q("Ciguatera poisoning characteristically causes which odd symptom?", "Reversal of hot and cold sensation", ["Loss of smell", "Yellow vision", "Ringing in one ear only"],
          "Cold objects feel burning. It follows eating large reef fish \u2014 coral trout, barracuda, mackerel \u2014 and symptoms can last months."),
        Q("Melioidosis is caught mainly from what?", "Soil and surface water in the wet season", ["Mosquito bites", "Raw shellfish", "Person-to-person spread"],
          "<i>Burkholderia pseudomallei</i> lives in Top End soil. Cases cluster after heavy rain, especially in people with diabetes, kidney disease or heavy alcohol use."),
        Q("Which illness classically causes fever with a relatively slow pulse?", "Typhoid", ["Dengue", "Malaria", "Cholera"],
          "Faget\u2019s sign. Typhoid also tends to cause constipation rather than diarrhoea early on, which catches people out."),
        Q("How is schistosomiasis caught?", "Larvae burrow through skin during contact with fresh water", ["Eating undercooked pork", "A mosquito bite", "Breathing contaminated dust"],
          "A single swim, wade or river crossing in Africa, Asia or South America is enough. Chlorinated pools and the sea are safe."),
        Q("What is the mainstay of cholera treatment?", "Rehydration, oral or intravenous", ["Antibiotics alone", "Anti-diarrhoeal tablets", "Bed rest and fasting"],
          "Oral rehydration solution drops mortality from around half to under one per cent. Antibiotics shorten the illness but fluid is what saves the life."),
        Q("Which blood abnormality should prompt a search for a parasite in a returned traveller?", "A raised eosinophil count", ["A raised white cell count alone", "A low platelet count alone", "A raised bilirubin"],
          "Eosinophilia points to helminths: schistosomiasis, strongyloidiasis, filariasis, hookworm. It is the commonest trigger for parasite screening."),
        Q("Why is strongyloidiasis dangerous in someone given steroids?", "The worm can multiply uncontrollably, causing a fatal hyperinfection", ["Steroids make the itch worse", "It becomes resistant to treatment", "It stops the worm being detected"],
          "The parasite can persist for decades after exposure. Screening before immunosuppression is standard for anyone with a tropical or remote Australian history."),
        Q("Leptospirosis is typically caught how?", "Contact with water or mud contaminated by animal urine", ["Eating reef fish", "A tick bite", "Inhaling bat droppings"],
          "Flooding, farming, abattoir work and adventure racing. Fever with severe calf tenderness and red eyes is the classic picture."),
        Q("Which is true of Japanese encephalitis in Australia?", "It has been detected in piggeries and waterbird areas in several states", ["It has never been found in Australia", "It only occurs overseas", "It is spread person to person"],
          "Cases emerged across the Murray-Darling basin from 2022. A vaccine exists and is recommended for some rural workers and travellers."),
        Q("Heatstroke is distinguished from heat exhaustion by what?", "Altered mental state with a core temperature usually above 40\u00b0C", ["Heavy sweating", "Muscle cramps", "Thirst"],
          "Confusion, agitation, seizures or collapse. Cool first, transport second: immediate cold-water immersion saves lives."),
        Q("What is the correct first aid for a suspected box jellyfish sting in Australia?", "Douse with vinegar for 30 seconds, then call 000", ["Rinse with fresh water", "Apply ice directly", "Rub the area with sand"],
          "Vinegar stops undischarged stinging cells firing. Fresh water and rubbing make them fire. Antivenom and resuscitation may be needed."),
        Q("A traveller has watery diarrhoea for three weeks with bloating and foul wind. What is most likely?", "Giardiasis", ["Enterotoxigenic E. coli", "Norovirus", "Cholera"],
          "Bacterial traveller\u2019s diarrhoea settles in days. Beyond two weeks, protozoa \u2014 <i>Giardia</i>, <i>Cryptosporidium</i>, <i>Entamoeba</i> \u2014 move up the list."),
        Q("World Neglected Tropical Diseases Day falls on which date?", "30 January", ["1 March", "25 April", "28 July"],
          "It marks the 2012 London Declaration. World Leprosy Day follows on the last Sunday in January, and World Malaria Day is 25 April."),
    ],
    [("Which tropical disease kills the most people?", "Malaria, by a wide margin \u2014 over half a million deaths a year, most of them children in sub-Saharan Africa."),
     ("Do I still need a malaria test if I took tablets?", "Yes. No prophylaxis is completely protective, and taking tablets is not a reason to skip a blood film in a febrile returned traveller."),
     ("How long after travel can tropical illness appear?", "Dengue within two weeks, malaria usually within three months but occasionally up to a year, and schistosomiasis or strongyloidiasis years later."),
     ADV], CTA)

TROPICAL = [TROP]
