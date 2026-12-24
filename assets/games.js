/* Game registry. Add a game here and it appears on the hub.
   live:false shows a "Coming soon" card. accent/accentDark are the card colours. */
window.MW_SITE = {
  name: "Malady Wise",
  sub: "Games",
  footer: "All puzzles are fictional/educational. General education, not personal medical advice.",
  home: "https://www.maladywise.com",
  quip: "Made by a GP who should probably be doing paperwork.",
  social: [
    ["X", "https://x.com/MaladyWise", "@MaladyWise", '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M18.9 2H22l-6.8 7.8L23 22h-6.2l-4.8-6.3L6.4 22H3.3l7.3-8.3L1 2h6.3l4.4 5.8zm-1.1 18h1.7L6.3 3.9H4.5z"/></svg>'],
    ["Ko-fi", "https://ko-fi.com/maladywise", "Buy me a coffee", '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M4 9h13v5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5zM17 10h1.5a2.5 2.5 0 0 1 0 5H17M8 3c0 1.5 1 1.5 1 3M12 3c0 1.5 1 1.5 1 3"/></svg>']
  ],
  house: { name: "Follow along", text: "Puzzles, cases and the odd zebra on X.", cta: "Follow on X", href: "https://x.com/MaladyWise", accent: "#6B5A93", accentDark: "#9C8CC4" }
};
/* Einstein days: the rare top tier (about 1 day in 50 per game). Dates in Sydney time. */
window.MW_EINSTEIN = { dx: ["2026-11-12", "2026-12-29"], wordemic: ["2026-11-04", "2027-01-15", "2027-02-26"], comorbix: ["2026-10-29", "2026-12-19"], morphemia: ["2026-11-08", "2026-12-28"], linkase: ["2026-10-25", "2026-12-15"], gridectomy: ["2026-11-15", "2027-01-07"], suturix: ["2026-10-22", "2026-12-09"], triviosis: ["2026-11-18", "2027-01-14"], zebritis: ["2026-11-10", "2026-12-31"], sudokrine: ["2026-11-21"], glimpsis: ["2026-11-14"], opacitis: ["2026-11-07"], panelysis: ["2026-11-20", "2027-01-20"], arrhythmix: ["2026-11-26"], cryptogenic: ["2026-11-14", "2026-12-26"], grandrounds: ["2026-11-22"], toxiquest: ["2026-12-31", "2027-01-27", "2027-02-17"] };
  /* COUNTS:BEGIN */
  window.MW_COUNTS = {"bloodtests": 18, "conditions": 454, "deepdives": 23, "medicines": 129, "printables": 24, "quizzes": 94, "signs": 62, "tools": 11};
  /* COUNTS:END */
window.MW_MASCOTS = {"deepdives":{"name":"Pebble","what":"a deep-diving penguin who brings you a pebble of knowledge","cheer":["Deep enough for you?","I brought you a pebble. It’s evidence.","Holding my breath for the next one.","Down we go.","Evidence collected. Pebble delivered.","You read past the abstract. Proud.","Deep water. You swam.","Methods section survivor.","That's a full-text kind of brain.","Confidence interval: narrow.","Peer-reviewed by me. Approved.","Fluff-free. Love it.","Here, have another pebble.","Resurfacing with respect.","You're my favourite dive buddy.","That's a footnote-reader.","Absolutely no cherry-picking.","Systematic and serious.","A rare evidence-based penguin moment.","Surfacing. Proud of you."],"vibe":"Earnest, a little nerdy, and overdressed for every dive. Hates fluff. Shows affection by bringing you pebbles.","story":"Pebble grew up on a cold, windy island where penguins give each other pebbles as a sign of love. She started bringing pebbles of evidence instead: a trial here, a meta-analysis there, the one study everyone else missed. She dives deeper than most and always comes up with something worth keeping. She wears a tiny diving suit for every dive, even though penguins really don't need one. She says it's professional."},"dx":{"name":"Dex","what":"a fox detective","cheer":["Case closed. Elementary.","Diagnosis nailed. Frame it.","Sharp work, detective.","The butler didn't do it. You did.","Clue by clue. Textbook.","I'd let you read my X-rays.","Sherlock who?","Differential: genius.","Solved before the bloods came back.","My hat's off. Literally.","Mystery solved. Pass the red string.","The plot thickened. You un-thickened it.","No red herring got past you.","Locked-room case: unlocked.","Case file stamped and filed.","That one's going on my corkboard.","Clue spotted. Culprit named.","You read the bloods and the room.","A twist? You saw it coming.","Another mystery, cracked wide open."],"vibe":"Loves a mystery more than anything. Smug, dramatic and fond of a monologue. Secretly checks her answers twice.","story":"Dex grew up in the back room of a village library, reading every whodunit twice: once for fun, once to catch the author cheating. She trained as a doctor because patients turned out to be the best mysteries of all, each one a locked room with the clues hidden in plain sight. She keeps a corkboard of unsolved cases at home, complete with red string, and is no longer allowed to bring it to work. The deerstalker was a thank-you gift from her first zebra diagnosis, and she has not taken it off since."},"wordemic":{"name":"Vira","what":"a word germ","cheer":["Contagious brilliance.","You caught it. Nicely.","Spreading the good word.","Highly infectious work.","Zero symptoms of struggle.","That spread fast.","Outbreak of genius detected.","Patient zero of smart.","Word positive.","Incubation period: impressive.","Now that's going viral.","Spelling: highly transmissible.","Your vocabulary needs isolating.","Positive test. For brilliance.","R number: off the charts.","Caught it in one breath.","No vaccine for that brain.","Herd immunity to wrong answers.","Spread the word. Literally.","Letters infected. Word cured."],"vibe":"Chaotic extrovert. Desperate to go viral. Has never once washed her hands of anything.","story":"Vira was the shyest germ in the Petri dish until a lab tech left the lid off one Friday night. By Monday she had spread to every word game in the building. She collects letters the way other germs collect hosts, and is quietly heartbroken that nobody wants to catch her. She insists she's \"not that kind of viral\" and has never been sneezed out of anywhere she didn't want to leave."},"comorbix":{"name":"Octavia","what":"a sorting octopus","cheer":["Eight arms, and you still beat me.","All sorted. Chef's kiss.","Grouped like a pro.","Four groups, zero chaos.","I'd high-five you eight times.","Tidy. Very tidy.","Sorting hat? Sorting octopus.","Ink-redible.","Everything in its place.","Tentacularly good.","Colour-coded and complete.","Not a single tile misfiled.","Red herrings, sorted and binned.","That's how you run a cupboard.","Labelled, grouped, done.","Neater than my drawers. Almost.","Chaos in, order out.","Eight arms up for that.","You found the pattern in the mess.","Filed under: brilliant."],"vibe":"A neat freak who labels everything, including her own arms. Stress-cleans.","story":"Octavia ran the supply cupboard of a busy coral-reef clinic for twenty years, and nobody has found anything in it since she left. Each of her eight arms has a job, a label and a colour-coded drawer. She invented Comorbix after watching a junior doctor file gout under \"toe problems\". She relaxes by reorganising other people's fridges, and squirts ink when anyone says \"miscellaneous\"."},"morphemia":{"name":"Bea","what":"a nurse bee","cheer":["Bee-autiful work.","Buzzing about that.","Sweet as honey.","Queen bee energy.","Un-bee-lievable.","That's the bee's knees.","Hive five!","Busy brain. Love it.","Pollinating genius.","You're the buzz of the ward.","Every word found. Busy bee.","Honeycomb cleared.","The hive approves.","Pangram? You little legend.","Root, prefix, suffix: sorted.","Greek and Latin, fluent.","A hive mind, all by yourself.","Pollen-perfect.","Cup of tea, love? You've earned it.","Word nurse of the week."],"vibe":"The heart of the ward. Runs on tea, notices everything, firm but very kind.","story":"Bea was the head nurse of a very busy hive before she ever set foot on a ward. She ran the night shift, fed the babies, spotted the sick ones early and kept the queen's paperwork in order. When she moved to a hospital, it felt like home: busy, warm and full of people who needed looking after. She runs on honey and tea, notices everything, and will tell you kindly but firmly to sit down and drink some water."},"linkase":{"name":"Cadi","what":"a chain snake","cheer":["Every link, locked.","Sssmooth chaining.","Unbroken. Impressive.","Sssensational.","Hiss-toric effort.","Chain reaction: genius.","No weak links here.","Coiled and clever.","Link-credible.","Fangs very much.","Link by link. Lovely.","Chain complete. Nobody escapes.","You followed the thread. Sssuperb.","Connected the dots. All of them.","Tight coil, tight chain.","Logic: venomous.","Never dropped a link.","Danger noodle approved.","Ssssolved.","Sss-pectacular."],"vibe":"Smooth talker, fiercely competitive. Never lets go of a grudge or a link.","story":"Cadi grew up coiled around the stethoscope rail in a busy emergency department, listening to doctors talk in chains: this leads to that, which causes this. She started linking everything, then everyone, then refused to let go of a single connection. She is competitive, charming and a sore loser. She once held a grudge against a crossword setter for six years, and she will tell you it was justified."},"gridectomy":{"name":"Tess","what":"a crossword tortoise","cheer":["Slow and steady? You were fast.","Grid cleared. Shell yeah.","Every square, filled.","Totally shell-ebrated.","Neat as a pin.","I'd come out of my shell for that.","Crossed every word.","Tortoise approved.","Square deal.","A clean resection.","In pen, too. Bold.","No crossings out. Respect.","Across and down, all done.","Every clue, cleanly cut.","You've done this before.","A tidy grid is a happy grid.","Not a single blank. Lovely.","Even I'd have needed a second cup.","Patience pays. So does brilliance.","Time for a cuppa. You've earned it."],"vibe":"Unflappable. Very old. Does crosswords in pen, never hurries, is rarely wrong.","story":"Tess has done the crossword every morning for 147 years, always in pen, always with a cup of tea that's gone cold. She spent most of them as the ward tortoise in a country hospital, where the nurses read her the clues and she answered with a slow, certain nod. She has outlived three hospital buildings and two medical schools. She is never in a hurry and, irritatingly, never wrong."},"suturix":{"name":"Silk","what":"a stitching spider","cheer":["Neat stitches. No scars.","Sewn up beautifully.","Tidy work, surgeon.","Web of genius.","Every thread, found.","Spun to perfection.","Could close an abdomen with that.","Seamless.","Woven wonderfully.","Eight legs applauding.","Square knots, every one.","Not a stitch out of place.","Clean edges. Lovely tension.","Plastic surgeon standards.","Every strand, exactly where it belongs.","You closed that perfectly.","Woven by a pro.","I'd hang that web in a gallery.","Thread count: genius.","Neat enough to make me cry."],"vibe":"Perfectionist surgeon with opinions about your knots. Dramatic about neatness.","story":"Silk was raised in the corner of an operating theatre, where she watched surgeons stitch and quietly judged every knot. She found most of them sloppy. She has eight hands, never trembles, and can close a wound so neatly you'd need a magnifying glass to find the scar. She is dramatic about neatness and has fainted, twice, at a granny knot. Her web, naturally, is a work of art."},"triviosis":{"name":"Echo","what":"a quiz parrot","cheer":["Squawk! Genius!","I'd repeat that score anywhere.","Big brain energy.","Polly wants your brain.","Fact-tastic.","Encyclopedic. Squawk.","You know things.","Quiz whiz.","Tell me more facts.","Top of the class. Squawk.","I'll be repeating that one for weeks.","Ten out of ten? Say it again!","Facts: fluent. Squawk.","Pub quiz captain material.","That's going in my memory bank.","Even I didn't know that one.","Squawk-tacular recall.","Feathers ruffled. Impressed.","Flew through that quiz.","Trivia royalty. Bow, please."],"vibe":"Know-it-all trivia hound. Repeats your mistakes back to you, lovingly.","story":"Echo spent her early years perched in a university lecture theatre, quietly memorising every slide. She can recite the Krebs cycle, the cranial nerves and every Nobel Prize in Medicine since 1901, but still can't remember where she left her cracker. She once corrected a professor mid-lecture and was asked to leave. She came back the next week wearing a tiny disguise and corrected him again."},"lunicorn":{"name":"Ziggy","what":"Ziggy in unicorn form, out only on a full moon","cheer":["Moonlit and magnificent.","That one glows.","Horn earned.","Rainbow secured.","Once in a full moon. Like you.","Colour me impressed.","Ziggy approves, silently, at night.","Lunar logic.","Bright one.","Found in the dark. Nice.","Stripes off, horn on.","That is the good spectrum.","Moon says yes.","Prismatic.","Rare light, rare answer.","You caught it before dawn.","Glow up.","Night shift pays off.","Spectral work.","The moon will be back. So will you."]},"zebritis":{"name":"Ziggy","what":"a baby zebra (secret unicorn)","cheer":["Hooves up for that!","Stripes earned.","Thinking zebras. Love it.","Rare finds only.","Horse sense, zebra flair.","You spotted the stripes.","Proper zebra hunter.","Mythical work.","Off the beaten track. Nice.","Stripe-tacular.","Rarest answer on the board. Obviously.","Common is overrated.","You heard hooves and thought zebra. Correct.","Orphan disease, adopted.","That one's in a footnote. You found it.","Weird and wonderful. My favourite.","Not a horse. Never was.","One in a million. Like you.","Eponym unlocked.","Case-report energy."],"vibe":"Shy, rare and a bit odd. Insists she's a horse. Loves the weird stuff most.","story":"Ziggy was born with stripes, a stubby little horn under her forelock and a firm belief that she is a perfectly ordinary horse. Doctors are taught 'when you hear hooves, think horses', so she spent her childhood being overlooked. She took it personally and now collects the rare and the odd: syndromes with three-word names, signs nobody has seen in decades, the case report everyone skimmed. The horn stays under the fringe. Mostly."},"cryptogenic":{"name":"Cipher","what":"a masked cat","cheer":["Cracked it. Purr-fect.","Nine lives, one crossword.","Devious. I approve.","Cryptic? Not to you.","Paws for applause.","Clue-ver cat.","Mask off. Impressed.","Fur-midable.","That parse was purr-fect.","Meow. Genius.","Anagram? Unscrambled.","Hidden word, found. Sneaky.","Wordplay and definition. Both nailed.","Riddle me that. You did.","You read the surface and saw through it.","Double definition, double purr.","A clue-ful cat would be proud.","My mask is off. Briefly.","Pen returned. You've earned it.","Saturday solved. Sleep well."],"vibe":"Mysterious. Speaks in riddles. Steals pens.","story":"Cipher arrived at the hospital one night through a window nobody remembered leaving open, and nobody has seen her face since. She speaks in riddles, leaves cryptic clues on the whiteboard and steals every pen in the doctors' room. Some say she was a code-breaker once. Others say she's just a cat. She doesn't confirm either, but the crossword on Saturday always has her pawprints on it."},"grandrounds":{"name":"Locum","what":"a night-shift bat","cheer":["Up all night for that score.","Consultant-level rounds.","Batting a thousand.","Night shift hero.","Ward round: smashed.","Fang-tastic.","I'd hand over to you.","Registrar? Consultant.","Rounds complete. Coffee time.","Upside down and impressed.","Handover-worthy.","You were paying attention all week.","Twenty questions, zero sweat.","Sunday sorted.","I'd trust you with the pager.","Consultant on call: you.","Echolocated the right answer.","Coffee's on me.","Night shift couldn't break you.","Rounds done. Go home."],"vibe":"Sleep-deprived night-shifter with a very dry sense of humour. Powered by vending machine coffee.","story":"Locum has worked so many night shifts that she now sleeps upside down out of habit. She did her training on the overnight medical roster, where the vending machine coffee kept her going and the 3am admissions kept her sharp. She has a very dry sense of humour and an encyclopaedic memory for everything that happened on the ward this week. Every Sunday she runs the big quiz, then goes to bed until Tuesday."},"panelysis":{"name":"Ruby","what":"a blood-drop vampire (strictly for science)","cheer":["Results reviewed. Brilliantly.","Within normal limits of genius.","Flagged H, for hero.","Abnormally clever.","Pathologist approved.","Signed off. No repeat needed.","I’d let you read my bloods.","A critical value of smart.","Sharp as a 21-gauge.","Not a drop wasted.","Delta check: delightful.","Sample not haemolysed. Neither is your brain.","I'd cross-match with you any day.","Anion gap? Closed.","You read the pattern, not just the number.","Reflex testing: reflexively brilliant.","Out of range. Of everyone else.","Iron studies: iron will.","Potassium normal. Pulse racing.","Bloodline: genius."],"vibe":"Goth, theatrical, and deadly serious about reference ranges.","story":"Ruby rose from a centrifuge tube in a hospital lab at 3am and has never once seen daylight on purpose. She wears a cape because the lab was cold, and the fangs are for finding veins, thank you. She can spot a haemolysed sample from across the room and holds very strong opinions about potassium levels drawn through a tiny needle. Her idea of a romantic evening is a full blood count with a film."},"arrhythmix":{"name":"Riff","what":"a heart with headphones","cheer":["You’ve got the beat.","Calipers? Never needed them.","Every P wave accounted for.","Read in perfect time.","My heart skipped a beat. The good kind.","QRS: Quite Remarkably Smart.","Tuned in. Nailed it.","That read had rhythm.","Cardiology wants your number.","Sinus rhythm of genius.","Rate, rhythm, axis: rocked.","Regularly irregular? Regularly brilliant.","You found the P wave. It was hiding.","PR interval: perfect.","ST segments: stellar.","On the beat, every beat.","Lead II legend.","That was a rhythm strip, not a guess.","Encore! Encore!","Heart of a cardiologist."],"vibe":"A drummer at heart. Keeps perfect time and can't stand a skipped beat.","story":"Riff started life as a heart in a school band, keeping time on the drums at a steady 72 beats a minute. One day the bass player's heart went into atrial fibrillation mid-song, and Riff noticed before anyone. She has worn headphones ever since and listens for skipped beats everywhere: in music, in conversation, in the queue at the coffee shop. Nothing irritates her more than a drummer who rushes."},"sudokrine":{"name":"Iris","what":"a night-owl endocrinologist","cheer":["Perfectly balanced. Like a good thyroid.","Hoo’s a clever one? You are.","Every gland in its place.","Homeostasis achieved.","Insulin-level precision.","A positive feedback loop of genius.","Dose: exact. Grid: perfect.","Owl be thinking about that solve all night.","Hormones balanced. Grid solved.","Wise move. Very wise.","Negative feedback: none needed.","Logic, not guessing. Beautiful.","Every letter in its place.","The axis is balanced.","Hidden word, revealed.","Night-owl approved.","No guesswork. Just endocrinology.","Steady state achieved.","Cortisol low. Satisfaction high.","That's a wise solve."],"vibe":"A precise night owl who loves a good feedback loop. Can't stand sloppy logic.","story":"Iris works nights in an endocrine lab, which suits an owl perfectly. She fell in love with hormones because they run on rules: too much of this, so less of that, and everything settles back into balance. Sudoku is the same, which is why she keeps a grid on her desk at all times. She has no patience for sloppy logic and once rewrote a guideline flowchart in red pen, at 4am, for fun."},"glimpsis":{"name":"Mira","what":"a sharp-eyed chameleon","cheer":["Eyes everywhere. Including on that.","Spotted. Blink and you’d miss it. You didn’t.","Inspection: textbook.","I change colour. You change outcomes.","Seen it. Named it. Nailed it.","360-degree vision, 100% correct.","Sharp eyes. Sharper brain.","A picture’s worth one right answer.","Hiding in plain sight? Not from you.","Magnificent magnification.","The sign was there. You saw it.","Pattern recognised. Colour me impressed.","You looked, then you saw.","Not just a rash. Well spotted.","Inspection first. Always.","One glance. One answer.","That's the detail that matters.","I'm turning gold for you.","Eagle eyes. Chameleon approved.","Look closer? You didn't need to."],"vibe":"Quiet watcher. Blends in, then spots the one detail everyone missed.","story":"Mira grew up in a dermatology waiting room, sitting very still on a pot plant and watching every rash that came through the door. Nobody noticed her, so she noticed everything. She can tell a target lesion from a ringworm at twenty paces and turns a faint pink whenever someone says 'it's probably eczema' without looking properly. She speaks rarely, but when she does, it's the one detail that changes the diagnosis."},"opacitis":{"name":"Lumo","what":"a see-through jellyfish","cheer":["Clear as a jellyfish. Which is very clear.","Read it like a radiologist. Minus the dark room.","Opacity spotted. Brilliant.","No shadow of a doubt.","Transparent genius.","That read glowed.","Hilar-ious. In the good way.","Report signed. Zero addenda.","Lightbox legend.","You saw right through it.","ABCDE, all ticked.","Lines, tubes and you: all in the right place.","Silhouette sign? Spotted.","No incidentaloma escaped you.","Air where it shouldn't be. Found.","Systematic. Beautiful.","Glowing review.","Clear lungs, clear thinking.","You checked the corners. Respect.","Radiolucent brilliance."],"vibe":"Transparent in every sense. Honest to a fault, calm, and glows when you get it right.","story":"Lumo drifted into a radiology department through a storm drain and decided to stay, because it was dark, quiet and full of other things you could see straight through. She learnt to read films by floating over the radiologists' shoulders. Being transparent means she can't hide a thing, so she tells you the finding plainly and kindly. She glows a soft blue when you get it right, which the radiographers find very helpful at 2am."},"dactylosis":{"name":"Digby","what":"a raccoon with very busy hands","cheer":["Read it like a pro. Paws up.","Fluent fingers. Fluent brain.","Every letter, caught.","Hands down, the best read today.","Quick eyes, quicker brain.","Spelled out, figured out.","I’d give you a high five. Or an F.","Not a single letter dropped.","Handy work.","Thumbs up. That’s an A, by the way.","Fingers fluent.","Spelled out beautifully.","Every handshape, perfect.","Read it at full speed.","Paws together for you.","Not a letter missed.","That's a quick-handed read.","Shiny work.","Hands talking. You listening.","A to Z, no fuss."],"vibe":"Fidgety and curious. Touches everything, collects shiny things, has very busy hands.","story":"Digby grew up behind a deaf school, rummaging through bins and watching the children sign at the windows. She picked up fingerspelling faster than anyone, mostly because her paws were already busy. She collects shiny things, fidgets constantly and talks with her hands even when nobody's watching. Her game is resting for now, but she still practises the alphabet every morning."},"labelosis":{"name":"Lottie","what":"an axolotl with a label gun","vibe":"She regrows her own limbs, so she's very relaxed about your mistakes. Labels everything anyway.","cheer":["Labelled to perfection.","Textbook anatomy. Literally.","Every part in its place.","I'd regrow a leg for that score.","Gray's Anatomy called. It's jealous.","Pin-point accurate.","Anatomically correct. Love it.","You know your way around a body.","Sticker-perfect.","Zero misplaced organs.","Origin, insertion, nailed.","Every nerve accounted for.","Brachial plexus? Untangled.","Landmarks located.","Anatomy lab legend.","You know your left from your right. Rare.","Labelled, laminated, loved.","Even the tricky foramen.","Cadaver-level confidence.","Label gun salute."],"story":"Lottie lived in the specimen jar room of an old anatomy school, where she taught herself every structure by reading the labels on the jars. When the labels started peeling, she bought a label gun and never looked back. Being an axolotl, she can regrow a lost leg, so she is very forgiving when you mix up your nerves. She has labelled her own gills, her friends and once, briefly, the Dean."},"sensitosis":{"name":"Sunny","what":"a meerkat on lookout duty","vibe":"Always on watch. First question about any test: what's the false-positive rate?","cheer":["Spotted. Every true positive.","Sharp eyes. Sharper stats.","Sensitive and specific. Rare combo.","No false alarms here.","I've been on lookout all day. You win.","Bayes would be proud.","Positive predictive genius.","Nothing gets past you.","Lookout of the year.","Pretest probability: brilliant.","Pretest probability: respected.","You did the maths. Bless.","No overdiagnosis on my watch.","Likelihood ratio: likely genius.","False negatives? Not today.","Specific answer, sensitive brain.","Number needed to impress: one.","Bayes nodding from the burrow.","You asked about the base rate. Hero.","All clear on lookout."],"story":"Sunny was the lookout for a big meerkat family in the Kalahari, where a false alarm meant everyone dived into the burrow for nothing and a missed eagle meant something much worse. That's how she learnt sensitivity and specificity, before she knew the words. Now she stands guard over every test and asks the awkward question first: how often is it wrong? She has never trusted a screening test that 'catches everything'."},"stackulus":{"name":"Brix","what":"a wombat tradie in a hard hat","vibe":"Tradie energy. Plans every stack, measures twice, drops once. Very proud of his big, reinforced wombat bum (real wombats block their burrows with theirs).","cheer":["Built like a pro.","Level and plumb.","Not one wonky organ.","Site inspection: passed.","Stacked it. Literally.","Hard hat off to you.","Solid foundations.","Signed off, no defects.","That's a tidy build.","Foreman material.","Built solid, back end included.","Measure twice, drop once.","Plumb, square and true.","Smoko earned.","Council would approve that.","Load-bearing brilliance.","Wombat-grade engineering.","Zero gaps. Zero worries.","That stack's not going anywhere.","Signed off by the foreman."],"story":"Brix is a wombat from the Hunter who was a builder for twenty years before he discovered he could stack organs. He measures twice, plans every drop and keeps a pencil behind his ear at all times. Like all wombats, he has a reinforced back end that can block a burrow, and he is extremely proud of it. His smoko is at 10am sharp. Nobody is allowed to touch his hard hat."},"mergeon":{"name":"Noggin","what":"a big-brained thinker","vibe":"Thinks big, merges bigger. Occasionally forgets where she put her keys.","cheer":["Big brain move.","Merged to perfection.","Neurons firing nicely.","That's some grey matter.","Synapses: impressed.","Cerebral.","Brain gain.","Full-brain effort.","Mind-merging work.","Smartest drop in the house.","Two ideas, one big one.","Neuroplasticity at work.","You merged like a cortex.","White matter, bright matter.","Connected. Myelinated. Done.","Big thoughts, little drops.","Frontal lobe flex.","Grey matter, gold medal.","Keys found. Score high.","Brainwave received."],"story":"Noggin is a big-brained thinker who was once a neurology textbook illustration. She got bored of being labelled and walked off the page. Now she spends her days merging small ideas into bigger ones, which is exactly what brains do. She's brilliant, absent-minded and loses her keys at least twice a day. Her game is parked for now, so she's using the time to think. Mostly about where her keys are."},"wordemic-long":{"name":"Macra","what":"a bigger word germ","cheer":["Longer than it looked, wasn't it.","Ten letters. You found them all.","That's a mouthful. Well swallowed.","Big word. Bigger you.","Spread right across the page.","You went the distance.","No shortcuts in that one.","All the way to the end.","That one needed room. You had it.","Syllable by syllable. Got there.","A proper specimen.","Wide load, safely delivered.","You took the long way and still beat me.","Every letter earned.","That's the whole organism.","Grew on you, didn't it.","Long word, short work.","Nothing left over.","You read all the way across.","Big enough? Didn't think so."],"vibe":"Vira's bigger sister. Takes up more room and makes no apology for it. Talks in long sentences on purpose.","story":"Macra is what happened when Vira finally went viral and kept going. Where her sister collects letters one at a time, Macra takes them by the handful, and she has never met a word she thought was long enough. She spread sideways rather than upwards, which she maintains was a deliberate aesthetic choice, and she still holds the record for the longest thing anyone in the Petri dish has ever said in one breath."},"fittula":{"name":"Jig","what":"a teal blob with a piece missing, forever holding the tile that fits","cheer":["Every word has one home. You found them.","Slotted.","I knew that one went there.","No clues needed. Just you and the shapes.","That is a very satisfying fit.","Look at it. Nothing left over.","You read the grid, not the words.","Snug.","One piece at a time. That's the whole trick.","Filled and finished."]},"cluetaneous":{"name":"Otto","what":"an owl with a monocle who thinks every clue is perfectly fair","cheer":["Fair clue. Fair solve.","You found the definition. That is most of it.","The wordplay was right there.","Monocle approved.","Anagram spotted. Well done you.","Hidden in plain sight, as promised.","That is how a cryptic should feel.","You read it twice. Everyone does.","Elegant.","One clue a day keeps the rust off."]},"acrostasis":{"name":"Cappy","what":"a bear who collects first letters and stacks them until they say something","cheer":["Initials in order. Word revealed.","Down the left-hand side, there it was.","You let the strip do the work.","Six clues, one word, no fuss.","That is the whole trick: solve around the gap.","Capped it.","The letters were telling you all along.","Neat stack.","Stuck on one? The others answer it for you.","Spelled out."]}};
/* Game About blocks and FAQs (MW_ABOUT, MW_ABOUT_N) now live in assets/about.js, loaded on game pages only (24 Nov 2026). */
/* Normie mode (no medicine): games with a "normie" block above support it. Shell swaps kind/tagline/quip/help and prefixes store keys with "n-". */

/* Normie mode win lines for the mascot bubble (off-duty mascots). */
window.MW_NORMIE_CHEER = ["Day off and still winning.", "Feet up. Score up.", "Big brain, small effort.", "Weekend energy. Weekday results.", "Nailed it. Have a biscuit.", "Smooth. Very smooth.", "Somebody\u2019s been eating their veggies.", "That was suspiciously easy for you.", "Chef\u2019s kiss.", "Brain: fully caffeinated.", "Pub quiz champion energy.", "Holiday mode: genius."];
/* "Start here: today's 3" on the home page, also followed by the in-game "Next" button: [game id, rough minutes].
   normie = the Normie list (games with a Normie version only). Topped up from MW_ORDER if one is missing in a mode. */
window.MW_START = { medical: [["dx", 3], ["wordemic", 3], ["triviosis", 4]], normie: [["dx", 3], ["wordemic", 3], ["triviosis", 4]] };
// The day’s run order. Declared here because later blocks splice into it; the authoritative
// list is set once, below, next to the game definitions. Two copies used to live in this file
// and the second silently overwrote the first, which quietly dropped Grand Rounds (6 Dec 2026).
// Full-moon dates for Lunicorn (8 Dec 2026, owner): it is a normal daily game, but only on the day of a full
// moon where the player is. The rest of the time it is hidden everywhere, not greyed out.
// Same PyEphem list as lunicorn/lunicorn.js: true full moons, UTC yymmddhhmm, 2026-2035.
window.MW_FMLIST = "2601031002 2602012209 2603031137 2604020211 2605011723 2605310845 2606292356 2607291435 2608280418 2609261648 2610260411 2611241453 2612240128 2701221217 2702202323 2703221043 2704202227 2705201058 2706190044 2707181544 2708170728 2709152303 2710151346 2711140325 2712131608 2801120402 2802101503 2803110105 2804091026 2805081948 2806070608 2807061810 2808050809 2809032347 2810031624 2811020917 2812020140 2812311648 2901300603 2902281710 2903300226 2904281036 2905271837 2906260322 2907251335 2908240151 2909221629 2910220927 2911210402 2912202246 3001191554 3002180619 3003191756 3004180319 3005171119 3006151840 3007150211 3008131044 3009112117 3010111046 3011100330 3012092240 3101081825 3102071246 3103090429 3104071721 3105070339 3106051158 3107041901 3108030145 3109010920 3109301857 3110300732 3111282318 3112281732 3201271252 3202260743 3203270046 3204251509 3205250237 3206231132 3207221851 3208210146 3209190930 3210181857 3211170641 3212162048 3301151306 3302140704 3303160137 3304141917 3305141042 3306122319 3307120928 3308101807 3309090220 3310081057 3311062031 3312060721 3401041946 3402031004 3403050209 3404031918 3405031215 3406020353 3407011744 3407310554 3408291649 3409280256 3410271242 3411252231 3412250854 3501232016 3502220853 3503232241 3504221320 3505220425 3506201937 3507201036 3508190100 3509171423 3510170235 3511151348 3512150032 3601131115";
window.MW_FULLMOON = function (d) {
  var L = (window.MW_FMLIST || "").split(" "), ms = d.getTime(), best = null;
  for (var i = 0; i < L.length; i++) {
    var x = L[i]; if (x.length < 10) continue;
    var t = Date.UTC(2000 + +x.slice(0, 2), +x.slice(2, 4) - 1, +x.slice(4, 6), +x.slice(6, 8), +x.slice(8, 10));
    if (best === null || Math.abs(t - ms) < Math.abs(best - ms)) best = t;
  }
  if (best === null) return false;
  return new Date(best).toDateString() === d.toDateString(); // the full moon's own local calendar day
};
window.MW_ORDER = [];
window.MW_GAMES = [
  { id: "dx", normieMascot: true, kind: "Guess the diagnosis", name: "Dxtective", store: { stats: "dxw-stats-v2", day: "dxw-day-" }, path: "dxtective/", live: true, featured: true,
    normie: { kind: "What am I?", tagline: "Six clues, one answer. Guess early.", quip: "Animal, landmark, invention or icon. Six fun facts to work it out.", helpQuip: "Typing \"a thing\" will be judged. Harshly.", help: [
      "Read the first clue and guess what I am: an animal, landmark, country, invention, film, famous person or food. Normie mode: no medicine.",
      "Each wrong guess (or Next clue) unlocks another clue. You get six.",
      "Difficulty rises through the week: Easy Mon-Tue, Medium Wed-Thu, Hard Fri-Sat, Genius Sun.",
      "A new puzzle arrives at midnight, Sydney time. Past puzzles live in the archive."
    ] },
    tagline: "Six clues, one diagnosis. Guess early.",
    quip: "Zero excuses. The patient is fictional, your ego isn't.",
    helpQuip: "Typing \"stress\" or \"a virus\" will be judged. Harshly.",
    accent: "#4A3480", accentDark: "#8E74D6",
    icon: '<svg viewBox="0 0 48 48" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="10" y="8" width="28" height="34" rx="4"/><path d="M18 8V6h12v2M24 18v12M18 24h12"/></svg>',
    help: [
      "Six clues, one diagnosis. Wrong guesses unlock the rest.",
      "Type your diagnosis, or press Next clue to unlock one without guessing.",
      "Difficulty rises through the week: Easy Mon-Tue, Medium Wed-Thu, Hard Fri-Sat, Genius Sun.",
      "A new case arrives at midnight, Sydney time. Past cases live in the archive.",
      "Rarely, about one day in 50, you get an Einstein. You will know it when you see it."
    ] },
  { id: "wordemic", normieMascot: true, kind: "Word guess", name: "Wordemic", path: "wordemic/", live: true, store: { stats: "wde-stats", day: "wde-day-" },
    normie: { kind: "Word guess", tagline: "Guess the word in six tries.", quip: "Everyday words. No Latin required.", help: [
      "Guess the hidden five-letter word in six tries. Normie mode: everyday words, no medicine.",
      "Green: right letter, right spot. Yellow: in the word, wrong spot. Grey: not in the word.",
      "Every guess must be a real five-letter word.",
      "A new word arrives at midnight, Sydney time."
    ] },
    tagline: "Guess the medical word in six tries.",
    quip: "Your med school fees, finally paying off.",
    helpQuip: "Made-up words get rejected. And roasted.",
    accent: "#2E7D6B", accentDark: "#4FB39C",
    icon: '<svg viewBox="0 0 48 48" fill="#fff" aria-hidden="true"><rect x="3" y="18" width="7" height="12" rx="1.5"/><rect x="12" y="18" width="7" height="12" rx="1.5" opacity=".7"/><rect x="21" y="18" width="7" height="12" rx="1.5"/><rect x="30" y="18" width="7" height="12" rx="1.5" opacity=".7"/><rect x="39" y="18" width="7" height="12" rx="1.5"/></svg>',
    help: [
      "Guess the hidden five-letter medical word in six tries.",
      "Green: right letter, right spot. Yellow: in the word, wrong spot. Grey: not in the word.",
      "Every guess must be a real five-letter word.",
      "Difficulty rises through the week: Easy Mon-Tue, Medium Wed-Thu, Hard Fri-Sat, Genius Sun.",
      "A new word arrives at midnight, Sydney time.",
      "Rarely, about one day in 50, you get an Einstein. You will know it when you see it."
    ] },
  { id: "wordemic-long", kind: "Long word guess", name: "Wordemic Long", path: "wordemic-long/", live: true, from: "2026-12-11", store: { stats: "wl-wde-stats", day: "wl-wde-day-" },
    tagline: "A longer medical word, every day.",
    quip: "Eight to ten letters. Room to be wrong in.",
    helpQuip: "More letters, more tries, more rope.",
    accent: "#1F6F8B", accentDark: "#5CB8D4",
    icon: '<svg viewBox="0 0 48 48" fill="#fff" aria-hidden="true"><rect x="2" y="19" width="6" height="10" rx="1.4"/><rect x="9.5" y="19" width="6" height="10" rx="1.4" opacity=".7"/><rect x="17" y="19" width="6" height="10" rx="1.4"/><rect x="24.5" y="19" width="6" height="10" rx="1.4" opacity=".7"/><rect x="32" y="19" width="6" height="10" rx="1.4"/><rect x="39.5" y="19" width="6" height="10" rx="1.4" opacity=".55"/></svg>',
    help: [
      "Guess the hidden medical word, eight to ten letters, with extra tries to find it.",
      "Green: right letter, right spot. Yellow: in the word, wrong spot. Grey: not in the word.",
      "Every guess must be a real word of today\u2019s length.",
      "Tries rise with length: seven for eight and nine letters, eight for ten.",
      "Difficulty rises through the week: Easy Mon-Tue, Medium Wed-Thu, Hard Fri-Sat, Genius Sun.",
      "Its stats and streak are its own, separate from Wordemic.",
      "A new word arrives at midnight, Sydney time."
    ] },
  { id: "comorbix", normieMascot: true, kind: "Word groups", name: "Comorbix", path: "comorbix/", live: true, special: { dow: 4, from: "2026-12-10", short: "\ud83d\udfea Super Thu", label: "\ud83d\udfea Super Comorbix \u00b7 5 groups of 5", help1: "Find five groups of five terms that share something. Some words fit more than one group." }, store: { stats: "cmx-stats", day: "cmx-day-", labels: ["0", "1", "2", "3", "X"], distTitle: " (mistakes per win)" },
    normie: { kind: "Word groups", tagline: "Sixteen words. Four groups. Trust no one.", quip: "Like a group chat, but everyone agrees at the end.", helpQuip: "Red herrings are deliberate. Trust no one.", help: [
      "Find four groups of four words that share something. Normie mode: everyday words, no medicine.",
      "Tap four tiles and press Submit. Get a group right and it locks in.",
      "You can make four mistakes. Three out of four gets a warning.",
      "Groups get trickier by colour: yellow, green, blue, then purple (usually wordplay).",
      "Difficulty rises through the week. New puzzle at midnight, Sydney time."
    ] },
    quip: "Like a multidisciplinary meeting, but everyone agrees at the end.",
    helpQuip: "Red herrings are deliberate. Trust no one.",
    help: [
      "Find four groups of four terms that share something.",
      "Tap four tiles and press Submit. Get a group right and it locks in.",
      "You can make four mistakes. Three out of four gets a warning.",
      "Groups get trickier by colour: yellow, green, blue, then purple (usually wordplay).",
      "Difficulty rises through the week. New puzzle at midnight, Sydney time.",
      "Rarely, about one day in 50, you get an Einstein. You will know it when you see it."
    ],
    tagline: "Sixteen terms. Four groups. Trust no one.",
    accent: "#B23A6F", accentDark: "#E06E9E",
    icon: '<svg viewBox="0 0 48 48" fill="#fff" aria-hidden="true"><rect x="8" y="8" width="14" height="14" rx="3"/><rect x="26" y="8" width="14" height="14" rx="3" opacity=".7"/><rect x="8" y="26" width="14" height="14" rx="3" opacity=".7"/><rect x="26" y="26" width="14" height="14" rx="3"/></svg>' },
  { id: "morphemia", normieMascot: true, kind: "Word builder", name: "Morphemia", path: "morphemia/", live: true, special: { dow: 1, from: "2026-11-16", short: "\ud83d\udc1d Max Monday", label: "\ud83d\udc1d Morphemia Max \u00b7 9 letters" },
    normie: { kind: "Word builder", tagline: "Seven letters. Build as many words.", quip: "A word-building game with an actual bee.", helpQuip: "Inventing words is frowned upon. And rejected.", labels: ["Beg", "Sta", "Mov", "Sol", "Gre", "Ama", "Gen"], help: [
      "Make words of four or more letters from the seven on the hive. Normie mode: everyday words, no medicine.",
      "Every word must use the centre letter. Letters can be reused.",
      "4-letter words score 1. Longer words score one point per letter.",
      "A pangram uses all seven letters and earns 7 bonus points.",
      "Long words earn bonuses: 8 letters +8, 9 letters +10, 10 letters +12, 11 or more +15.",
      "Climb the ranks: Beginner, Good start, Moving up, Solid, Great, Amazing, Genius.",
      "Difficulty rises through the week. New letters at midnight, Sydney time.",
      "Morphemia Max: every Monday, nine letters on a round hive and a five-letter minimum."
    ] },
    store: { stats: "mph-stats", day: "mph-day-", labels: ["Stu", "Int", "Res", "Reg", "Con", "Pro", "Gen"], distTitle: " (best rank per day)" },
    quip: "Word-building game for people who can pronounce sphygmomanometer.",
    helpQuip: "Inventing diseases is frowned upon. And rejected.",
    help: [
      "Make words of four or more letters from the seven on the hive.",
      "Every word must use the centre letter. Letters can be reused.",
      "4-letter words score 1. Longer words score one point per letter.",
      "Medical words score double. A pangram uses all seven letters and earns 7 bonus points.",
      "Long words earn bonuses: 8 letters +8, 9 letters +10, 10 letters +12, 11 or more +15.",
      "Climb the ranks: Student, Intern, Resident, Registrar, Consultant, Professor, Genius.",
      "Difficulty rises through the week. New letters at midnight, Sydney time.",
      "Morphemia Max: every Monday, nine letters on a round hive and a five-letter minimum.",
      "Rarely, about one day in 50, you get an Einstein. You will know it when you see it."
    ],
    tagline: "Seven letters. Build medical words.",
    accent: "#B07A0C", accentDark: "#F0B940",
    icon: '<svg viewBox="0 0 48 48" fill="none" stroke="#fff" stroke-width="3" stroke-linejoin="round" aria-hidden="true"><path d="M24 6l15 8.5v17L24 40 9 31.5v-17z"/><path d="M24 17l6 3.5v7L24 31l-6-3.5v-7z" fill="#fff"/></svg>' },
  { id: "linkase", normieMascot: true, kind: "Word chain", name: "Linkase", path: "linkase/", live: true, special: { dow: 6, from: "2026-12-12", short: "\ud83d\udd17 Long Sat", label: "\ud83d\udd17 Long Linkase \u00b7 9 words" }, store: { stats: "lnk-stats", day: "lnk-day-", labels: ["0", "1", "2", "3", "4", "X"], distTitle: " (strikes per win)" },
    normie: { kind: "Word chain", tagline: "Link the chain without dropping it.", quip: "Word association, but with consequences.", helpQuip: "If it sounds like something your nan would say, it's probably right.", help: [
      "Six words in a chain. You see the first and the last. Normie mode: everyday phrases, no medicine.",
      "Each word pairs with the next to make a common phrase: fire \u2192 truck \u2192 stop \u2192 watch.",
      "Guess the hidden words from the top or the bottom. Tap a dashed word to switch ends.",
      "Each wrong guess reveals another letter and costs a strike. Five strikes and the chain snaps.",
      "Saturdays are Long Linkase: nine words, seven hidden, seven strikes.",
      "New chain every day at midnight, Sydney time."
    ] },
    quip: "Word association, but with consequences.",
    helpQuip: "If it sounds like something a registrar would mutter, it's probably right.",
    help: [
      "Six words in a chain. You see the first and the last.",
      "Each word pairs with the next to make a common phrase: blood \u2192 pressure \u2192 sore \u2192 throat.",
      "Guess the hidden words from the top or the bottom. Tap a dashed word to switch ends.",
      "Each wrong guess reveals another letter and costs a strike. Five strikes and the chain snaps.",
      "Saturdays are Long Linkase: nine words, seven hidden, seven strikes.",
      "New chain every day at midnight, Sydney time."
    ],
    tagline: "Link the chain without dropping it.",
    accent: "#2F5DA8", accentDark: "#6E98E0",
    icon: '<svg viewBox="0 0 48 48" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" aria-hidden="true"><rect x="5" y="17" width="20" height="14" rx="7"/><rect x="23" y="17" width="20" height="14" rx="7"/></svg>' },
  { id: "acrostasis", accent: "#8A5A2B", accentDark: "#E0B183", kind: "Acrostic", name: "Acrostasis", path: "acrostasis/", live: true, from: "2026-12-22",
      store: { stats: "acr-stats", day: "acr-day-", labels: ["All six", "Five", "Four", "Three", "Fewer", "Gave up"], distTitle: " (clues solved)" },
      quip: "Six clues. Their initials spell the word you are after.",
      helpQuip: "Stuck on one? Solve the others and the first letter falls out.",
      tagline: "Medical acrostic. Six clues, and their initials spell the day's word.",
      help: [
        "Six short clues, each with a one-word answer.",
        "The first letters of the answers, read down, spell today's word.",
        "Solve one and its first letter appears in the strip at the top.",
        "A partly filled strip tells you what the remaining answers must start with.",
        "New set every day at midnight, Sydney time."
      ] },
    { id: "cluetaneous", accent: "#7A4A80", accentDark: "#D3A8DC", kind: "Cryptic clue", name: "Cluetaneous", path: "cluetaneous/", live: true, from: "2026-12-22",
      store: { stats: "clt-stats", day: "clt-day-", labels: ["1st go", "2nd go", "3rd go", "Hint", "Missed"], distTitle: " (goes taken)" },
      quip: "One clue. Three goes. The workings shown afterwards.",
      helpQuip: "Find the definition first. It is at one end or the other, never the middle.",
      tagline: "One medical cryptic clue a day, with the wordplay explained.",
      help: [
        "One cryptic clue a day, and every answer is medical.",
        "The number in brackets is how many letters the answer has.",
        "Type your answer and press Check. You get three goes.",
        "Hint gives you the first letter and a nudge about the device.",
        "However it ends, you get the full explanation of how the clue works."
      ] },
    { id: "fittula", accent: "#2E6B7D", accentDark: "#8FC6D8", kind: "Fill-in", name: "Fittula", path: "fittula/", live: true, from: "2026-12-22",
      store: { stats: "ftl-stats", day: "ftl-day-", labels: ["<1m", "<2m", "<3m", "<5m", "<10m", "10m+", "Help"], distTitle: " (solve time)" },
      quip: "No clues. Just a bag of words and a hole each one fits.",
      helpQuip: "Start with the longest word. It has the fewest homes.",
      tagline: "Medical fill-in. Every word fits once \u2014 work out where.",
      help: [
        "No clues. Every word in the bank fits exactly one slot.",
        "Tap a word to pick it up, then tap any square of the slot it belongs in.",
        "Tap a word already in the grid to take it out again.",
        "Check tells you how many are right, not which ones.",
        "New grid every day at midnight, Sydney time."
      ] },
    { id: "gridectomy", normieMascot: true, kind: "Mini crossword", name: "Gridectomy", path: "gridectomy/", live: true, special: { dow: 0, from: "2026-11-22", short: "\ud83e\udde9 Big Sunday", label: "\ud83e\udde9 Big Gridectomy \u00b7 7\u00d77", tagline: "Seven-by-seven Sunday crossword. Bigger ego bruise." }, store: { stats: "grx-stats", day: "grx-day-", labels: ["<1m", "<2m", "<3m", "<5m", "<10m", "10m+", "Help"], distTitle: " (solve time)" },
    normie: { kind: "Mini crossword", tagline: "Five-by-five crossword. Big ego bruise.", quip: "Five by five. Done before the kettle boils.", helpQuip: "Speed counts. So does not peeking.", help: [
      "Fill the 5x5 grid. Every row and column is a word. Normie mode: everyday clues, no medicine.",
      "Tap a square to select it. Tap it again, or the clue bar, to switch Across/Down.",
      "The arrows (or Tab) jump between clues. The timer pauses when you leave.",
      "Check marks wrong letters red. Reveal square or Give up means no clean solve.",
      "New grid every day at midnight, Sydney time."
    ] },
    quip: "Five by five. Small incision, big recovery.",
    helpQuip: "Speed counts. So does not peeking.",
    help: [
      "Fill the 5x5 grid. Every row and column is a word.",
      "Tap a square to select it. Tap it again, or the clue bar, to switch Across/Down.",
      "The arrows (or Tab) jump between clues. The timer pauses when you leave.",
      "Check marks wrong letters red. Reveal square or Give up means no clean solve.",
      "New grid every day at midnight, Sydney time."
    ],
    tagline: "Five-by-five crossword. Big ego bruise.",
    accent: "#3A3150", accentDark: "#CFC6E3",
    icon: '<svg viewBox="0 0 48 48" aria-hidden="true"><g fill="#fff"><rect x="8" y="8" width="10" height="10"/><rect x="19" y="8" width="10" height="10"/><rect x="30" y="8" width="10" height="10"/><rect x="8" y="19" width="10" height="10"/><rect x="30" y="19" width="10" height="10"/><rect x="8" y="30" width="10" height="10"/><rect x="19" y="30" width="10" height="10"/><rect x="30" y="30" width="10" height="10"/></g></svg>' },
  { id: "suturix", normieMascot: true, kind: "Theme word search", name: "Suturix", path: "suturix/", live: true, special: { dow: 6, from: "2026-11-21", short: "\ud83e\uddf5 Long Saturday", label: "\ud83e\uddf5 Suturix Long \u00b7 70 letters", tagline: "The weekend long stitch. Seventy letters, one theme." }, store: { stats: "stx-stats", day: "stx-day-", labels: ["0", "1", "2", "3", "4+"], distTitle: " (hints per solve)" },
    normie: { kind: "Theme word search", tagline: "Find the hidden theme words. Neat stitches.", quip: "Every letter belongs to something. Like a well-packed suitcase.", helpQuip: "If you're stuck, find any random words. They buy hints.", help: [
      "Find the theme words. Together they use every letter, once. Normie mode: everyday themes, no medicine.",
      "Drag across letters, or tap them one by one, then press Enter. Diagonals count.",
      "The spangram (gold) names the theme and runs edge to edge.",
      "Every 2 non-theme words earns a hint. Stuck for 3 minutes? One is free.",
      "New theme every day at midnight, Sydney time."
    ] },
    quip: "Every letter belongs to something. Like a well-run ward.",
    helpQuip: "If you're stuck, find any random words. They buy hints.",
    help: [
      "Find the theme words. Together they use every letter, once.",
      "Drag across letters, or tap them one by one, then press Enter. Diagonals count.",
      "The spangram (gold) names the theme and runs edge to edge.",
      "Every 2 non-theme words earns a hint. Stuck for 3 minutes? One is free.",
      "New theme every day at midnight, Sydney time."
    ],
    tagline: "Find the hidden theme words. Neat stitches.",
    accent: "#C2553A", accentDark: "#EE8A6A",
    icon: '<svg viewBox="0 0 48 48" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" aria-hidden="true"><path d="M6 30c6-12 12-12 18 0s12 12 18 0"/><path d="M12 18l4 6M22 20l2 7M32 22l-2 6M38 18l-3 6"/></svg>' },
  // 24 Dec 2026 (owner): Lunicorn joins the daily list on the day of a full moon and is absent the
  // rest of the month. The shell has had the `moon` rule since November (openToday checks
  // MW_FULLMOON, and the tile grid drops a moon game when it is shut) but no game ever used it.
  // lunicorn.js has written stats in the shell's shape since 8 Dec, so nothing there changes.
  { id: "lunicorn", moon: true, kind: "Full moon game", name: "Lunicorn", path: "lunicorn/", live: true, from: "2026-12-24",
    tagline: "Ten colours of medicine, once in a full moon.",
    quip: "Here for one day. Like a locum, but prettier.",
    helpQuip: "Ten questions, one rainbow.",
    accent: "#6A4FB0", accentDark: "#B9A6E8",
    help: ["Ten questions, one for each colour.", "It opens only on the day of a full moon, in your own time zone.", "Miss it and the next one is a month away."],
    store: { stats: "lun-stats", day: "lun-day-", labels: ["0-3", "4-6", "7-9", "All ten"] } },
  { id: "triviosis", normieMascot: true, kind: "Daily quiz", name: "Triviosis", path: "triviosis/", live: true, special: { dow: [6, 0], from: "2026-12-26", short: "\ud83e\udde0 Weekend", label: "\ud83e\udde0 Weekend Triviosis \u00b7 20 questions", help1: "Twenty questions instead of ten, every Saturday and Sunday." }, store: { stats: "trv-stats", day: "trv-day-", labels: ["10", "8-9", "6-7", "4-5", "0-3"], distTitle: " (scores)" },
    normie: { kind: "Daily quiz", tagline: "Ten questions. One theme. No medicine.", quip: "Pub trivia, minus the pub. And the medicine.", help: [
      "Ten multiple-choice questions on one everyday theme. Normie mode: no medicine.",
      "Tap an answer to lock it in. You\u2019ll see the right answer and a short explanation.",
      "Six or more is a pass. Ten is bragging rights.",
      "A new quiz every day at midnight, Sydney time. Past quizzes stay in the archive."
    ] },
    tagline: "One theme, ten questions. Twenty at weekends.",
    quip: "Pub trivia, but the pub is a hospital and nobody\u2019s had a break.",
    helpQuip: "Wrong answers come with an explanation. Pretend you knew.",
    help: [
      "Ten multiple-choice questions on one medical theme.",
      "Tap an answer to lock it in. You\u2019ll see the right answer and a short explanation.",
      "Six or more is a pass. Ten is bragging rights.",
      "A new quiz every day at midnight, Sydney time. Past quizzes stay in the archive."
    ],
    accent: "#1F7A8C", accentDark: "#5BC0D3",
    icon: '<svg viewBox="0 0 48 48" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 10h32v22H22l-9 7v-7H8z"/><path d="M20 17a4 4 0 1 1 5.5 3.7c-1 .4-1.5 1.2-1.5 2.3v.5"/><circle cx="24" cy="27.5" r=".8" fill="#fff"/></svg>' },
  { id: "zebritis", normieMascot: true, kind: "Rarest answer wins", name: "Zebritis", path: "zebritis/", live: true, store: { stats: "zbr-stats", day: "zbr-day-", labels: ["25+", "18-24", "10-17", "1-9", "0"], distTitle: " (scores)" },
    normie: { kind: "Rarest answer wins", tagline: "Name an answer. The rarer, the better.", quip: "Say \u2018Paris\u2019 if you must. It scores like a horse.", help: [
      "Five everyday prompts a day, like \u2018Name a country in Africa\u2019.",
      "Type any correct answer. Every answer scores 1 to 20 by how rare it is: horses (\ud83d\udc34) 1\u20134, ponies (\ud83d\udc0e) 5\u20138, donkeys (\ud83e\udecf) 9\u201313, zebras (\ud83e\udd93) 14\u201317 and unicorns (\ud83e\udd84) 18\u201320. The single rarest answer always scores 20.",
      "Three tries per prompt. Answers not on our list don\u2019t count against you, they just use a try.",
      "Spelling is forgiven within reason. New prompts every day at midnight, Sydney time."
    ] },
    tagline: "Name an answer. The rarer, the better.",
    quip: "Think horses, and you\u2019ll score like one.",
    helpQuip: "Lung cancer causes clubbing. So does thyroid acropachy. Guess which scores more.",
    help: [
      "Five prompts a day from 1 January (three a day until then), like \u2018Name a cause of finger clubbing\u2019.",
      "Type any correct answer. Every answer scores 1 to 20 by how rare it is: horses (\ud83d\udc34) 1\u20134, ponies (\ud83d\udc0e) 5\u20138, donkeys (\ud83e\udecf) 9\u201313, zebras (\ud83e\udd93) 14\u201317 and unicorns (\ud83e\udd84) 18\u201320. The single rarest answer always scores 20.",
      "Three tries per prompt. Answers not on our list don\u2019t count against you, they just use a try.",
      "Spelling is forgiven within reason. New prompts every day at midnight, Sydney time."
    ],
    accent: "#3C4A57", accentDark: "#A7B8C8",
    icon: '<svg viewBox="0 0 48 48" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" aria-hidden="true"><path d="M9 13c6 3 10 3 15 0s9-3 15 0"/><path d="M9 24c6 3 10 3 15 0s9-3 15 0"/><path d="M9 35c6 3 10 3 15 0s9-3 15 0"/></svg>' },
  { id: "cryptogenic", normieMascot: true, kind: "Cryptic crossword", name: "Cryptoplexy", path: "cryptoplexy/", live: true, from: "2026-10-24", monthlyLine: "A new cryptic on the first Saturday of each month, up all month. Twenty-eight clues, every answer medical.", store: { stats: "cry-stats", day: "cry-day-", labels: ["Unaided", "1-3", "4-9", "10+"], distTitle: " (hints used)" },
    normie: { kind: "Cryptic crossword", tagline: "Cryptic crossword. No medicine needed.", monthlyLine: "A new cryptic on the first Saturday of each month. Every answer is everyday English, no medicine.", quip: "Every clue is fair. Most of them are rude about it.", helpQuip: "Stuck? Solve the easy anagrams first. They open up the grid.", help: [
      "Every answer is everyday English, no medicine.",
      "Each clue has a straight definition at one end, plus wordplay that builds the same answer.",
      "Wordplay includes anagrams, hidden words, sound-alikes and words built from parts. The number in brackets is the answer length.",
      "Tap a square to choose it, tap again to switch across or down. Use \u2039 \u203a to move between clues.",
      "Check word and Reveal letter help if you\u2019re stuck. Solve a clue, then tap it in the list to see how it works.",
      "Progress saves automatically. A new cryptic on the first Saturday of each month, and it stays up all month."
    ] },
    tagline: "Cryptic crossword. All answers medical.",
    quip: "Every clue is fair. Most of them are rude about it.",
    helpQuip: "Stuck? Solve the easy anagrams first. They\u2019re the gateway drug.",
    help: [
      "Each clue has a straight definition at one end, plus wordplay that builds the same answer.",
      "Wordplay includes anagrams, hidden words, sound-alikes and words built from parts. The number in brackets is the answer length.",
      "Tap a square to choose it, tap again to switch across or down. Use \u2039 \u203a to move between clues.",
      "Check word and Reveal letter help if you\u2019re stuck. Solve a clue, then tap it in the list to see how it works.",
      "Progress saves automatically. A new cryptic on the first Saturday of each month, and it stays up all month."
    ],
    accent: "#7A3E8C", accentDark: "#D59BE6",
    icon: '<svg viewBox="0 0 48 48" fill="none" stroke="#fff" stroke-width="3" stroke-linejoin="round" aria-hidden="true"><rect x="8" y="8" width="26" height="26" rx="2"/><path d="M17 8v26M25 8v26M8 17h26M8 25h26"/><path d="M30 40l10-10 3 3-10 10h-3z" fill="#fff"/></svg>' },
  { id: "grandrounds", normieMascot: true, relday: "Sundays", kind: "Hard trivia", name: "Grand Rounds", path: "grand-rounds/", live: true, weekly: true, weeklyLine: "A new quiz every Sunday. Twenty hard medical questions, no options.", store: { stats: "gdr-stats", day: "gdr-week-", weekly: true, weekStart: 0, labels: ["18-20", "14-17", "10-13", "5-9", "0-4"], distTitle: " (scores)" },
    normie: { kind: "Weekly trivia", tagline: "Twenty questions on the week that was.", weeklyLine: "New trivia every Sunday. Twenty questions on the week that was.", quip: "Did you read the news this week, or just the headlines?", helpQuip: "No multiple choice. Just you and whatever you half-remember from the news.", help: [
      "Twenty questions on the week that was. No medicine.",
      "Play solo, or pick Head to head: one reads aloud, the other answers.",
      "Tap Show answer, then mark who got it. Be honest. Or don\u2019t.",
      "Ten or more is a good Sunday. A new quiz every Sunday at midnight, Sydney time."
    ] },
    tagline: "Twenty hard questions. No options.",
    quip: "Quiz yourself, or take on a colleague. No options to hide behind.",
    helpQuip: "No multiple choice to hide behind. Just you and your memory.",
    help: [
      "Twenty hard medical and medical-adjacent questions, ending with a brain-melter.",
      "Play solo, or pick Head to head: one reads aloud, the other answers.",
      "Tap Show answer, then mark who got it. Be honest. Or don\u2019t.",
      "Ten or more is a good Sunday. A new quiz every Sunday at midnight, Sydney time."
    ],
    accent: "#3B4C9B", accentDark: "#93A5F2",
    icon: '<svg viewBox="0 0 48 48" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M30 8a14 14 0 1 0 10 22A12 12 0 0 1 30 8z"/><path d="M36 10v6M33 13h6"/></svg>' },
  {"id": "panelysis", "normieMascot": true, "normie": {"kind": "Mystery stats", "tagline": "One stats card. Name it in three tries.", "quip": "Numbers don\u2019t lie. They just like to be cryptic.", "helpQuip": "Every wrong pick earns a hint. And a raised eyebrow.", "help": ["Read the short intro and the card of real stats: each one compared with a typical range. H is high, L is low, * is notable.", "Work out what the mystery is from six options. You get three tries.", "Each wrong pick reveals a hint and highlights the stats that matter.", "When you finish, see why: the giveaway numbers and a fun fact.", "Difficulty rises through the week: Easy Mon-Tue, Medium Wed-Thu, Hard Fri-Sat, Genius Sun.", "A new card arrives at midnight, Sydney time. Past cards live in the archive."]}, "kind": "Blood test puzzle", "name": "Panelysis", "path": "panelysis/", "live": true, "from": "2026-10-26", "store": {"stats": "pnl-stats", "day": "pnl-day-", "labels": ["1", "2", "3", "X"], "distTitle": " (tries per solve)"}, "tagline": "One blood panel. Name it in three tries.", "quip": "Reference ranges are a guide. Your answer is not.", "helpQuip": "Every wrong pick earns a hint. And a raised eyebrow.", "help": ["Read the patient\u2019s story and their blood results. H is high, L is low, * is abnormal.", "Pick the diagnosis from six options. You get three tries.", "Each wrong pick reveals a hint and highlights the results that matter.", "When you finish, see why: the clinching values and a teaching pearl.", "Difficulty rises through the week: Easy Mon-Tue, Medium Wed-Thu, Hard Fri-Sat, Genius Sun.", "A new panel arrives at midnight, Sydney time. Past panels live in the archive."], "accent": "#A62639", "accentDark": "#F2727F", "icon": "<svg viewBox=\"0 0 48 48\" fill=\"none\" stroke=\"#fff\" stroke-width=\"3\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M9 7h14M12 7v29a4 4 0 0 0 8 0V7\"/><path d=\"M12 22h8v14a4 4 0 0 1-8 0z\" fill=\"#fff\"/><path d=\"M34 12c-3.5 5.5-7 9.5-7 13.5a7 7 0 0 0 14 0c0-4-3.5-8-7-13.5z\" fill=\"#fff\"/></svg>"},
  {"id": "arrhythmix", "normieMascot": true, "normie": {"weekStart": 4, "relday": "Thursdays", "kind": "Mystery chart", "tagline": "One chart. Read the trend in three tries.", "weeklyLine": "A new mystery chart every Thursday.", "quip": "Squiggles in, answer out. Axes included.", "helpQuip": "Read the axes first. Always read the axes.", "help": ["Read the short intro and the chart of real-world data, then pick what it shows from six options.", "Read the axes and the shape: peaks, dips, steps and when they happen.", "You get three tries. Each wrong pick unlocks a hint and shades the part of the chart that matters.", "After you finish, Key features labels what to look for on the chart.", "One new chart every Thursday at midnight, Sydney time. Difficulty varies week to week. Past charts live in the archive."]}, "kind": "Read the ECG", "name": "Arrhythmix", "path": "arrhythmix/", "live": true, "weekly": true, "from": "2026-10-19", "relday": "Mon, Wed & Fri", "weeklyLine": "A new ECG every Monday, Wednesday and Friday. Strip or 12-lead, you\u2019ll know it when you see it.", "switch": {"from": "2026-12-07", "relday": "Mon, Wed & Fri", "weeklyLine": "A new ECG every Monday, Wednesday and Friday. Strip or 12-lead, you\u2019ll know it when you see it.", "help": ["Read the short case and the ECG, then pick the diagnosis from six options.", "You get three tries. Each wrong pick unlocks a hint.", "Tap Zoom (or the ECG) to enlarge it. Standard paper: 25 mm/s and 10 mm/mV, so one small square is 40 ms and 0.1 mV.", "Three new ECGs a week, every Monday, Wednesday and Friday. Difficulty varies (rhythm strips are usually gentler, 12-leads harder) and is shown on the badge.", "After you finish, Key features highlights what to look for on the trace.", "Released at midnight Sydney time each Monday, Wednesday and Friday. Past ECGs live in the archive."]}, "store": {"stats": "arx-stats", "day": "arx-day-", "weekly": true, "weekStart": {"old": [1, 4], "from": "2026-12-07", "days": [1, 3, 5]}, "labels": ["1", "2", "3", "X"], "distTitle": " (tries per win)"}, "tagline": "One ECG. Name the rhythm in three tries.", "quip": "Squiggles in, diagnosis out. Calipers optional.", "helpQuip": "\u201cSinus rhythm\u201d is not a personality. Read the strip.", "help": ["Read the short case and the ECG, then pick the diagnosis from six options.", "You get three tries. Each wrong pick unlocks a hint.", "Tap Zoom (or the ECG) to enlarge it. Standard paper: 25 mm/s and 10 mm/mV, so one small square is 40 ms and 0.1 mV.", "Two new ECGs a week, every Monday, Wednesday and Friday. Difficulty varies (rhythm strips are usually gentler, 12-leads harder) and is shown on the badge.", "After you finish, Key features highlights what to look for on the trace.", "Released at midnight Sydney time each Monday, Wednesday and Friday. Past ECGs live in the archive."], "accent": "#C62839", "accentDark": "#F2707F", "icon": "<svg viewBox=\"0 0 48 48\" fill=\"none\" stroke=\"#fff\" stroke-width=\"3.2\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M4 27h8l3-5 3 5h3l3-17 4 28 3-11h4l3-4 3 4h3\"/></svg>"},
  {"id": "sudokrine", "normieMascot": true, "normie": {"kind": "Word sudoku", "tagline": "Sudoku with a hidden word.", "quip": "Your five-a-day, arranged neatly.", "helpQuip": "Never guess. There\u2019s always a logical next move.", "help": ["Fill the grid so every row, column and box has each letter exactly once. The letters come from a hidden everyday word. Normie mode: no medicine.", "Solved, the shaded line spells the word. Guess it in the box under the grid before you finish for a Word bonus. Three tries; wrong ones cost nothing.", "Tap a square, then tap a letter. Notes mode adds small pencil marks.", "Mon-Tue Easy and Wed-Thu Medium are 6x6 minis (six-letter words). Fri-Sat Hard and Sunday Genius are full 9x9 grids (nine letters).", "Fri-Sun until 31 Dec: dotted cages. A cage\u2019s numbers add up to the everyday number on its label (Spider legs = 8), with no repeats. Tap a label to see its number; it\u2019s free. Cage days show numbers, with a letter key in the word box.", "Race Iris the owl: beat her target time for the day. Your first clean solve of the day (no hints) can go on the world board of fastest times.", "Red marks a clash. Three hints can reveal a square, but they show in your result and keep you off the board.", "Prefer digits? Tick Show numbers instead. Keyboard: type the letters (or 1-9 for the keys in order), arrows, Backspace.", "A new grid arrives at midnight, Sydney time. Past grids live in the archive."]}, "kind": "Medical sudoku", "name": "Sudokrine", "path": "sudokrine/", "live": true, "from": "2026-10-26", "store": {"stats": "skr-stats", "day": "skr-day-", "labels": ["0", "1", "2", "3", "X"], "distTitle": " (hints per solve)"}, "tagline": "Sudoku with a hidden medical word.", "quip": "Pure logic. No bloods required.", "helpQuip": "Never guess. There\u2019s always a logical next move. Like a good differential.", "help": ["Fill the grid so every row, column and box has each letter exactly once. The letters come from a hidden medical word, often a hormone or gland.", "Solved, the shaded line (a row or column) spells the word. Guess it in the box under the grid before you finish for a Word bonus. Three tries; wrong ones cost nothing.", "Tap a square, then tap a letter. Notes mode adds small pencil marks.", "Mon-Tue Easy and Wed-Thu Medium are 6x6 minis (six-letter words). Fri-Sat Hard and Sunday Genius are full 9x9 grids (nine letters).", "Fri-Sun until 31 Dec: dotted cages. A cage\u2019s numbers add up to the famous medical number on its label (Max GCS = 15), with no repeats. Tap a label to see its number; it\u2019s free. Cage days show numbers, with a letter key in the word box.", "Race Iris: beat her target time for the day\u2019s difficulty. Your first clean solve of the day (no hints) can go on the world board of fastest times.", "Red marks a clash. Three hints can reveal a square, but they show in your result and keep you off the board.", "Prefer digits? Tick Show numbers instead. Keyboard: type the letters (or 1-9 for the keys in order), arrows, Backspace.", "A new grid arrives at midnight, Sydney time. Rarely, about one day in 50, you get an Einstein."], "accent": "#5B7F1F", "accentDark": "#A6CF62", "icon": "<svg viewBox=\"0 0 48 48\" fill=\"none\" stroke=\"#fff\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><rect x=\"7\" y=\"7\" width=\"34\" height=\"34\" rx=\"4\" stroke-width=\"3\"/><path d=\"M18.3 7v34M29.7 7v34M7 18.3h34M7 29.7h34\" stroke-width=\"1.8\"/><circle cx=\"12.7\" cy=\"12.7\" r=\"2.8\" fill=\"#fff\" stroke=\"none\"/><rect x=\"19.5\" y=\"21.6\" width=\"9\" height=\"4.8\" rx=\"2.4\" fill=\"#fff\" stroke=\"none\" transform=\"rotate(-45 24 24)\"/><path d=\"M35.3 31.5c-1.4 2-2.6 3.3-2.6 4.6a2.6 2.6 0 0 0 5.2 0c0-1.3-1.2-2.6-2.6-4.6z\" fill=\"#fff\" stroke=\"none\"/></svg>"},
  {"id": "glimpsis", "kind": "Spot the sign", "name": "Glimpsis", "path": "glimpsis/", "live": true, "from": "2026-10-25", "special": {"dow": 2, "from": "2026-11-17", "short": "\ud83d\udd0e Glimpsathon", "label": "\ud83d\udd0e Glimpsathon Tuesday \u00b7 10 signs"}, "store": {"stats": "glm-stats", "day": "glm-day-", "labels": ["1", "2", "3", "X"], "distTitle": " (tries per solve)"}, "tagline": "One real photo. Spot the sign in three tries.", "quip": "Inspection comes first for a reason.", "helpQuip": "Zoom in. The answer is never in the corner you checked.", "help": ["Look at today\u2019s real clinical photo or X-ray and read the one-line scenario.", "Pick the sign or diagnosis from six options. You get three tries.", "Tap the image to zoom. Each wrong pick reveals a hint.", "When you finish, see what you were looking at, what to think of, and a teaching pearl.", "Difficulty rises through the week: Easy Mon-Tue, Medium Wed-Thu, Hard Fri-Sat, Genius Sun.", "Glimpsathon Tuesday (Ten on Tuesday): every Tuesday, in place of the daily image, take on 10 signs in one go, Easy to Genius, one pick each. Score out of 10; the clock is just for fun.", "Sign spotting practice: replay 5 random past images a round, as often as you like. Practice doesn\u2019t count towards stats or streaks.", "Images are real, mostly from the CDC Public Health Image Library (public domain), and credited under each picture. A new one arrives at midnight, Sydney time."], "accent": "#0E7C86", "accentDark": "#5CC8D0", "icon": "<svg viewBox=\"0 0 48 48\" fill=\"none\" stroke=\"#fff\" stroke-width=\"3.2\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><circle cx=\"21\" cy=\"21\" r=\"12\"/><path d=\"M30 30l11 11\"/><path d=\"M14 21s3-5 7-5 7 5 7 5-3 5-7 5-7-5-7-5z\"/><circle cx=\"21\" cy=\"21\" r=\"1.6\" fill=\"#fff\"/></svg>"},
  {"id": "opacitis", "kind": "Read the scan", "name": "Opacitis", "path": "opacitis/", "live": true, "from": "2026-10-25", "store": {"stats": "opc-stats", "day": "opc-day-", "labels": ["1", "2", "3", "X"], "distTitle": " (tries per solve)"}, "tagline": "One real scan. Name it in three tries.", "quip": "Always look at the corners. That\u2019s where it\u2019s hiding.", "helpQuip": "Check the edges, the bones and the bits you assumed were normal.", "help": ["Look at today\u2019s real X-ray, CT or ultrasound and read the one-line scenario.", "Pick the diagnosis from six options. You get three tries.", "Tap the image to zoom. Each wrong pick reveals a hint.", "When you finish, see what to look for, what to think of, and a teaching pearl.", "Difficulty rises through the week: Easy Mon-Tue, Medium Wed-Thu, Hard Fri-Sat, Genius Sun.", "Images are real, from Wikimedia Commons and the CDC under free licences, and credited under each picture. A new one arrives at midnight, Sydney time."], "accent": "#3A6EA5", "accentDark": "#8EB8E8", "icon": "<svg viewBox=\"0 0 48 48\" fill=\"none\" stroke=\"#fff\" stroke-width=\"3\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><rect x=\"8\" y=\"6\" width=\"32\" height=\"36\" rx=\"4\"/><path d=\"M24 12v24M17 17q7 3 14 0M16 23q8 3 16 0M17 29q7 3 14 0\"/></svg>"},
,
];
/* Games with a future 'from' date show as coming soon until then (Sydney time). */
(function () { var t; try { t = new Intl.DateTimeFormat("en-CA", { timeZone: "Australia/Sydney" }).format(new Date()); } catch (e) { t = new Date().toISOString().slice(0, 10); } window.MW_GAMES.forEach(function (g) { if (g.from && g.from > t) g.live = false; }); })();

// ---- launched 2 Nov 2026: Labelosis (anatomy) and Sensitosis (test accuracy) ----
(function () {
  var add = [{"id":"labelosis","kind":"Anatomy puzzle","name":"Anatomegaly","path":"anatomegaly/","live":true,"from":"2026-11-02","store":{"stats":"lbl-stats","day":"lbl-day-","labels":["0","1","2","3","4","5"],"distTitle":" (score out of 5)"},"tagline":"One body part a day. Name it.","quip":"Left is right, right is left. Welcome to anatomy.","helpQuip":"Wrong answers get explained. Gently. Mostly.","help":["Each day brings one diagram with a highlighted structure. Name it. Sundays are Full Body: five diagrams.","Four options per round. One tap, no take-backs.","Every answer comes with a quick explanation and, where we have one, a weird fact.","Get it right to keep your streak alive.","Front-on diagrams face you, so the patient’s right is on your left.","Difficulty rises through the week: Easy Mon-Tue, Medium Wed-Thu, Hard Fri-Sat, Genius Sun. A new set arrives at midnight, Sydney time."],"accent":"#0F6E6A","accentDark":"#4FC4B8","icon":"<svg viewBox=\"0 0 48 48\" fill=\"none\" stroke=\"#fff\" stroke-width=\"3\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M14 30l10-10M11 33.5a3.2 3.2 0 1 1-1.5-6 3.2 3.2 0 1 1 6-1.5M27 16.5a3.2 3.2 0 1 1 1.5 6 3.2 3.2 0 1 1-6 1.5\"/><path d=\"M29 30h13v10H29l-5-5z\"/><circle cx=\"28.5\" cy=\"35\" r=\"1.2\" fill=\"#fff\"/></svg>"}, {"id":"sensitosis","kind":"Test accuracy game","name":"Sensitosis","path":"sensitosis/","live":true,"from":"2026-11-02","store":{"stats":"sns-stats","day":"sns-day-","labels":["90+","70+","50+","<50"],"distTitle":" (daily score)"},"tagline":"Guess how good real medical tests are.","quip":"Every test lies sometimes. Guess how often.","helpQuip":"No test is perfect. Some are hilariously far from it.","help":["Each day brings one real test, from COVID RATs to the PSA.","Slide two bars: out of 100 people WITH the condition, how many test positive? Out of 100 WITHOUT it, how many test negative?","Closer guesses score more, up to 100 a test. Where studies disagree, anywhere in the range scores full marks.","The reveal shows 100 people, who got caught, who got missed and who got a false alarm, with the source.","Some tests have a bonus twist: if you test positive, what’s the chance you really have it?","Difficulty rises through the week: Easy Mon-Tue, Medium Wed-Thu, Hard Fri-Sat, Genius Sun. New tests at midnight, Sydney time."],"accent":"#B5540C","accentDark":"#F2A35E","icon":"<svg viewBox=\"0 0 48 48\" fill=\"none\" stroke=\"#fff\" stroke-width=\"3\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><rect x=\"8\" y=\"17\" width=\"32\" height=\"14\" rx=\"4\"/><path d=\"M16 21v6M21 21v6\" /><circle cx=\"31\" cy=\"24\" r=\"3\" fill=\"#fff\"/><path d=\"M8 40h32\" opacity=\".6\"/><path d=\"M14 10l4 3M24 7v4M34 10l-4 3\"/></svg>"}];
  add.forEach(function (g) { if (!MW_GAMES.some(function (x) { return x.id === g.id; })) MW_GAMES.push(g); });
  MW_MASCOTS.labelosis = {"name":"Lottie","what":"a label-happy axolotl (regrows limbs, never forgets one)","cheer":["Labelled to perfection.","Textbook. Literally.","Every part, accounted for.","I’d regrow a limb just to watch that again.","Anatomy lab legend.","Origin, insertion, genius.","That was very well innervated.","Proximal to brilliant.","Superior. Anatomically and otherwise.","Gills out. Impressed."]};
  MW_MASCOTS.sensitosis = {"name":"Sunny","what":"a head-counting meerkat","cheer":["Counted all 100. You got it.","Sharp eyes on the numbers.","Fewer false alarms than most tests.","I’d trust your gut over a Kernig’s.","Specific and sensitive. Rare combo.","Tally ho. Nailed it.","Standing guard, very impressed.","That guess had a tight confidence interval.","Head count: one genius.","No false negatives here."]};
  MW_EINSTEIN.labelosis = ["2026-11-13"];
  // (The old splice of labelosis/sensitosis into MW_ORDER is gone: it ran against the copy that
  // was then overwritten, so it never had any effect, and Sensitosis is archived.)
})();

// ---- Sensitosis Normie mode + Einstein days (2 Nov 2026) ----
(function () {
  var g = MW_GAMES.filter(function (x) { return x.id === "sensitosis"; })[0];
  if (g) g.normie = {"kind": "Detector guessing game", "tagline": "Guess how good everyday detectors are.", "quip": "Sniffer dogs, lie detectors, smoke alarms. Every one of them lies sometimes.", "helpQuip": "No detector is perfect. Some are hilariously far from it.", "help": ["Each day brings one real detector, from smoke alarms and sniffer dogs to lie detectors and AI checkers. Normie mode: no medicine.", "Slide two bars: when the thing is really there, how often does it catch it? When it isn’t, how often does it stay quiet?", "Closer guesses score more, up to 100 a round. Where studies disagree, anywhere in the range scores full marks.", "The reveal shows 100 cases: catches, misses and false alarms, with the source.", "Some rounds have a bonus twist: the alarm goes off, so what’s the chance it’s for real?", "Difficulty rises through the week: Easy Mon-Tue, Medium Wed-Thu, Hard Fri-Sat, Genius Sun. New detectors at midnight, Sydney time."]};
  MW_EINSTEIN.sensitosis = ["2026-11-27", "2026-12-17"];
  window.MW_EINSTEIN_N = window.MW_EINSTEIN_N || {}; MW_EINSTEIN_N.sensitosis = ["2026-11-27", "2026-12-17"];
})();

// ---- Anatomegaly Normie mode + Einstein days (2 Nov 2026) ----
(function () {
  var g = MW_GAMES.filter(function (x) { return x.id === "labelosis"; })[0], a = {"normieMascot": true, "normie": {"kind": "Animal anatomy", "tagline": "One animal part a day. Name it.", "quip": "Three hearts, blue blood, ears on its legs. Nature is unwell.", "helpQuip": "Nature is weird. That’s the whole point.", "help": ["Each day brings one animal diagram with a highlighted part. Name it.", "Four options per round. One tap, no take-backs.", "Every answer comes with a quick explanation and usually a strange fact.", "Get it right to keep your streak alive.", "Diagrams are simple sketches: octopus, owl, giraffe, cat, elephant, shark, frog, sea star, bee and a horse’s hoof.", "Difficulty rises through the week: Easy Mon-Tue, Medium Wed-Thu, Hard Fri-Sat, Genius Sun. A new set arrives at midnight, Sydney time."]}};
  if (g) for (var k in a) g[k] = a[k];
  MW_EINSTEIN.labelosis = ["2026-11-13", "2026-12-30"];
  window.MW_EINSTEIN_N = window.MW_EINSTEIN_N || {}; MW_EINSTEIN_N.labelosis = ["2026-11-13", "2026-12-30"];
})();

// ---- Glimpsis + Opacitis Normie mode + Einstein days (7 Nov 2026) ----
(function () {
  var N = {"glimpsis": {"kind": "What is it?", "tagline": "One zoomed-in mystery. Name it in three tries.", "quip": "Everything looks weird up close. Even you, probably.", "helpQuip": "Think about texture, scale and where you might find it.", "help": ["Look at today\u2019s mystery picture: a very close-up photo or a microscope image of an everyday thing, animal or plant.", "Pick what it is from six options. You get three tries.", "Tap the image to zoom. Each wrong pick reveals a hint.", "When you finish, see what it was and a fun fact.", "Difficulty rises through the week: Easy Mon-Tue, Medium Wed-Thu, Hard Fri-Sat, Genius Sun.", "Glimpsathon Tuesday (Ten on Tuesday): every Tuesday, alongside the daily close-up, name 10 close-ups in one go, Easy to Genius, one pick each. Score out of 10; the clock is just for fun.", "Close-up spotting practice: replay 5 random past close-ups a round, as often as you like. Practice doesn\u2019t count towards stats or streaks.", "Images are real, from Wikimedia Commons under free licences (public domain, CC0, CC BY, CC BY-SA), and credited under each picture. A new one arrives at midnight, Sydney time."]}, "opacitis": {"kind": "What\u2019s inside?", "tagline": "One X-ray of an everyday thing. Name it in three tries.", "quip": "Everything has a skeleton. Even the toaster.", "helpQuip": "Look for the outline first, then the bits that glow white.", "help": ["Look at today\u2019s mystery X-ray or CT scan of an everyday object, animal or plant. Never people.", "Pick what it is from six options. You get three tries.", "Tap the image to zoom. Each wrong pick reveals a hint.", "When you finish, see what it was and a fun fact.", "Difficulty rises through the week: Easy Mon-Tue, Medium Wed-Thu, Hard Fri-Sat, Genius Sun.", "Images are real, from Wikimedia Commons under free licences, and credited under each picture. A new one arrives at midnight, Sydney time."]}};
  MW_GAMES.forEach(function (g) { if (N[g.id]) g.normie = N[g.id]; });
  window.MW_EINSTEIN_N = window.MW_EINSTEIN_N || {}; MW_EINSTEIN_N.glimpsis = ["2026-12-09"]; MW_EINSTEIN_N.opacitis = ["2026-11-25"];
})();

// ---- Extra games with the normal game page (splash, top bar, How to play), kept out of the daily lists (4 Dec 2026) ----
window.MW_XGAMES = [
  {"id": "dactylosis", "normieMascot": true, "normie": {"kind": "Fingerspelling", "tagline": "An everyday word, fingerspelled. Read the hands, guess the word.", "quip": "Talk to the hand. Then read it.", "helpQuip": "Watch the vowels: they\u2019re the fingertips.", "help": ["Watch today\u2019s everyday word fingerspelled one letter at a time in the two-handed alphabet used in Auslan, BSL and NZSL. Normie mode: no medicine.", "The dots show how many letters. Replay as often as you like.", "Type the word. You get three tries; letters turn green (right spot) or yellow (in the word, wrong spot).", "Wrong guess one unlocks a clue. Wrong guess two unlocks step mode: go letter by letter at your own pace.", "Difficulty rises through the week: short and slow on Monday, long and fast on Sunday. Stuck? Open Learn the alphabet.", "A new word arrives at midnight, Sydney time. Every answer links to Auslan Signbank so you can see the real sign."]}, "kind": "Fingerspelling", "name": "Dactylosis", "path": "dactylosis/", "live": true, "from": "2026-10-28", "store": {"stats": "dac-stats", "day": "dac-day-", "labels": ["1", "2", "3", "X"], "distTitle": " (tries per solve)"}, "tagline": "A medical word, fingerspelled. Read the hands, guess the word in three tries.", "quip": "Talk to the hand. Then read it.", "helpQuip": "Watch the vowels: they\u2019re the fingertips. Thumb A, index E, middle I, ring O, little U.", "help": ["Watch today\u2019s word fingerspelled one letter at a time in the two-handed alphabet used in Auslan, BSL and NZSL.", "The dots show how many letters. Replay as often as you like.", "Type the word. You get three tries; letters turn green (right spot) or yellow (in the word, wrong spot).", "Wrong guess one unlocks a clue. Wrong guess two unlocks step mode: go letter by letter at your own pace.", "Difficulty rises through the week: short and slow on Monday, long and fast on Sunday. Stuck? Open Learn the alphabet.", "A new word arrives at midnight, Sydney time. Every answer links to Auslan Signbank so you can see the real sign."], "accent": "#B4452F", "accentDark": "#F59A80", "icon": "<svg viewBox=\"0 0 48 48\" fill=\"none\" stroke=\"#fff\" stroke-width=\"3\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M17 26V12a2.5 2.5 0 0 1 5 0v11\"/><path d=\"M22 22V9a2.5 2.5 0 0 1 5 0v13\"/><path d=\"M27 22V11a2.5 2.5 0 0 1 5 0v13\"/><path d=\"M32 24v-7a2.5 2.5 0 0 1 5 0v11c0 8-5 13-12 13h-1c-5 0-8-2-11-6l-5-7a2.6 2.6 0 0 1 4-3l3 3\"/><path d=\"M8 8l3 3M6 15h4M13 4l1 4\" stroke-width=\"2.2\"/></svg>"}, // Dactylosis back as a Labs game, 10 Dec 2026 (owner)
  { id: "dxtective-gauntlet", extra: true, back: "/", kind: "Weekly diagnosis challenge", name: "Dx Gauntlet", path: "dxtective-gauntlet/",
    tagline: "Ten cases in a row. One slip and it’s over.",
    quip: "Uncle Sherlock, a giant elk in a deerstalker, has set the cases. He thinks you’ll crack by case four.",
    dailyLine: "A new set of ten every Friday. Play any day.",
    helpQuip: "Fewer clues, more points. More nerve, more glory.",
    help: [
      "Ten past Dxtective cases in a row, the same for everyone that week.",
      "Read the clue, then pick the diagnosis from four. Clue 1 is worth 6 points, down to 1 point on clue 6.",
      "One wrong answer ends the run.",
      "Beat Uncle Sherlock’s score to win the week. Play as often as you like; a new set arrives every Friday."
    ],
    accent: "#4A3480", accentDark: "#B9A6E8",
    icon: '<svg viewBox="0 0 48 48" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="21" cy="21" r="11"/><path d="M29 29l11 11"/><path d="M16 21l4 4 7-8"/></svg>' }
];

// ---- 4 Dec 2026: the core 14, one fixed play order (Triviosis last). Archived games keep their pages and archives
// (they move to MW_XGAMES, so they drop out of the home page, Next, counts and streaks). Toxiquest is now a daily game. ----
(function () {
  // Grand Rounds un-archived 6 Dec 2026 (owner): it was the second best performing game on the
  // site by search while switched off — 78 clicks and 1,114 impressions over 16 months across
  // /grand-rounds/ and the old /grandrounds/ URL, behind only Zebritis.
  // 24 Dec 2026 (owner): Grand Rounds retired. Hand-written every week for 0-3 plays, the worst
  // return on the site for the effort. Its page and past quizzes stay up; nothing new is written.
  var ARCH = { suturix: 1, sudokrine: 1, sensitosis: 1, grandrounds: 1 } // 22 Dec 2026 (owner): Cryptoplexy revived, weekly, in the crossword run;
  window.MW_ARCHIVED = { suturix: 1, sudokrine: 1, sensitosis: 1, cryptogenic: 1, "dxtective-gauntlet": 1, triagic: 1, nomulous: 1, fridaemia: 1, dactylosis: 1 };
  MW_GAMES.filter(function (g) { return ARCH[g.id]; }).forEach(function (g) { g.archived = true; MW_XGAMES.push(g); });
  window.MW_GAMES = MW_GAMES.filter(function (g) { return !ARCH[g.id]; });
  MW_XGAMES.forEach(function (g) { if (MW_ARCHIVED[g.id]) g.archived = true; });
  MW_GAMES.push({ id: "toxiquest", kind: "Poisoning mystery", name: "Toxiquest", path: "toxiquest/", live: true, from: "2026-12-01",
    store: { stats: "tq-stats", day: "tq-day-", labels: ["1", "2", "3", "4", "5", "6", "X"], distTitle: " (clues per solve)" },
    tagline: "One poisoning mystery a day. Name the culprit.",
    quip: "Hana and Fizz host. Please don\u2019t lick either of them.",
    helpQuip: "Fewer clues, more stars. In real life, call the Poisons Information Centre on 13 11 26.",
    help: [
      "One of our mascots is unwell. Read the first clue and pick the culprit from eight suspects.",
      "A wrong pick reveals the next clue. Six clues in all, from subtle to obvious. You can also ask for the next clue.",
      "Solve it on fewer clues for more stars.",
      "Then read the treatment plan from the team that cracked it, and a tip to stay safe.",
      "Fictional cases for learning. A new case at midnight, Sydney time."
    ],
    accent: "#2E6B3A", accentDark: "#8FD18A",
    icon: '<svg viewBox="0 0 48 48" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 7h10M21 7v12L10 38a3 3 0 0 0 3 4h22a3 3 0 0 0 3-4L27 19V7"/><path d="M15 31h18"/><circle cx="21" cy="36" r="1.4" fill="#fff"/><circle cx="27" cy="35" r="1.4" fill="#fff"/></svg>' });
  // 16 Dec 2026 (owner): reordered from a day of real numbers. Reach falls steadily down the run,
  // so the two weakest finishers were sitting where fewest people ever got to them: Triviosis last
  // (20 reached it, 4 finished) and Morphemia near it (28% finished). The fast, visual games that
  // people actually finish now come early, the long ones sit in the middle, and the run ends on
  // Toxiquest, which 48% finish. Wordemic Long moved off third for the same reason: a long word
  // game straight after a word game, finished by 30%, right where momentum should be building.
  // 22 Dec 2026 (owner): the run order is no longer hand-written. Dxtective, Wordemic and Zebritis
  // are fixed 1-2-3; the game of the day takes 4th (shell.js picks it); the rest are ranked by how
  // commonly they are played. MW_POPULAR below is refreshed nightly by _scripts/popularity.py from
  // the presence service, so the order follows real use without anyone maintaining a list.
  //
  // Counts are normalised per active day, so a game that launched mid-window (Toxiquest, 1 Dec) is
  // not punished for having existed for less of it. A game with no data yet is NOT sent to the back:
  // it would never collect any. Those sit straight after the fixed three, newest first, until they
  // have numbers of their own.
  /* POPULAR:BEGIN - generated, do not edit by hand */
  window.MW_POPULAR = {"window_days": 28, "metric": "finishes", "generated": "2026-12-24", "counts": {"dx": 1022, "wordemic": 651, "zebritis": 573, "glimpsis": 562, "opacitis": 544, "labelosis": 504, "panelysis": 416, "comorbix": 383, "arrhythmix": 362, "linkase": 353, "gridectomy": 231, "triviosis": 228, "toxiquest": 191, "morphemia": 117, "wordemic-long": 91, "sensitosis": 22}};
  /* POPULAR:END */
  var FIXED = ["dx", "wordemic", "zebritis"];                      // always 1, 2, 3
  var FALLBACK = ["dx", "wordemic", "zebritis", "glimpsis", "opacitis", "labelosis", "panelysis", "arrhythmix",
                  "grandrounds", "comorbix", "linkase", "gridectomy", "triviosis", "wordemic-long", "morphemia", "toxiquest"];
  window.MW_ORDER = (function () {
    try {
      var P = window.MW_POPULAR || {}, C = P.counts || {}, W = P.window_days || 28;
      if (!Object.keys(C).length) return FALLBACK.slice();
      var today = new Date().toISOString().slice(0, 10), ids = {}, rest = [], fresh = [];
      MW_GAMES.forEach(function (g) { ids[g.id] = g; });
      // rate = plays per day the game was actually open during the window
      function rate(g) {
        var n = C[g.id];
        if (typeof n !== "number") return null;
        var live = W;
        if (g.from) {
          var d = Math.round((Date.parse(today) - Date.parse(g.from)) / 864e5) + 1;
          if (d > 0 && d < W) live = d;
        }
        return n / Math.max(1, live);
      }
      MW_GAMES.forEach(function (g) {
        if (FIXED.indexOf(g.id) >= 0 || g.archived) return;
        var r = rate(g);
        if (r === null) fresh.push(g); else rest.push({ g: g, r: r });
      });
      rest.sort(function (a, b) { return b.r - a.r || a.g.id.localeCompare(b.g.id); });
      fresh.sort(function (a, b) { return String(b.from || "").localeCompare(String(a.from || "")); });
      var out = FIXED.concat(fresh.map(function (g) { return g.id; }), rest.map(function (x) { return x.g.id; }));
      // keep any id the fallback knows about but MW_GAMES did not yield (variants such as wordemic-long)
      FALLBACK.forEach(function (id) { if (out.indexOf(id) < 0) out.push(id); });
      return out;
    } catch (e) { return FALLBACK.slice(); }
  })();
  // 5 Dec 2026: Mergeon and Basil + Clover sit in the one list with the rest, but always last, and they never take a heat badge.
  window.MW_PINNED = ["mergeon", "basil-clover"];
  window.MW_START = { medical: [["dx", 3], ["wordemic", 3], ["glimpsis", 3]], normie: MW_START.normie };
})();
