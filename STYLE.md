# Malady Wise standing style rules

Every scheduled task and puzzle writer must read and follow this file. It overrides older, conflicting rules in task prompts. The site owner updates it by asking Claude in chat.

## X: WORLD-DAY POSTS ONLY, SCHEDULED WEEKLY (27 Nov 2026, owner's decision; overrides EVERY X section below and every task prompt)
- The owner deleted all upcoming posts because the X tone was off. The only X posts now are world-day posts. Every other X step in task prompts (daily puzzles, 6pm posts, noon trend/pearl quizzes, weekly Shorts, Friday batches, late posts) is skipped: write nothing to _social/queue.json and don't touch _social/pearls-used.json. The Typefully and Shorts GitHub Actions are paused (triggers removed; restore from the comments in their .yml files).
- A weekly scheduled task (Fridays 4:33pm Sydney) lists the coming Saturday–Friday's world health days and notable world days (data/health-days.json, data/world-days.json), drafts one post per suitable day, and schedules each straight into Typefully (social set 354708, X only) for 12:30pm Sydney on that day, skipping any day that already has a Typefully post. It then sends the owner the list.
- Format (owner liked this, 27 Nov): post 1 = a short hook plus one guess question (A–C options or true/false), ending "👇", no link; post 2 = the answer with 2–3 verified numbers in plain words and a short source ("Source: Kirby Institute, Sept 2026"). No site links, no hashtags, at most one emoji per post, each post ≤280 characters. Sensitive days and calendar-only cultural/religious days: no post. Priority 4–5 days: light history or fun nods.
- Verify every fact on a reputable page; anything that can't be verified is cut, never scheduled. Flag calendar errors you find (e.g. a wrong date in health-days.json).

## NORMIE MODE IS FROZEN (24 Nov 2026, owner's decision; overrides EVERY task prompt, including their "UPDATE" blocks)
- Normie mode had under 1% of plays, so the owner froze it. The Medical/Normie switch is gone and every visitor gets Medical.
- Do NOT write, extend, swap, theme, check, test or report Normie content in any game (normie/ folders, normie*.json, "nfact", Normie Arrhythmix charts, Normie Glimpsis/Opacitis images, Normie Grand Rounds, Normie trivia). Skip every Normie step in a task prompt, and don't flag Normie puzzles as running low.
- Leave the existing Normie files exactly as they are (parked, not deleted).
- Don't mention Normie mode anywhere on the site, in X posts, the Weekly Dose or emails.
- Mergeon is LIVE (an arcade game), not parked: treat any "Mergeon (parked)" wording in a prompt as out of date.

## CORE GAMES ONLY (4 Dec 2026, owner's decision; overrides EVERY task prompt, including their UPDATE blocks)
- Live games, in play order: Dxtective, Wordemic, Glimpsis, Opacitis, Anatomegaly, Zebritis, Panelysis, Arrhythmix, Comorbix, Linkase, Gridectomy, Morphemia, Toxiquest, Triviosis. Arcade games (Mergeon, Basil + Clover) stay.
- ARCHIVED (pages and past puzzles stay; write, swap, theme, test and report NOTHING new for them, and never flag their runway): Dx Gauntlet, Dactylosis, Grand Rounds, Fridaemia. Never post about, link or promote archived games on X. **Lunicorn is NOT archived** (owner, 29 Dec 2026): "Lunicorn is active. Unarchive." It carries `moon: true`, so it joins the grid on the day of a full moon and is absent the rest of the month; its moon dates run to 2035, so it needs no new puzzle writing. **Cryptoplexy is NOT archived** (owner, 29 Dec 2026): it was revived on 22 Dec and put back in the daily run on 28 Dec, so it is on the main grid, it is in MW_ORDER after Sudokrine, and it needs new puzzles like any other live game.
- **This line used to list Suturix, Sudokrine and Sensitosis as archived, and that nearly took a live game dark** (fixed 29 Dec 2026). All three were un-archived on 18 Dec and keep getting new puzzles; Suturix is in the daily run and counted. The stale line said to write nothing for them and never flag their runway, so nobody noticed Suturix and Sensitosis were two days from running out. When a game comes back, fix THIS line as well as the code: `_scripts/runway.py` now keeps its own `ARCHIVED` list and is the thing to trust for runway. Sudokrine "fact" lines no longer matter.
- LABS (6 Dec 2026, owner), at /labs/: Nomulous, Triagic, Lunicorn, Fridaemia, Stackulus, Bunkemia (lab/bunkemia/) and Gaslitis (lab/gaslitis-r8q/). Not archived — they are live, outside the daily run, and don't touch streaks or counts. They were shelved before they had a chance to find anyone. None needs new content: each loops its own bank, randomises, or is generated, and Lunicorn's moon dates run to October 2033. So write nothing new for them and never flag their runway, but do keep them working. Built by _scripts/labs_page.py. Linked from /medical-games/ only, not the main nav. All seven checked 6 Dec 2026: load clean, no console errors, no failed requests.
- ARCHIVED 6 Dec 2026 (owner): puzzle runs. The owner found them clunky. The nine pages under /runs/ stay and still play, and keep their collapsed index of every past puzzle in that specialty, which is worth something in search. Removed: the specialty row on the home page, the in-game Next-puzzle bar (?run=<slug>), and their CSS. _scripts/runs_tag.py and _scripts/runs_pages.py are kept but are not part of any build; don’t write, extend or promote runs, and never link them from the home page or X.
- Grand Rounds is RETIRED (24 Dec 2026, owner; see the ARCH note in assets/games.js): hand-written every week for 0-3 plays, the worst return on the site for the effort. Its page (/grand-rounds/, folder grandrounds/) and past quizzes stay up, with quizzes already written to 7 Feb 2027; write nothing new and never promote it ("every Sunday", "Try next" links). It was briefly live again from 6 Dec 2026 because it did well in search (78 clicks and 1,114 impressions over 16 months), which is why its archive link stays on /medical-games/. Promotions removed from /about/, /weird/, /triviosis/, /zebritis/, /cryptoplexy/ and /medical-specialty-quiz/ on 1 Jan 2027.
- TOXIQUEST is a daily game (from 1 Dec 2026), Medical only, built like Dxtective: toxiquest/puzzles/YYYY-MM.json = [{date, number, difficulty, case}] (difficulty by weekday like the other daily games) and toxiquest/bank.json {cases: {id: case}} — read its "_about". Each monthly build writes one NEW case per day through the end of next month: a mascot patient (default female), 6 clues hardest first as [label, text] (Symptoms, Exam, Course, Tests, History, Evidence), 8 suspects [{n, name, src, toxin}] with exactly one culprit "ans", answer/toxin, "win" explanation + pearl, "plan" = the treating team's treatment plan (antidote and supportive care, Australian practice, verified against reputable sources), "recov", a safety "tip", and "why" for each wrong suspect. Reuse an existing case's drawings with "art_from": "<case id>". Educational only: never methods, doses for harm or "how to poison". Global audience; about 1 in 4 cases may be Australian (snakes, spiders, jellyfish, plants). Test with ?date= in Playwright.

## Daily goal badges: the top two tiers are meant to be out of reach (27 Dec 2026, owner's call)

- The ladder is Bronze 3, Silver 6, Gold 9, Platinum 12, Diamond 15, Obsidian 18, Iridium 21, on the most puzzles finished in a single day. It lives in `BADGE_DEFS` in `assets/shell.js` under the `goal` metric.
- **Updated 27 Dec 2026, later the same day:** Quantosis, Sensitosis, Nomulous and Bunkemia moved from Labs into the daily run; the owner then confirmed Sudokrine, Suturix, Triagic, Mergeon and GP School all stay **out of** it. The ceiling is now 18 counted games. With 20 counted games (28 Dec), Diamond 15 and Obsidian 18 are both reachable, and **Iridium 21 still cannot be earned by anyone**. That remains deliberate. Both top tiers stay flagged secret, so they show as `???` and nobody sees a goal they cannot reach; Iridium goes live on its own once the run passes 21 games.
- So: do NOT "fix" the ladder by lowering 18 and 21 to match the ceiling, and do not report them as broken in a health check. Leave the round numbers alone.
- Labs games never count toward the goal, the same as the streak and the "left today" count. Weeklies do count, because a weekly puzzle finished today is still a puzzle finished today.
- The metric is the best day ever, not today's running total: today's count would un-earn every badge overnight.

## New games launch in Labs (27 Dec 2026, owner's rule; applies to EVERY new game from now on)

- A new game goes to Labs first, never straight into the daily run. Labs is where it proves itself.
- Three steps, all of them needed:
  1. Add the game to `LAB_G` in `assets/shell.js`, which keeps it out of the daily game tiles and out of the streak, and bump the shell.js `?v=` everywhere.
  2. Add a card to `labs/index.html`, in the same shape as the others, with a `<small>` line saying how it keeps itself stocked.
  3. Register it in `assets/games.js` as usual, so it still gets the normal splash, top bar and How to play.
- Every new game gets its OWN mascot: an entry in `MW_MASCOTS` (name, what, vibe, about 20 cheer lines, a story) and art at `assets/mascots/<id>.svg`, 120x120, flat shapes, in the house palette. Don't reuse another game's mascot, and check it doesn't duplicate an animal already in heavy use (there are already two owls).
- Moving a game out of Labs and into the daily run is the owner's call, not an automatic graduation.

## Arrhythmix schedule and Zebritis rarity (4 Dec 2026, owner's decision; overrides EVERY task prompt)
- Arrhythmix (Medical) runs **Mondays, Wednesdays and Fridays from 7 Dec 2026** (owner, 6 Dec 2026; it previously ran Mondays and Thursdays, and the planned Tue/Thu/Sun switch for 1 Jan 2027 was dropped). It is pre-scheduled in arrhythmix/puzzles/puzzles.json to 31 Aug 2027 and reserve.json is intentionally empty. Do NOT write new reserve ECGs, don't flag the empty reserve, and only add Arrhythmix days past the last scheduled date. Topical swaps may still reorder existing scheduled entries (keep "seed", date, number).
- Zebritis rarity scoring is now possible WITHOUT any key: GET https://mw-presence.onrender.com/gcev?prefix=zebritis-answer/&days=120 returns {"ok":true,"counts":{"zebritis-answer/YYYY-MM-DD/N/answer-slug": visitors}} (cached 6 h; "none" slug = no score). Suggestions: prefix=zebritis-suggest/. Use it for the monthly task's ZEBRITIS RARITY step (plays per prompt = sum of its counts incl. "none"; re-tier only prompts with 100+ plays, apply the new tiers to future reuse of the same set and to idea-bank copies, never to past dates). If it returns ok:false, skip the step and report the "why".

## Design and readability rules (owner's request, 26 Nov 2026; apply to every new page, diagram and printable, and fix old ones when touched)
- Diagrams: labels never overlap outlines or each other; give every SVG label a halo (stroke in the background colour, paint-order: stroke). Keep even padding on all sides of the drawing.
- Captions are real HTML text in a <figcaption>, 8–12px under the image, never baked into the picture (WCAG 1.4.5, images of text). Related things sit close together, unrelated things further apart (Gestalt proximity).
- Spacing scale: multiples of 4/8px. Body text 16px+ on screen, line-height 1.45–1.6, lines about 50–75 characters. Headings clearly larger than body, but not shouting.
- Bold the scannable label at the start of list items (e.g. "Snoring: …"), key numbers in scoring keys, and nothing else.
- Printables and any print view fit one A4 page, small brand line on top, heading 14–16pt, body 10–11pt, never faint grey text.
- Check every new visual at 390px and print before publishing; look at the screenshot.

## No lazy psychogenic labels (owner's rule, 25 Nov 2026; applies to EVERY game, case, quiz, post and page)
- Never stereotype patients, especially women and girls, with labels such as anxiety, panic, hyperventilation, "stress", FND, IBS, globus, functional or somatic symptoms, health anxiety or "hysteria" as a shortcut that dismisses them.
- If one of these is the answer, the case must show the work-up that earned it: red flags asked, the relevant tests done and normal (e.g. ECG, glucose, ketones, D-dimer/Wells, coeliac serology, FBC, iron, pregnancy test), and the serious differentials named and excluded. Put that evidence in the clues or stem, not just the explanation.
- FND is a rule-IN diagnosis made on positive signs by a clinician, never a diagnosis of exclusion or of who the patient is. IBS and functional disorders are positive diagnoses with real biology.
- Explanations model trauma-informed, respectful care: believe the symptoms, explain the diagnosis, ask about trauma gently and only when relevant, and use neuro-affirming language for autistic and ADHD patients (e.g. different interoception or communication, sensory overload, meltdown/shutdown, not "behaviour" or "attention-seeking").
- Don't let a psychiatric or neurodivergent history close the case: diagnostic overshadowing is a classic trap worth teaching.
- Mix sexes across cases; a woman's symptoms are never "probably anxiety" because she is a woman. Where it fits, flip the stereotype (the missed heart attack, the missed coeliac, the missed endometriosis).
- "Hysteria" only ever appears as history being critiqued.

## Clear enough for an autistic or ADHD reader (owner's rule, 13 Dec 2026; applies to EVERY page, sheet, quiz, case and post)

This is a writing rule, not an accessibility bolt-on, and it makes the content better for everyone. A reader who takes language literally, or who runs out of attention three paragraphs in, is the reader these rules are written for.

- **Give the number.** Never "most people", "often", "may help", "can reduce". Write "about 7 in 10", "about 1 in 20", "cuts pain by around 30%". If the number is not known, say "nobody has measured this properly" — that is information. Hedging is not.
- **Say how well a treatment works, in plain words, every time one is named.** "Helps about 1 in 3 people", "shortens it by about a day", "works for roughly half, and nobody can predict who". Where the evidence is thin, say so in the same sentence. No NNT, no odds ratios, no relative risk without the absolute number beside it.
- **Time gets numbers too.** Not "soon", "a while", "shortly". Write "2 to 3 days", "within an hour", "6 to 12 weeks before you notice anything".
- **Sarcasm is fine (owner, 13 Dec 2026). Keep it away from the facts.** Autistic readers are not a monolith and plenty write and enjoy sarcasm; treating it as off limits is its own stereotype. The line is subject, not style: be as dry as you like about myths, hype, wellness grifters and the people who say "have you tried yoga", and never about what a treatment does, what a dose is, what a number means or what someone should do next. A reader must never have to work out whether a clinical sentence was meant straight. Where a sarcastic line sits next to a clinical one, the clinical one says the plain fact in its own sentence.
- **No unexplained idiom or metaphor.** A metaphor that carries real explanatory weight is fine if the plain fact sits next to it. Decorative idiom goes.
- **Never "just".** "Just try yoga", "just relax", "just take it easy" minimises, and these readers have heard it their whole lives. Quote it only when the point is that it is unhelpful.
- **One idea per paragraph, and keep them short.** Lead each list item with a bolded label so it can be scanned rather than read.
- **Put the answer first.** The lede says the thing. Do not build to it.
- **Say what happens next.** What the appointment involves, what the test feels like, how long it takes, what the result means, who rings whom. Uncertainty about process is its own symptom.
- **Keep structure predictable.** The same headings in the same order across sheets of the same type, so a returning reader knows where to look without rereading.
- **Nothing that moves, flashes or plays on its own.** Motion starts on a click, and respects prefers-reduced-motion.
- **Neuro-affirming by default,** per the psychogenic-labels rule above: different, not deficient; sensory overload, meltdown and shutdown, not "behaviour".

## Healthy, regular representation (no quotas)
- NO fixed quotas. Ignore any "at least half" figure mentioned in a task prompt. The goal is healthy, regular, natural coverage, not 1 in 20 like before, and not forced into every puzzle.
- Rough guide: women should feature often (people, patients, discoveries, sport) across every game each week; the groups below should each appear several times a month across the games.
- Groups to cover regularly and respectfully:
  - Women: women scientists, doctors, nurses, inventors, athletes and historical figures (e.g. Rosalind Franklin, Gertrude Elion, Virginia Apgar, Tu Youyou, Françoise Barré-Sinoussi, Elizabeth Blackwell, Mary Seacole). Women's health: menopause, endometriosis, PCOS, pregnancy and postpartum, gynaecological and breast cancers, autoimmune disease, heart disease in women, the research gender gap. Dxtective patients are women often, not just for "women's" conditions.
  - Indigenous and First Nations health (global: Aboriginal and Torres Strait Islander, Māori, Native American, Sámi, Inuit etc.): achievements, history, health gaps, traditional knowledge where well-sourced.
  - Disability: conditions, accessibility, assistive tech, disabled clinicians, athletes and inventors, Paralympics.
  - Also: LGBTIQA+ health, low-socioeconomic and rural/remote health, refugee and migrant health, older people, global south and people of colour in medicine and history.
- Normie mode: same idea in history, inventions, sport and culture.
- Tone: warm and factual; sass targets the guess or the myth, never a group. No tokenism or stereotypes.
- Sass level: be liberal. Every fact sheet, medicine guide and hub gets at least 2 `<p class="sass">` lines with real bite, and more wherever there is room and it fits (no upper limit; tone down only for gentle topics) (aim at myths, hype, unhelpful advice-givers and the condition itself, never the patient). Example: "Feel like punching the next person who tells you to 'just try yoga'? Fair." Gentle topics (dementia, premature birth, life-threatening infection, poor-outlook cancers) get none. After regenerating pages run `python3 _scripts/sass_lines.py` (adds a lede line where missing); `--report` lists pages with fewer than 2.

## Correct anatomical words are fine
- Morphemia (both modes) and other word games may include correct anatomical and physiological words even if some find them crude: anus, anal, vagina, vulva, penis, scrotum, semen, faeces, rectum, labia, clitoris, nipple, areola, orgasm, etc.
- Still exclude slurs, swearing and slang (e.g. crap, piss, boobs, tits).

## Health days in Normie mode
- On health-awareness days, Normie gets a light, basic version of the theme: Normie Triviosis on a layperson-friendly, weird-but-true angle (e.g. Stroke Day → your amazing brain; Radiology → X-rays and Marie Curie), plus one other Normie puzzle where it fits naturally. Fun, non-technical, respectful; skip "sensitive" and "au" days.

## Beyond humans: animals, plants, fungi and bees (One Health)
- Puzzles and questions regularly stretch medicine past humans: animal medicine and vets, zoonoses, bees and pollinators, plant disease and plant medicines, fungi (including the human pathogens and the useful ones, like penicillin), venoms, parasites, marine life. Weird but true wins.
- Use them on matching days and news: e.g. World Wildlife Day (3 Mar), Fascination of Plants Day (18 May), World Bee Day (20 May), World Zoonoses Day (6 Jul), World Rabies Day (28 Sep), World Animal Day (4 Oct), plus animal and plant stories in the news (outbreaks in animals, bird flu, crop blights, new species, bee die-offs). Check data/health-days.json for the full list.
- Normie mode can use the plain, fun version (animal facts, plants, nature) with nothing medical.
- Current news nods: every daily build and the trending refresh work in a few nods to this week's health and science news (from data/trends.json and the latest Weekly Dose), themed sideways and never giving an answer away. Keep tragedies factual and kind.

## Zebritis: five prompts a day (owner's rule, 14 Dec 2026)

- Every day has **five** prompts, not three. This starts 1 January 2027; days before that stay as built.
- Toxiquest keeps running after Toxicology December. It is an ordinary daily game now, not a
  one-month event, so nothing on the site should call it a December thing.
- TOXIQUEST BANK: toxiquest/puzzles/YYYY-MM.json only points at case ids in toxiquest/bank.json,
  so the bank is the real runway. As at 20 Dec 2026 the bank holds 70 cases and 61 are used
  (December and January), leaving 9 — not enough for February. Before writing any Toxiquest
  month, count the unused cases; if there are fewer than 40, write new ones into the bank FIRST,
  following the format of the existing entries and the scene list, and never reuse a case id in
  the same 180 days. A month that repeats an earlier case is a bug: 31 Dec 2026 was originally
  set to case file 001, which had already run on 1 December.

- Monthly theme arcs live in the puzzles, not in the home-page pearl. The pearl system
  (assets/pearls.js, the pearl() function, the toxdec badge) has been dead code since the
  one-minute pearl was removed on 23 Nov 2026: pearls.js is loaded by nothing. Owner left it
  in place on 20 Dec 2026, but do not build a theme on it.
- Tropical January 2027: the five Fridays (1, 8, 15, 22, 29 Jan) carry the theme. Each one has
  a tropical fifth Zebritis prompt and a tropical Wordemic Long word, building to World
  Neglected Tropical Diseases Day on 30 Jan and World Leprosy Day on 31 Jan, which the monthly
  build had already themed. Displaced Wordemic Long words are kept in
  wordemic-long/puzzles/reserve.json rather than thrown away.

- There is no Super Zebritis any more. Wednesday is an ordinary day.
- Zebritis is five prompts a day from 1 January 2027. December still runs three a day,
  except the Wednesdays already written with five (23 and 30 Dec), which are left alone
  rather than throwing away written prompts. ON 1 JANUARY: drop the "(three a day until
  then)" clause from the Zebritis help line in games.js.
- Each prompt keeps the usual shape: a closed, complete answer list, every answer scored 1, 3, 6, 10 or 20 by rarity, and **exactly one answer at 20** (the unicorn).
- Lists of four or five answers are too thin for a five-prompt day to feel varied. Aim for eight or more, and keep a mix of list lengths across the five.
- Spread the five across different areas, so a day is not five anatomy lists in a row.

## Quiz options: no free answers (owner's rule, 13 Dec 2026; applies to EVERY quiz page, bank question and Triviosis set)

From playing the fatty liver quiz: several questions could be answered without knowing anything, because the options gave it away. A player should have to know the fact. `python3 _scripts/quiz_check.py` lists the offenders.

- **Every distractor must be something a reasonable person could believe.** No throwaways: "Weight loss doesn't help", "Nothing at all", "A misdiagnosis that needs no treatment". A wrong option that nobody would pick is not an option, it is padding.
- **Same category as the answer.** If the answer is a liver score, the other three are liver scores, not eGFR and HbA1c. If the answer is an antibiotic, the others are antibiotics. Pulling distractors from unrelated domains lets a player find the answer by elimination without knowing it.
- **Never three negatives and one positive, or the reverse.** "No, only with obesity / Only children can / Only heavy drinkers can / Yes, especially with diabetes..." is a free mark. If the answer is "yes", at least two distractors are affirmative too, each wrong for its own reason.
- **Keep the options about the same length.** The correct answer is routinely the longest and most qualified one, which is a tell experienced quizzers play on. Either trim the answer or give the distractors the same level of detail.
- **Don't let the quiz's own subject appear only in the answer.** On a coeliac quiz, "coeliac antibodies" standing among three unrelated tests answers itself.
- **No "all of the above" or "none of the above".**
- **Avoid absolutes in distractors** ("always", "never", "100%"), which trained guessers know are usually wrong.
- **A question must not repeat another in the same round,** in wording or in what it tests. The engine drops duplicates by stem and by correct answer, but write them distinct in the first place.

## Einstein and Genius must be genuinely hard
- Einstein puzzles in every game must be clearly harder than Genius: obscure but real and fair (specialist, archaic or rare terms; rare letters; no gimmes). If a doctor would get it in one look, it's not Einstein.
- Wordemic: take Einstein answers from tier 1 of wordemic/hard-bank.json first, Genius Sunday answers from tier 1 then tier 2, and Hard days may use tier 3. Remove each word from the bank once it's used. When the bank runs low, add similar words (obscure anatomy, archaic terms, histology, rare signs) and add every new answer to wordemic/words.txt.
- Every game has an Einstein tier, including Glimpsis, Opacitis, Panelysis, Arrhythmix, Cryptoplexy and Grand Rounds. Daily games: about 1 day in 50. Weekly or twice-weekly games (Arrhythmix, Cryptoplexy, Grand Rounds): about once every 6–8 weeks. When building puzzles, pick the next Einstein date for each game you build, set that entry's "difficulty" to "Einstein", and add the date to MW_EINSTEIN in assets/games.js (keep earlier dates).
- Image games (Glimpsis, Opacitis): Einstein = a subtle or rare finding, a sparse one-line context, five close lookalike options and hints that make you think rather than give it away.

## Owner's name
- Never put the site owner's name anywhere on the site, in public files, commit messages, code comments or data notes. Use "Malady Wise" or "a Malady Wise GP".

## Neurology and psychiatry curiosities
- data/neuro-psych-bank.json holds ~60 checked seeds (Oliver Sacks cases, odd syndromes, psychiatric history). Puzzle writers (Triviosis, Grand Rounds, Zebritis, Dxtective, Word of the week, Cryptoplexy clues) should use at least 2–3 a month, spread across games, without repeating a seed within 3 months.
- data/weird-bank.json holds ~50 weird and wonderful conditions (scombroid, ciguatera, carotenaemia, foreign accent syndrome, purple urine bag syndrome…) plus starter questions. Use 2–3 a month across Triviosis, Grand Rounds, Zebritis and Dxtective; link the fact sheet when an item has a "page"; mark used items.
- Tone: fascinated and respectful. These are real people's experiences; never mock patients or make a diagnosis the punchline.
- Re-check each fact against a reputable source before publishing and write all wording fresh (no quoting books).

## Weekly specials: one long or extra version per game (owner's rule, 14 Nov 2026)
- Mon: Morphemia Max (nine letters). Tue: no Glimpsis special (Glimpsathon retired 29 Dec 2026, owner: every day is one image again). Wed: no Zebritis special (Super Zebritis retired 14 Dec 2026, owner: every day is five prompts now). Thu: Super Comorbix (five groups of five, five mistakes, "super": true, moved from Tue on 5 Dec 2026; build overlapping groups where some words fit two groups but only one full solution works). Fri: no Wordemic special (Long Friday retired; Wordemic Long is daily). Sat: Long Linkase (moved from Thu on 5 Dec 2026). Sun: Anatomegaly Full Body (all five diagrams). Arrhythmix runs Mon, Wed and Fri (owner, 6 Dec 2026; was Mon and Thu, and the planned Tue/Thu/Sun switch was dropped). The 112 future ECGs were re-dated onto Mon/Wed/Fri in order; past dates untouched. Normie Arrhythmix is still Thursdays, because Normie is frozen.
- Long Linkase (every Saturday, from 5 Dec 2026; was Thursday): chain of 9 words (7 hidden, 7 strikes), "long": true in the day’s JSON. Every adjacent pair must be a real compound or common phrase. The monthly puzzle build writes Saturdays this way.
- Sensitosis and Anatomegaly day files always hold five rounds. On ordinary days the game shows one (Sensitosis: the first standalone round; Anatomegaly: the first round with a diagram), so put the best standalone item first.
- Still to come (need engine work): Big Grid Gridectomy, a longer Suturix board, Panelysis and Opacitis double days, Dxtective Hard Case. Don't fake these in puzzle files.

## Wordemic and Wordemic Long
- Long Friday is retired (owner, 14 and 16 Dec 2026). Daily Wordemic is five letters and six tries EVERY day, Fridays and Einstein days included. Never write a longer answer in wordemic/puzzles/ and never mention "longer words on Fridays" in site copy or X posts.
- Longer words live in Wordemic Long (/wordemic-long/), daily since 11 Dec 2026: eight to ten letters, puzzles in wordemic-long/puzzles/. Tries: 7 for eight or nine letters, 8 for ten.
- Past long Fridays stay in the Wordemic archive, so the engine still handles other lengths.
- Guess lists: every length needs wordemic/wordsN.txt (lowercase, one per line, sorted); words6-7 and words9-15 are built from suturix/words.txt + dictionary/medical-au.txt (words8.txt as before). Add every new answer to its list. Run `python3 wordemic/check.py` after every Wordemic change (it must print OK).
- words8.txt sources: the site's Suturix and medical word lists, Webster's 2nd (public domain, via the MIT english-words package), plus plurals and verb forms of those words found in the wordfreq frequency list.

## Normie Morphemia daily theme (from 2026-11-19)
- Every Normie Morphemia puzzle has `"theme": {"name", "words"}`: a fun everyday category (e.g. "Health and wealth", "Scrooge", "Bath time") with at least 5 puzzle words, always including a pangram. Theme words score double (shown with ⭐). Hand-pick the words, then recompute `max` with theme words doubled. Medical mode keeps medical-word doubling.

## Morphemia Max (Mondays, from 2026-11-16)
- Every Monday (Sydney date) Morphemia is **Morphemia Max** in Medical and Normie modes: nine letters (centre + 8 outer) on a round hive, words of 5+ letters, difficulty "Hard". Always spell it "Morphemia Max" (front-page tag "🐝 Max Monday"). Replaces the archived "Super Morphemia" idea.
- Puzzle format = the normal one plus `"min": 5` and `"variant": "max"`, with an 8-letter `outer`. The engine switches to the nine-letter hive automatically.
- When building a month, make every Monday a Max puzzle with `python3 morphemia/build_max.py YYYY-MM-DD:pangram:centre ...` (add `--normie` for Normie) after writing the normal days. Pangram = a word with exactly 9 distinct letters (Medical: a recognisable medical word, e.g. HAEMATOLOGY, AUDIOLOGIST, HIPPOCAMPUS; Normie: an everyday word, e.g. SNOWFLAKE, FLAMINGOS). Pick a centre that gives 30-110 words (the script prints the count). Keep Einstein days (MW_EINSTEIN.morphemia) as normal seven-letter Einstein puzzles, not Max.
- Scheduled to 2026-12-21 (Medical and Normie).

## Glimpsis: Glimpsathon Tuesday and practice (17 Nov to 29 Dec 2026, RETIRED)
- **Retired 29 Dec 2026 (owner): "remove Glimpsathon as a special day, just leave normal".** Tuesday is an ordinary
  daily from 30 Dec 2026. Nothing links to Glimpsathon any more: the `special` key is off the Glimpsis game entry, the
  promo box above the daily is empty, Tuesday is blank in DAYGAME, and the copy is out of the page, about.js and the
  FAQ JSON-LD. The eleven written Glimpsathons and their images stay on disk, and the four Tuesday dailies from 15 to
  29 Dec stay hidden (`TUE_FROM`/`TUE_TO` in glimpsis.js, matched in check.py), because two of their images were used
  in a Glimpsathon and unhiding them would repeat a picture. Everything below is the record of how it ran.
- Every Tuesday (Sydney date) from 2026-11-17 was **Glimpsathon** ("Ten on Tuesday"), in Medical and Normie modes: 10 images in one go, one pick each, one scored attempt, score out of 10 (time shown, not penalised). From 15 Dec 2026 (owner) Glimpsathon replaces the daily image on Tuesdays: the page opens straight into it, finishing counts as that day’s Glimpsis (done tick and streak; a win is 5/10 or better), and Tuesday daily entries from then on are never shown (the monthly task can skip writing them). Before 15 Dec the daily still ran alongside. Always spell it "Glimpsathon".
- Files: `glimpsis/puzzles/athon/YYYY-MM-DD.json` (Medical) and `glimpsis/puzzles/athon/normie/YYYY-MM-DD.json` (Normie): `{"date", "number" (#1 = 2026-11-17, +1 each Tuesday), "items": [10]}`. Each item uses the daily format minus hints: `difficulty`, optional one-line `context`, `img{url, source, page, author, licence, licence_url, alt}`, `answer`, `wrong[5]`, `why` (one line), `pearl` (short). Items ramp 3 Easy, 3 Medium, 3 Hard, 1 Genius.
- Images: `glimpsis/img/athon/YYYY-MM-DD-NN.jpg` and `glimpsis/img/athon/normie/YYYY-MM-DD-NN.jpg` (NN = 01–10; never descriptive names). Same "Image sources" rules as the daily: allowed licences only, look at every image, crop to the sign (no faces, children's faces or genitals), add " (cropped)" to the author.
- Rules: never reuse an image used anywhere in Glimpsis; no answer repeated within a Glimpsathon; no Glimpsathon answer repeated in any Glimpsathon within 90 days; a Glimpsathon answer may match a daily Glimpsis answer only if that daily was more than 60 days earlier (with a different image), and never the same day's or the next 7 days' daily answer. No giveaways and lookalike rules apply as for the daily. Exception (16 Dec 2026): Tuesday daily entries from 15 Dec 2026 on are never shown, so their images and answers may be used in a Glimpsathon (check.py allows it). Used so far: Pityriasis versicolor and Periodontitis.
- Image sources, in order (5 Dec 2026, owner): **CDC PHIL is the default.** `python3 _scripts/phil_find.py "<sign>"` to search, `python3 _scripts/phil_fetch.py <plan.json>` ({date, pid, alt}) to download. Everything in PHIL is public domain, the credit is "CDC/ <name>", and wwwn.cdc.gov is not rate limited. PHIL is strong on infectious disease and weak on general dermatology, ophthalmology and nails, so Wikimedia Commons (`glim_find.py` / `glim_fetch.py`) stays as the fallback for what PHIL does not have. Both write the same `/tmp/claude-0/glim_img.json`, so the month build takes either.
- Commons rate limiting: this build machine shares a cloud IP that Commons 429s on most requests, API and image host alike, and `Retry-After` is only seconds. Expect roughly 5 images per two hours from Commons. Never assume a Commons run will finish; take what lands and fall back.
- Other sources were checked on 5 Dec 2026 and are all unreachable from the build machine (the egress proxy allows no other host): Open-i/NLM, Openverse, Europe PMC, NCBI, Flickr, phil.cdc.gov itself. Only `wwwn.cdc.gov/phil/` and Wikimedia are reachable. Don't go looking again without testing the host first.
- Writing rules (owner, 15 Dec 2026): the picture does the work. `context` is vague: age, sex, setting, how long. Never the clinching history (e.g. no "after a urethral infection" for reactive arthritis, no "Norwegian fisherman" for Dupuytren's, no "on dialysis" for calciphylaxis, no "silvery" for psoriasis). Hard and Genius mean a subtle sign or a rare lookalike, not a rare word solvable from the text. Wrong options are close lookalikes only (no melanoma/anthrax-style throwaways, no wrong body site, no duplicate names like cherry angioma + Campbell de Morgan spot), with no explanatory brackets. Each item has `look` (one line: what to look for), shown with `why` and `pearl` on the answer card. Images: the sign must be obvious at phone width, ideally 600px+ wide; skip faint, tiny or arguable images.
- ~~The monthly Glimpsis task fills every Tuesday's Glimpsathon to the end of next month, both modes.~~ Retired 29 Dec 2026: write the Tuesday **daily** instead, like any other day. `python3 glimpsis/check.py` validates them (10 items, all fields, files exist, licences, uniqueness rules).
- **Sign spotting practice** (Normie: "Close-up spotting practice") replays 5 random past daily images a round (dates before today only), with no repeats in a session. It never counts towards stats, streaks or shares and needs no new content.

## Zebritis: medication side-effect prompts (owner request, 25 Nov 2026)
- At least one prompt a week (any day): "Name a well-known side effect of <medicine>", using a closed list from Australian prescribing information or a standard text, named in the note.
- Pick medicines with memorable, varied lists: amiodarone, lithium, isotretinoin (done Dec 2026), then e.g. methotrexate, sodium valproate, carbamazepine, clozapine, corticosteroids, metformin, SGLT2 inhibitors, ACE inhibitors, statins, ciprofloxacin, doxycycline, hydroxychloroquine, minocycline, phenytoin, tamoxifen, warfarin.
- Common effects score low (1), classic exam ones middle (3), rare but real ones high (6). Generous aliases (plain words and jargon).

## Zebritis: ranked statistics prompts
- Ranked statistics prompts ("top N", "most", "least", "leading", e.g. the 10 leading causes of death): give each answer its rank per the named source as a 5th element, plus a short value as a 6th if the source gives it readily: `["Stroke", 1, ["CVA"], "Stroke", 2, "6.8m deaths"]` (pad missing synonyms/title with `[]`/`null`). Add a short prompt-level `"src"` line, e.g. `"src":"WHO Global Health Estimates 2023"`. Ties share a rank. Never reorder `a` (saved games store answer indices). If the order cannot be confirmed from the source, leave the prompt unranked.

## Daily themes: spread across many games (from Nov 2026)
- A themed day should be felt across the whole site, not just Triviosis. On every `kind: "day"` entry in data/health-days.json (and the first day of a `week`), theme **at least 4–5 games** (Medical and, where there's a `normie` block, Normie too), using a broad web of associated ideas, not only the day's literal topic.
- Brainstorm the association web first (10–20 words/ideas), then spread them: e.g. **World Tsunami Awareness Day** → water, waves, islands, boats and ships, sun and heat, earthquakes, drowning (gentle), crush injury, cholera and leptospirosis, salt water, Japan, tides, seasickness, hypothermia, triage, rescue, lifeguards, sea creatures.
- Where each game fits:
  - **Triviosis:** all 10 questions on the theme (already standard).
  - **Wordemic / Morphemia / Suturix / Linkase:** answers, centre letters or word chains drawn from the web (e.g. WAVES, ISLET, VIBRIO, CHOLERA, SALINE; "boat → sickness → nausea").
  - **Gridectomy:** several clues on the theme, or a themed mini (e.g. TIDE, OAR, SALT).
  - **Comorbix:** one or two of the four groups on the theme (e.g. "things with tides", "water-borne infections").
  - **Zebritis:** one prompt on the theme (e.g. "Name a water-borne disease", "Name a country made up entirely of islands").
  - **Dxtective / Panelysis / Glimpsis / Opacitis / Sensitosis / Anatomegaly:** a fitting case, result, image, test or body part when one exists naturally (e.g. near-drowning, hyponatraemia, cholera rice-water stool, lung on X-ray). Don't force it.
  - **Cryptoplexy / Grand Rounds:** a few themed clues or questions when the theme lands on their day.
- Keep every themed item factually checked and kind. "gentle" days: respectful, no jokes about the condition. "sensitive" days: no themed puzzles. Fun and country days: playful, never mocking people.
- **No giveaways (from 8 Nov 2026).** The day's name must not hand players an answer. On a themed day, no guess-the-answer game (Dxtective, Wordemic, Panelysis, Glimpsis, Opacitis, Arrhythmix, Anatomegaly, Linkase, Zebritis unicorns, Gridectomy/Cryptoplexy answers, Comorbix group names) may have as its answer the day's namesake person, condition or object, or an obvious synonym. E.g. on Marie Curie's birthday Dxtective must not be Curie or radiation sickness; use something one step away (an X-ray finding, a Polish-born scientist's rival, glow-in-the-dark watch dials, a radiotherapy side effect). Triviosis may be openly themed because it's a quiz, but its questions shouldn't be guessable from the day title alone. Theme by association, sideways, never by the headline.
- **Lookalike traps (from Nov 2026).** On a themed day or a deep-dive day, an image or diagnosis game may show a close lookalike of the theme's classic sign, with the classic sign as a wrong option, e.g. arcus senilis with Kayser–Fleischer ring as a decoy. It must stay fair: the context fits the real answer, the hints point to the distinguishing feature, and the explanation teaches the difference. At most one trap per day, and not on Easy days.
- When a scheduled task swaps or builds puzzles for a themed day, it should aim for this spread (it may swap more than 1–2 puzzles on that day to do so), keeping answers unique across the past 180 days per game as usual.

## Animal ER (monthly, from Dec 2026)
- Once a month, Medical Triviosis is an "Animal ER" quiz: 10 funny, surprising, TRUE animal-medicine questions (animal physiology oddities, medicines and tests that come from animals, zoonoses, vet medicine). Normie Triviosis that day: funny animal bodies, no medicine.
- Put it on that month's animal-themed day in data/health-days.json if there is one (e.g. International Cheetah Day, World Penguin Day, International Cat Day); otherwise the first Saturday of the month. One other game that day gets an animal touch (e.g. a Zebritis prompt or a Comorbix group).
- Many "animal facts" online are myths: verify each with a reputable source. Funny, never cruel; no gore; don't repeat a fact used in the previous 6 months.

## Puzzle archives
- _scripts/build_archives.py writes /<game>/archive/ pages (past puzzles only, for Google). Any scheduled task that changes puzzle files or runs on a new week should run `python3 _scripts/build_archives.py` before committing, and commit the updated archive pages and sitemap.xml.
- Any task that changes data/health-days.json or data/world-days.json (famous non-health days: calendar-only, never puzzle themes) must run `python3 _scripts/build_days.py` (rebuilds the crawlable /days/ calendar list) and commit days/index.html and sitemap.xml. Also re-run it each January.

## Weekly Dose (Zebra Mail): Stackulus daily
- In "🧩 This week's puzzles", always include one line for the Stackulus daily challenge, e.g. "🫀 Stackulus daily: same organs for everyone, one scored go a day. Beat the world board: https://maladywise.com/stackulus/" (vary the wording each week; plain link, no date).
- In the week's X posts, at most one Stackulus daily nudge (e.g. Saturday), linking https://maladywise.com/stackulus/.

## Renamed games and folders (Nov 2026)
- Cryptogenic is now **Cryptoplexy**: puzzle files live in `cryptoplexy/` (puzzles.json, normie.json). The `cryptogenic/` folder only holds redirect pages; never write puzzles there. The game id in code stays `cryptogenic`, but player-facing text and links use Cryptoplexy and https://maladywise.com/cryptoplexy/.
- Organ Drop is now **Stackulus** at `stackulus/` (https://maladywise.com/stackulus/). `organ-drop/` and `dropsy/` are redirects only.
- Mergeon is the organ merge arcade game at https://maladywise.com/mergeon/.

## Mergeon weekly schedule (from 16 Nov 2026)
- Every day has a twist (Sydney date), in Medical and Normie modes. X tasks can tease the day's special (e.g. Saturday arcade posts); link https://maladywise.com/mergeon/.
  - **Mon:** Microgravity Monday (Normie: Moon Monday). Floaty pieces and a gentle drift.
  - **Tue, Thu, Sat:** a daily mutation picked by date (bouncy, slippery, narrow board, double chains, sneak peek, slow-mo merges, heavy). Shown as "Today's mutation".
  - **Wed:** Blood Bank Wednesday (Normie: Potluck Wednesday). Pieces carry blood groups (flavours) and merge only if compatible. O− is everyone's favourite donor.
  - **Fri:** Sick Day Friday (Normie: Grumpy Friday). Every organ is a bit poorly: bloodshot eye, coughing lungs, brain freeze.
  - **Sun:** Outbreak Sunday (Normie: Slick Sunday). Infections drain your score until you treat them.
- Also from 16 Nov: chains of 3+ merges fill a Fever meter (10 s of double points), a small "Saved!" bonus for pulling the pile back from the line, and an honest score tally at the end.
- Also daily: 3 "Ward round" goals (Normie: "Today's jobs") with a sticker for all 3, a Collection book with hidden bonus finds, Learn mode, and seasonal skins (Christmas 1–26 Dec, Halloween 25–31 Oct, Easter week).
- Teasers: playful, never mocking patients; no pressure to donate blood. Don't reveal hidden-find triggers beyond the in-game clues.

## Characters: default female
- When a human character's gender is a free choice (vets, doctors, nurses, bosses, staff, narrators, example clinicians), default to female. E.g. Dr Pokesworth, the Basil + Clover vet, is drawn as a woman, but the wording stays gender-neutral ("the vet", no he/she). Keep a natural mix in fictional patient cases.

## X posts: USEFUL TEACHING, SELF-CONTAINED (27 Nov 2026, owner's decision; overrides EVERY older X section below and every task prompt where they conflict)

**Daily 9am MCQ (29 Nov 2026, after a 72K-view example; scheduled automatically by the evening trends task, owner-approved):**
- Audience: doctors and health-adjacent professionals (nurses, pharmacists, allied health, students). Write for clinicians, not the public.
- Hook (4 Dec 2026, owner): when the date has a world/health day or a medical-history anniversary (data/health-days.json, data/events.json), open post 1 with it, e.g. "Today is World Cheetah Day 🐆" or "On this day in 1954…", then the question on a linked medical topic. 1–3 replies: the answer, a "Clinic pearl:" and a "🐧 Penguin pebble:" (weird-but-true fact). Written in chat: 7–27 Dec 2026 are already scheduled.
- Difficulty ramps through the week: Mon easiest (core textbook) → Sun hardest (registrar/fellowship level). Question stems are short vignettes with real numbers where possible (e.g. "Potassium 7.1, broad QRS"), or "Which is NOT…" for harder days.
- Post 1: question, four options A to D, plausible distractors (at least one tempting trap), no hints, ends "Answer in the reply 👇". No link, no image.
- Post 2: "Answer: X) …", the why, and "The trap:" (why the tempting wrong answer is wrong).
- Post 3: informative payload, mixing as fits: "Clinic pearl:" (doses, thresholds, what to order, what to do next), "By the numbers:" (risk, prevalence, sensitivity), what's changed in recent guidelines, a myth-bust; then "🐧 Penguin pebble:" one weird-but-true fact, history or trivia. A 4th post is fine if the content earns it.
- Topic: draw on the ideas in THAT DAY's puzzles across the games (the theme, organs, drugs, tests, conditions in them), so the quiz and the puzzles feel connected. NEVER reveal or hint at a guess-game answer for that day (Dxtective, Wordemic, Morphemia, Gridectomy, Suturix, Linkase, Zebritis, Comorbix groups, Triviosis questions): quiz a neighbouring concept instead. If no puzzle concept suits, use a high-yield GP pearl (bloods, drug interactions, red flags, ECG, vaccines, myths).
- Every fact verified against a current reputable source; each post ≤280 characters; Australian spelling; Ahpra/TGA-safe (general guidance, no individual advice); no repeat of a topic used in the last 180 days (_social/pearls-used.json).
- Purpose: X is for genuinely useful puzzles, information and teaching, NOT for driving site traffic. Every post must be complete on X: the answer, the teaching point and a one-line source live in the post or its first reply. A site link is optional, only ever in the LAST post of a thread, and never in post 1 or 2.
- Volume: 1–2 posts a day, no filler. At most 2 teaching threads a week.
- Daily rhythm:
  - 7:30am Sydney, every day: a puzzle, answer and teaching point in reply 1. Format by weekday: Mon case puzzle; Tue spot the sign (image if available); Wed zebra case; Thu quick case or Zebritis-style "name one"; Fri sign or eponym; Sat trivia; Sun a harder case for clinicians.
  - 6pm Sydney: Tue and Fri = teaching thread (6–8 numbered posts, one hard number per post, link only in the last post); Mon/Wed/Thu/Sat/Sun = optional single "Pearl 💡" or "Myth or medicine?" (verdict and source in reply).
  - Health-day posts may add a third post on their day. (Fridaemia, Lunicorn, Triagic and Dx Gauntlet are archived: never post about them.)
- Every number and claim verified against a current, reputable source; cite it in a few words ("Cochrane 2023", "INBUILD, NEJM 2019"). Australian spelling. No patient advice; doses as general guidance.
- No "which mascot are you" posts, no "play today's puzzles" filler posts, no Zebra Mail posts. Never link /specialists/.
- Before adding a post, check Typefully (social set 354708) for the slot: never two posts in one slot.

## X posts: NEWS-LED MIX FROM 24 NOV 2026 (owner's decision; overrides the 17 Nov and 23 Nov X sections and every task prompt where they conflict)
- Why: week of 16–22 Nov, timely news posts (GLP-1 thread 44, oral GLP-1 TGA approval 42, pancreatic cancer day 37 impressions) beat most puzzle posts (6–20). Puzzles stay, but news leads.
- **7:30am: ONE puzzle a day, every day** (keep the existing puzzle rules; Thursday stays the weekly Short). Never more than one puzzle post a day.
- **6pm: a TIMELY NEWS post most days (aim 5 of 7).** Pick from the last 7 days: TGA/FDA/EMA approvals and safety alerts, PBS listings and changes (effective date and what changes for patients), recalls, outbreaks, a notable new study, or a health topic trending in data/trends-google.json or data/trends.json. Format: post 1 a plain-English hook with the key number and no link; post 2 the "so what" for ordinary people or GPs; last post the primary source (regulator, journal, PBS) and the matching site page if one exists. Verify every number on the primary source; Ahpra/TGA-safe (no brand promotion, no treatment advice beyond general guidance).
- The other 6pm slots: a deep-dive thread (Tue/Fri when one publishes) or a strong World Day (priority 1–2 only).
- Mentions of Normie mode are banned (Normie is frozen). Never post or link /specialists/.
- December 2026: 9am slots on 29 Nov, 1, 4, 7, 10, 13, 16, 19, 22, 25, 28 and 31 Dec are taken by scheduled Toxiquest posts. Don't add another post at 9am on those dates.

## X posts: TEXT-FIRST, USEFUL OVER REACH (17 Nov 2026, owner's decision; overrides everything below where they conflict)
- Goal: posts that are **useful, interesting and informative**. Don't chase reach tricks or engagement bait.
- **Text only by default.** No picture unless it adds something: World Day cards, deep dive cards, short videos, or `"image": true`. Puzzle posts are plain text (no puzzle card).
- **Links only when useful.** No automatic "Play today's medical puzzles" reply. Add a link only when it points to something relevant: the matching fact sheet, deep dive or game.
- **Puzzles:** post 1 asks the question and ends "Guess, then check the answer below. 👇"; post 2 is "Answer: …" with a short why (and a relevant link only if there is one). Never "Answer at 11:15am": X blocks scheduled replies.
- **World Days:** make them eye-catching and fun: a strong hook, then 2–4 genuinely surprising verified facts or weird trivia (history, odd numbers, strange firsts), one practical takeaway, and the matching fact sheet link in the last post. A World Day card picture is fine here. No dry "Today is X Day" openers. Sensitive days stay respectful and factual.

## X posts: STRATEGY FROM 23 NOV 2026 (owner's decision, overrides older X rules and task prompts)
- **Two posts a day, no more.** Small accounts grow on replies, not volume.
  - **7:30am (`"slot": "am"`): the DAILY PUZZLE.** One picture card made by `_scripts/puzzle_card.py` from the entry's `"puzzle"` object (`kicker`, `title`, `body` with `<b>` allowed, `mascot` = a file in assets/mascots/). Post 1 asks the question with NO link and invites replies; post 2 is "Play today's medical puzzles → https://maladywise.com/". Add `"answer"` (a string, or a list of posts: answer first, then an optional link to a matching fact sheet or game). The push script puts the answer in the SAME thread as post 2, straight after the puzzle (X blocks scheduled replies via the API, 17 Nov 2026). Post 1 ends "Guess, then check the answer below. 👇", never "Answer at 11:15am". Add `"pin": true`.
  - Formats to rotate: Name the sign, What's the worry?, Odd one out, Which zebra? (Wednesdays), Name the test, Body trivia (Saturdays). Mon–Sun every day except **Thursday**, when the weekly Short (a video puzzle) takes the 7:30am slot.
  - Puzzle rules: fictional patients, no images of people, every fact verified, answers Ahpra/TGA-safe (no treatment advice beyond "what's next" teaching points), at most 1 hashtag, sass at the guess never at patients. Never repeat a puzzle topic within 180 days (check `_social/queue.json`).
  - **6pm (`"slot": "pm"`): ONE value post.** Mon TIL or myth-buster; Tue new game or feature; Wed deep-dive thread; Thu weekly Short is already out, so a research nugget or nothing; Fri myth-or-fact; Sat fun (arcade, Basil + Clover, Normie mode); Sun Grand Rounds' hardest question as a teaser. Deep-dive threads go in the pm slot (the deep-dive task's "7:30am" is now 6pm).
- **World days: 2–3 a week at most**, only strong, well-known days (priority 1–2) with a hook, in the 6pm slot instead of that day's value post. Better still, make the morning puzzle about the day. The noon slot is retired: the push script stops automatic noon World Day posts after 22 Nov 2026, and the Friday task writes no noon threads.
- Image or video on every post; no link in post 1; link in the first reply; reply-bait question in post 1.
- The Friday task fills the next 7 days with BOTH slots in `_social/queue.json`, skipping dates/slots that already have entries, and checks Typefully's scheduled drafts first (never two posts in one slot).
- After two weeks (around 7 Dec), compare replies and new followers by format (puzzle vs value vs world day) and double down on the best.

## X posts: automated daily queue (from Nov 2026; slots and mix updated by the strategy above from 23 Nov)
- Two slots a day via Typefully: **7:30am Sydney** (`"slot": "am"`, the default) for the weekly mix below, and **12:30pm Sydney** (`"slot": "noon"`) for **world health day posts** (from 12 Nov 2026, owner's request: X shouldn't be all puzzles and content). One post per slot.
- **Noon world health day posts.** For every priority 1–3 day (and rare-disease days) in the coming week, the Friday task writes a 3–5 post thread in the noon slot: post 1 names the day with one striking hook (no link), post 2 is the link (matching fact sheet, else `/days/#day-<id>`), then 1–3 posts of verified history, surprising facts, numbers and why it matters (who discovered it, how the day started, a famous trial, a trivia twist). Every number and history claim is verified against a primary or reputable source before queuing. Set `"card": true`. A week (e.g. AMR week) gets one post, on its first day. Skip it if the 7:30am post that day is already about the day. Gentle days (remembrance, violence, suicide): one short, respectful post, no sass, no hashtag. Trending health topics (from data/trends.json) can use a free noon slot the same way, with a fact sheet link. Ahpra/TGA-safe, no treatment advice.
- **Never two posts in one slot.** Before adding a post anywhere (queue or straight into Typefully with the MCP tools), list Typefully's scheduled drafts and `_social/queue.json` and use a free date and slot (a Typefully draft at 11am or later counts as the noon slot). A post made by hand in Typefully must also get a queue entry with its `typefully_id`, so automation sees the day as taken. The push script moves a queue entry off a taken date to the next free 7:30am slot (`"pin": true` makes it wait instead).
- Never post specialist or allied health directory pages (/specialists/) to X, and never name individual practitioners in posts. Games, fact sheets, deep dives and tools are fine. The push script refuses any post linking /specialists/.
- The Friday Weekly Dose task writes the next 7 days' posts (Sat–Fri; the first automated date is 16 Nov 2026 — earlier dates were scheduled by hand) into `_social/queue.json` as entries `{"date": "YYYY-MM-DD", "note": "...", "thread": ["post", ...]}` — one entry per date, skipping dates that already have an entry. Each post ≤ 280 characters (a link counts as 23). This overrides any older "only add/change" limits in that task: it may edit `_social/queue.json`.
- Never edit or delete entries that already have a `typefully_id` (already sent). Never put API keys in the repo or tasks; the GitHub Action uses the TYPEFULLY_API_KEY secret.
- **Image post + link reply (from Nov 2026).** X shows posts with links to far fewer people. So post 1 always has an image and NO link; the link goes in the first reply (post 2), e.g. "Play today's puzzle → https://maladywise.com/wordemic/?date=…". Write post 1 so it stands alone without the link. At most 1 hashtag per post. The script enforces this at send time (moves any link out of post 1 into a reply and picks the image: World Day card if `"card": true`, else the linked page's og:image, a generated game card, or the site share card), but write entries this way to start with: `"thread": ["post 1, no link", "Play today's puzzle → https://…", ...]`.
- Weekly mix: Mon world days of the week + ECG teaser; Tue deep dive (thread from that week's deep dive); Wed zebra case (never mention Super Zebritis: retired); Thu the weekly Short (video, automated; see below), else a research nugget from the Weekly Dose; Fri left BLANK (Zebra Mail is paused for months or longer: no newsletter or "subscribe" posts on X until the owner says otherwise); Sat arcade (Stackulus, Mergeon, Basil + Clover) or Cryptoplexy; Sun Grand Rounds + Normie week that was. A themed day overrides with that day's puzzle (dated link). Dated links for puzzle teasers, plain links for general posts. No mascot-quiz posts. Sass at hype, never patients. Ahpra/TGA-safe.
- The Friday email to the owner still lists the week's posts so they can be edited in Typefully before they go out.

## X posts: World Day cards (from Nov 2026)
- `_scripts/day_card.py` draws a 1200×675 picture card for a date's main day (same pick as the home-page box: priority 1–3 only, never sensitive days), using the day's existing blurb. No new facts go on cards.
- Priority 4–5 days (fun history nods like Carl Sagan's birthday) are never the main day: the home box shows them as a small quiet line, they never get themed puzzles, X cards or the evening trend refresh's main theme. They can still appear on /days/ and as an "Also" nod.
- Add `"card": true` to a queue entry to attach that date's card to its first post (instead of the linked page's image). The Friday task should do this on themed-day posts about that day.
- The Typefully Action also auto-fills any empty NOON slot (from 16 Nov 2026) that has a strong day with a short World Day post plus card (a fallback: hand-written noon threads with history and facts are better) (link in the reply), and writes it back to the queue. It only does so after that week's Friday batch is written, and never if Typefully already has a post scheduled that day, so the weekly mix always wins. Gentle days get a plain, respectful post (no sass, no hashtag).
- Preview: `python3 _scripts/typefully_push.py --dry-run --days 14` (saves the PNGs to a temp folder).

## X posts: weekly Short (vertical video, from Nov 2026)
- One Short a week, automated: `.github/workflows/shorts.yml` runs each Thursday morning and queues the NEXT Thursday's 7:30am Sydney post (if that day already has an entry: Friday, then Wed/Tue/Mon of that week; never two posts on one day, never two Shorts in one week). It runs before the Friday batch, which then skips that date. The Short replaces that Thursday's usual post.
- Series rotate week by week: Guess the ECG (Arrhythmix), Spot the sign (Glimpsis), Rarest answer wins (Zebritis). Code: `_scripts/shorts/` (1080×1920 H.264 MP4, ~20–25 s, Playwright frames + ffmpeg, repo fonts/mascots/ecg.js only).
- Past puzzles only: at least 7 days old on the post date, oldest unused first, never reused (`_social/shorts-log.json`). Never today's or future puzzles.
- Captions are burned in (no voice-over needed). No treatment pearls on screen: the reveal shows the explanation's diagnostic features ("Key features" / "What gives it away").
- Third-party images: only licences that allow reuse (public domain, CC0, CC BY, CC BY-SA, as recorded in the puzzle JSON), with the credit on screen and in the post. ECG cases are labelled "Fictional case · computer-generated ECG".
- Same X rules: video in the main post with no link, the game link in the first reply, at most 1 hashtag. Queue entries carry `"short": {"series": "ecg|sign|rarest", "puzzle_date": "YYYY-MM-DD"}`; `typefully_push.py` renders the MP4 at send time and uploads it (MP4s are never committed). Preview: `python3 _scripts/typefully_push.py --dry-run --days 14` or `python3 _scripts/shorts/shorts.py queue --dry-run --out /tmp/short`. Layout check: `python3 _scripts/shorts/shorts.py selftest`.

## World days ↔ fact sheets (from 12 Nov 2026)
- Each health day in data/health-days.json can carry `"page": "/slug/"`: our own matching fact sheet. The home page day box and Health Calendar then show "Read our fact sheet" (Medical mode only; the external "Learn more" stays on /days/), "Also:" days link to our sheet, and X posts and auto World Day posts link to it (typefully_push.site_link uses `page` first).
- Owner's request: build fact sheets ahead for upcoming world days. Each Friday, the task that writes the week's X posts checks priority 1–3 days in the next 3 weeks with no `page`. Where a useful patient topic exists (the condition, a test, a treatment decision such as /antibiotics/ for AMR week or /seeing-a-psychologist/ for Psychology Week), write the fact sheet in the usual template (verified facts, Australian sources, sources list, Updated date, no "Reviewed"), add it to the Conditions hub and MW_FACTS in site.js, set `page`, then run the normal page pipeline. Skip country/national days, remembrance and sensitive days.
- After adding pages, run `python3 _scripts/build_days.py` (and bump CSS_V/JS_V there when days.css/days.js change).

## X: 8:30pm "late" slot for picture-led extras (from 20 Nov 2026, owner's request)
- Owner-approved extra posts (current health news with sass, and "X is cool" anatomy posts with our own anatomy-quiz diagrams) go in `"slot": "late"` (8:30pm Sydney) with `"planned": true`: they land in Typefully as planned drafts and only post once the owner confirms them. `"image": "assets/social/..."` attaches an exact picture; news posts use `"image": true` (the linked fact sheet's card).
- Voice (owner, 20 Nov): written for doctors first, still useful to everyone. Dense and skimmable: a doctor reads it, absorbs it, moves on. Light sass only.
- News: text only is fine. Give the date (approval/decision), rough cost, effectiveness (trial name + number vs placebo/comparator), and one practical clinical snippet (interactions, who to test/vaccinate, red flags). A reply may link the regulator listing or a reputable news source; a maladywise.com link is optional, not required.
- Anatomy/"X is cool": our diagram + the fact + a "Pearl:" that changes practice (sign, red flag, where pathology happens). No site link needed.
- Every fact checked against a source; no question-bait for its own sake; at most 1 hashtag.

## X: daily noon "trend or pearl" quiz (from 20 Nov 2026, owner's request)
- One extra post a day at **12:30pm Sydney** (`"slot": "noon"`), written by the 7:43pm evening trends task for TOMORROW into `_social/queue.json`. The owner has approved these to post automatically (no approval step). X replies are still on demand only.
- **If a health topic is clearly trending** in data/trends-google.json (AU first, then US/GB): a quiz on it. Make or update the matching fact sheet first if there isn't one, then link it.
- **Otherwise a clinical pearl or myth-bust**: a surprising, useful fact a GP or the public would get wrong. Examples: vitamin D replacement doses are higher than most people expect; antibiotics don't shorten colds; cracking knuckles doesn't cause arthritis; cold weather doesn't cause colds. Alternate pearls and myths. Keep a running list of used topics in `_social/pearls-used.json` and don't repeat one within 180 days.
- Format (text first, same thread): post 1 = the question, with 3–4 options (A–D) or true/false, ending "Guess, then check the answer below. 👇", no link. Post 2 = "Answer: …" with the why in plain words. Post 3 (optional) = the link to the fact sheet or medicine guide. Each post ≤ 280 characters, at most 1 hashtag, no emojis beyond one in post 1.
- Every number, dose or claim is checked against a current Australian guideline or reputable public source (e.g. Healthy Bones Australia, NPS MedicineWise/Australian Prescriber, RACGP, WHO), written in our own words. Doses are general education, framed as "guidelines suggest …, check with your doctor", never personal advice. Ahpra/TGA-safe, no patient details (an owner's case becomes "a common scenario").
- Never two posts in one slot: skip the noon post if the day already has a noon or 11am+ Typefully post, and log it in the queue with its `typefully_id` once sent.

## Google Trends data (from 13 Nov 2026)
- Cloud tasks can't reach trends.google.com. A GitHub Action (.github/workflows/trends.yml, ~5:40am and ~6:40pm Sydney) runs `_scripts/trends_fetch.py` and saves `data/trends-google.json`: for AU, US and GB, `health` = the Trending now Health category (past 24–48h), `all` = every category, `rss` = the public top list. Read that file; never try to fetch Google Trends from a task.
- **Fetch it fresh first (24 Nov 2026; overrides task prompts).** GitHub runs this Action's schedule 5–9 hours late (the 6:40pm fetch usually lands after midnight), so any task that reads `data/trends-google.json` (the 7:43pm trending refresh, the 6:13am daily email) must FIRST start a fresh fetch: call the GitHub MCP tool `actions_run_trigger` (method "run_workflow", owner "Maladywise", repo "maladywise-game", workflow_id "trends.yml", ref "main"), then poll `actions_list` (method "list_workflow_runs", resource_id "trends.yml", perPage 1) about every 20 seconds until the newest run is "completed" (normally under a minute; give up after 3 minutes), then `git pull --rebase` and check `fetched`. Don't use the `gh` CLI for this (it isn't available in cloud tasks). If the data is still over 3 hours old, carry on and say so in the report.

## Trending themes (from Nov 2026)
- A daily evening task (7:43pm Sydney) re-themes TOMORROW's puzzles from Google Trends. Main theme = tomorrow's world/health day if there's a clear one (priority 1–3 or who/specialty/zebra tag); otherwise the top medical trend. Then weave in as many other trending terms as fit (Medical: 3–6; Normie: 2–4 general trends).
- All the usual rules apply: no giveaways, 180-day uniqueness, weekday difficulty, sensitive topics handled kindly (no jokes about deaths/outbreaks), Normie non-medical, verified facts. Monthly/weekly tasks should not undo a trend swap already logged in data/trends.json "used" for that date.

## Animal names, phobias and -philias (from Nov 2026)
- A welcome recurring strand: baby animal names (joey, cygnet, cria, leveret), collective nouns (a pride, a mob, a murmuration) and the -phobia / -philia family. Aim for about 2–4 items a week across games, not every day.
- Mostly Normie (Triviosis questions, Comorbix groups, Zebritis closed-list prompts, Gridectomy clues, Suturix themes, Wordemic words). Medical mode gets the clinical side: specific phobia facts and treatment, symptom "-phobias" (photophobia, phonophobia, hydrophobia in rabies), haemophilia, -philias in blood counts and pathology (eosinophilia, thrombophilia) and microbe names (Haemophilus, pneumophila).
- Use the checked bank in data/word-banks/animals-phobias.json. Its flags matter: many collective nouns are fanciful medieval "terms of venery" or modern coinages (parliament of owls, dazzle of zebras, crash of rhinos), and joke phobias are coinages, not diagnoses. Say so in explanations rather than presenting them as standard usage. Trypophobia is not in DSM-5.
- Family-friendly only: no sexual paraphilias, ever.

## Task-prompt overrides (8 Nov 2026)
- Repeat rule: no answer repeated within **180 days** per game (medical and Normie). Any "90 days" in an older task prompt is out of date.
- Cryptoplexy files are `cryptoplexy/puzzles.json` and `cryptoplexy/normie.json`; never write to `cryptogenic/`. Puzzle links use `/cryptoplexy/?date=`.
- Mergeon, Stackulus and Basil + Clover are arcade games with no dated puzzle files; monthly builds skip them (they're live, not parked).
- X posts are automated through `_social/queue.json` (see "X posts" above). Any older prompt line saying the owner pastes posts by hand is out of date; the Friday email still lists the week's posts for review.
- Normie Glimpsis ("What is it?": close-ups, zoomed-in nature and objects, electron micrographs) and Normie Opacitis ("What's inside?": X-rays/CT of objects, animals and plants, never people) must be filled to the end of next month by the monthly Glimpsis and Opacitis tasks, alongside the medical files. Same image licence rules; images go in img/normie/YYYY-MM-DD.jpg.

## Authorship badge and GP review (from Nov 2026)
- Health pages (fact sheets, medicines, handouts, deep dives, tools, compare) show "Made with AI tools and overseen by an Australian GP · Updated <date>", linking to /about/#how-we-make-pages. Never write "written by" or "reviewed by a GP" on a page that hasn't been personally reviewed.
- When a Malady Wise GP has personally read and checked a page, mark it on the page's `<body>` (or `<main>`): `<body data-gp-reviewed="2026-11-08">` (the review date, YYYY-MM-DD). The badge then reads "✔ Reviewed by an Australian GP on 8 November 2026", and only then may the page's JSON-LD carry `reviewedBy` / `lastReviewed`. Re-date it after each re-review.
- To mark a page, ask Claude in chat: "mark /conditions/gout/ as GP reviewed today". Then run `python3 _scripts/headkit.py` before committing (it strips review claims from pages without the attribute).
- Page generators run `_scripts/headkit.py`'s fix_html() on their output (self-hosted fonts, deferred scripts, honest JSON-LD). New page templates should do the same.
- Page date lines say "Updated D Month YYYY", never "Reviewed …" (including deep dives and generated pages). Only pages the owner has personally reviewed carry data-gp-reviewed and the "Reviewed by an Australian GP" badge. Don't write "written/explained/reviewed by a GP" in copy or meta descriptions; "overseen by an Australian GP" is fine.

## New pages: footer links and share cards (from Nov 2026)
- The top menu is drawn by JavaScript, so crawlers that don't run it (Bing, AI crawlers) rely on plain links. After adding or rebuilding pages, run `python3 _scripts/static_nav.py` and commit the changed pages. It writes the footer's one hub row (Puzzles · Conditions · Medicines · Blood tests · Exercises · Tools · Quizzes · Specialists · Health days) between `<!-- static-nav -->` markers and tidies every `<footer class="site">` into one compact legal line (safe to run any time). There is no sitewide "See also" list, so every new page must be linked from the BODY of a relevant hub or page (hub list, related list, "For clinicians" block on /medical-games/ or /tools/). `python3 _scripts/static_nav.py --report` lists sitemap pages with no body inbound link (must be 0). Extra contextual links from pages Google already ranks to related pages it hasn't indexed go in data/also-read.json; static_nav.py adds them to each page's Related list (via _scripts/also_read.py), so they survive rebuilds.
- Share cards: run `python3 _scripts/og_cards.py` too (needs Playwright + Pillow). It draws a 1200×630 card for each new fact sheet, medicine, blood test, exercise handout, deep dive, compare page, tool or specialist page into `assets/og/pages/<slug>.png` and points the page's og:image/twitter:image at it. Never point new health pages at the generic `assets/og/facts.png`.
- The home page, hubs, practice quizzes and every game have hand-designed cards from `python3 _scripts/key_cards.py` (deep-dive style: mascot plus a blank glimpse of the game, never a real answer). A new game or hub: add it to CARDS there, run it and look at the PNG. Games keep `assets/og/<game>.png`; the home card is `assets/share.png`.
- Then run `python3 _scripts/share_block.py` (safe any time). It makes the page's og:image Google's preferred picture: twitter:image matches, the main JSON-LD gets `"image"` (ImageObject 1200×630) and `"primaryImageOfPage"`, and a visible "Share this page" card with a share-link button goes between `<!-- share-card -->` markers (before Related on health pages, after the About block on games; hidden in print). /specialists/ get the JSON-LD only; /mental-health-check/ and archive pages are skipped.
- Order after adding pages: `og_cards.py` → `key_cards.py` → `share_block.py` → `static_nav.py` → `tidy_titles.py` (titles ≤60 characters, descriptions ≤160; postbuild runs it automatically). New long titles: add a short override in `_scripts/tidy_titles.py`.
- The page generators (calckit, gen_bloodtests, gen_mh, gen_sq, quizkit, build_archives, build_days) already run the tag updates and share_block at the end (static_nav.postbuild); a brand-new page still needs `og_cards.py` to draw its card.

## Dxtective: May 2027 already started (25 Nov 2026)
- cases/2027-05.json already holds 1–10 May (#197–206): atypical presentations (heart attack without chest pain, sepsis without fever, postpartum stroke, SCAD, peripartum cardiomyopathy, long QT, mesenteric ischaemia, apathetic hyperthyroidism, painless diabetic foot osteomyelitis, dental abscess in a non-speaking autistic adult). The monthly build must append 11–31 May from #207, not overwrite, and must not repeat these answers within 3 months.
- Ongoing: about 2 cases a month should be an atypical presentation (women, older people, diabetes, neurodivergent, First Nations, darker skin). Source: /atypical-presentations/.

## Monthly theme arc (owner request)
- December 2026: Toxicology December (Toxiquest).
- **January 2027: TROPICAL JANUARY.** The 5 Dec monthly puzzle build (and the weekly topical refresh) should give January a running tropical-medicine thread, about 2–3 nods a week across games, never more than one game a day dominated by it: bites and stings (box jellyfish, Irukandji, blue-ringed octopus, cone snail, stonefish, crocodile injuries), mosquito-borne infections (dengue, malaria, Ross River, Murray Valley encephalitis, Japanese encephalitis, Zika, chikungunya), melioidosis, leptospirosis, scrub typhus, typhoid, strongyloides, cutaneous larva migrans, tinea versicolor, heat illness, sunburn, travel vaccines and travellers’ diarrhoea, ciguatera and scombroid, tropical plants and fruit (ackee, durian, cassava). Global, not just Australian; First Nations and Pacific health where relevant and respectful. Avoid repeating answers used in Toxiquest (Dec 2026) and Dxtective cases already listed.
- Home page: a slim theme note is optional; the world-day line still takes priority.

## Deep dive queue additions (owner requests; the weekly deep dive task must follow these)
- 24 Nov 2026: COMPLEX REGIONAL PAIN SYNDROME joins the interesting-topics pool straight after fibromyalgia (so: DGBI, chronic pain, fibromyalgia, CRPS, smell disorders, then the rest). Slug crps, title "Complex regional pain syndrome: CRPS types 1 and 2". Cover: Budapest criteria (clinical and research versions) and the CRPS-NOS category; history (Mitchell's causalgia in the US Civil War, Sudeck, "reflex sympathetic dystrophy", the 1994 IASP renaming); epidemiology (incidence estimates, female predominance, after distal radius fracture: verify); pathophysiology (neurogenic inflammation, small-fibre changes, autonomic dysfunction, cortical reorganisation, autoantibody/IgG-transfer evidence such as Goebel's work: report status honestly); diagnosis and exclusions; treatment with effect sizes (physiotherapy/OT, graded motor imagery and mirror therapy, pain education, bisphosphonates in early CRPS, steroids, gabapentinoids/TCAs, ketamine infusions, IVIG trial results, spinal cord and DRG stimulation, amputation evidence); vitamin C prevention after wrist fracture (conflicting trials); paediatric CRPS; prognosis; gaps. Australian/UK guidance first (RCP UK 2018 guideline; verify any Australian resources). Link the patient fact sheet /crps/ and the chronic pain and fibromyalgia deep dives if they exist.

## Deep dive cards and diagrams (from Nov 2026)
- Every new deep dive puts an og-card JSON block in its `<head>`: `<script type="application/json" id="og-card">{"number": N, "fact": "…", "source": "…", "art": "<svg viewBox=\"0 0 420 400\">…</svg>"}</script>`.
  - number: the deep dive's number (as in "Deep dive #N").
  - fact: ONE striking fact already stated and cited on that page (no new claims), about 70 characters; source: its short citation, shown in brackets.
  - art: an original, simple flat SVG drawing of the topic in the site palette, with at most 1–2 tiny labels. No copied figures. Escape `</` as `<\/` inside the JSON.
- Every deep dive also has ONE inline SVG diagram (`<figure class="ddfig">`) in its Pathophysiology or Diagnosis section: accurate to the page's own cited content, site colours (CSS variables, so it works in dark mode), an aria-label describing it in words, and a one-line caption. Check at 390px that no text overflows its box.
- After publishing, run `python3 _scripts/og_cards.py` (draws the deep dive card and refreshes the /deep-dives/ collage card), then `python3 _scripts/static_nav.py`, and commit the cards and pages.
- /llms.txt is a plain-text map of the site for AI assistants (llmstxt.org). It is rebuilt daily by the days-soon GitHub Action; run python3 _scripts/build_llms.py after adding pages.
## Image sources (from 9 Nov 2026; overrides narrower source lists in older task prompts)
- **Licences:** only Public domain, CC0, CC BY or CC BY-SA (any version). Never NC, ND, "educational use only" or "free to view". Record title, author, source page, licence and licence URL; add " (cropped)" when cropped. CC BY-SA crops stay CC BY-SA.
- **Allowed sources** (check the licence on EACH item's own page, never assume):
  - Wikimedia Commons, including the "Images of Memorable Cases" collection (Herbert L. Fred and Hendrik A. van Dijk, CC BY).
  - CDC Public Health Image Library (public domain items only).
  - US government libraries: National Eye Institute (NEI) media, NIH/NCI Visuals Online, NIAID, NLM Digital Collections, USDA, NOAA and NASA (public-domain items only; some carry third-party copyright, so check).
  - Wellcome Collection (CC BY or public domain items; good for history and trivia).
  - Open-access journal figures, ONLY if the article page states CC BY or CC BY-SA (e.g. many Cureus, BMC, PLOS, Frontiers and MDPI case reports; search via PubMed Central's open-access subset or NLM Open-i). Use one clear panel, crop out labels that give the answer, and credit "Author et al., Journal Year, CC BY 4.0" with the DOI as the source page.
  - Flickr or museum open-access images only with a PD, CC0, CC BY or CC BY-SA licence shown on the item.
- **Never:** DermNet, Radiopaedia, EyeRounds (Iowa), AAO EyeWiki, LITFL, MSD/Merck Manuals, Medscape, UpToDate, StatPearls figures, textbook scans, Google Images results, or anything whose licence you can't see.
- **Consent and privacy still apply whatever the licence:** no identifiable faces (crop to the sign), no children's faces, no genitals, no names or record numbers, and no patient details. Take an image down if anyone asks.

## Images for search (from Nov 2026)
- Goal: the site's original diagrams rank in Google Images and Discover.
- **Descriptive filenames** for content images: keyword-led, lowercase, hyphenated, in a sensible folder, e.g. `/img/exercises/side-lying-shoulder-external-rotation.webp`, `/img/deep-dives/stroke-types-ischaemic-haemorrhagic-flowchart.webp`.
- **Never descriptive names for puzzle images.** Glimpsis, Opacitis, Dxtective, the X-ray, ECG and anatomy quizzes and any other guess-the-answer image keep date-based or neutral names, and stay out of the image sitemap, so filenames never reveal answers. Don't rename third-party (CC/PD) files that games depend on; keep their credits and licences.
- **Alt text** on every content image: specific, under 125 characters, no "image of". Add a figcaption where it helps.
- **An exported WebP for every original diagram.** Exercise figures (assets/exfig.js) and deep dive diagrams (`<figure class="ddfig">`) are exported by `python3 _scripts/export_diagrams.py` (Playwright + Pillow, 2x, about 1200px on the long side, under 80 KB; safe to re-run). It also:
  - puts a static `<figure class="exfig"><img loading="lazy" width height></figure>` in each handout exercise (exfig.js keeps it; print stays 1 A4 page);
  - keeps the deep dive inline SVG (dark mode) and adds a "Download this diagram" link in its figcaption;
  - adds an ImageObject JSON-LD block (`id="mw-image-ld"`: contentUrl, caption, licence https://maladywise.com/about/, creditText "Malady Wise") to each page;
  - writes **sitemap-images.xml** (the image sitemap entry for each page; listed in robots.txt).
- When adding a new exercise figure or deep dive, add its file name and alt text to EXERCISES or DEEP_DIVES in `_scripts/export_diagrams.py`, run it, then `python3 _scripts/site_check.py` (it checks the image sitemap's pages and files), and commit the images, pages and sitemap-images.xml.
- `_scripts/headkit.py` adds `<meta name="robots" content="max-image-preview:large">` to every indexable page (not noindex pages); run it on new pages as usual.

## Basil and Clover: character reference (from the owner's photos, Nov 2026)
- **Basil** (male, "smug fluffy white cat"):
  - Pure white long-haired cat. His **default look is the full long coat**: one big fluffy loaf with a plume tail. Sometimes he has a **lion cut** (fluffy mane, short-clipped body, fluffy "boots", plume tail); the game uses this at the Vet (sprites/*-lion.svg).
  - Signature poses: loaf on the cat tree, and sprawled along the TV unit with one back leg dangling off the edge.
  - Pink nose and pink inner ears, pale green eyes, long white whiskers.
  - Default face is half-lidded, smug, unimpressed. Grumpy hiss when annoyed.
  - Loaf pose on the cat tree is signature. Suits dramatic costumes (black and red vampire cape, velvet bow tie with a tiny skull).
- **Clover** (female, "the spicy little muffin"):
  - Long-haired **dilute calico/tortie**: blue-grey coat mottled with soft peach/cream. The face is split: one side grey, the other a peach blaze that runs from a streak on the forehead down beside the nose to the cheek, with fine dark flecks.
  - White bib and chest, white-tipped paws, dark grey nose, big yellow-green eyes.
  - Sits in cardboard boxes. Looks up hopefully at food. Small and round.
- Draw them as flat cartoons in the site palette (see /assets/mascots/basil.svg and clover.svg). Never use the owner's photos on the site; they're reference only.

## Anatomegaly balance and day themes (from 11 Nov 2026)
- January 2027 is already written with a named theme on every day. Don't overwrite it; the monthly build starts from February.
- Each day may have an optional `"theme"` field (shown after the date, e.g. "Hand Day"). Give most days one.
- Recurring themes: **Muscle Monday** every Monday, and a **Hand Day** about once a week. Other good themes: feet and ankles, pelvis and pelvic floor, neck and throat, face and jaw, hormone glands, back muscles, forearm, lower leg.
- Balance per month (Nov–Dec 2026 were heavy on brain and heart and light on muscles): aim for about 30% muscles and tendons, and regular foot, hand muscle, pelvis, neck, face and endocrine rounds. Brain and heart no more than ~10% each.
- Still no answer repeated within 6 weeks; use the diagram art where a part exists (check with LBL_PARTS in anatomegaly/art.js).

## Puzzle runway (`_scripts/runway.py`, 29 Dec 2026)

- `python3 _scripts/runway.py` counts the dated puzzles each game has from today on, flags anything under 60 days
  (`!`) and under 30 (`!!`), and lists the pooled games that cannot run out, the archived ones nothing is written
  for, and the Labs games that are being left to run dry. `--json` for a machine-readable version. Run it before
  saying a game is covered.
- **Sort the runway by plays a day divided by days left.** `assets/games.js` holds `MW_POPULAR`: 28 days of opens
  per page, regenerated daily. Days-remaining alone puts Cryptoplexy (5 plays a day) above Zebritis (71 a day)
  because it runs out eleven days sooner, which is the wrong way round. Multiplying the two is wrong in the other
  direction: it makes a quiet game with months of cover look urgent. Divide plays a day by days of cover and work
  down from the top. On 29 Dec 2026 that gives Zebritis, Opacitis, Glimpsis, Triviosis, in that order.
- Aim for about three months ahead. Two games were two days from empty on 29 Dec 2026 and nothing was watching.
- Generators, so a month is a writing job rather than a layout job: `_scripts/gen/sut_pack.py` and
  `sut_build.py` (Suturix boards from a clue, a spangram and a word pool), `_scripts/gen/sen_build.py`
  (Sensitosis days from the test bank), `_scripts/gen/grid_fill.py` (Gridectomy grids from the clue bank).

## Sensitosis: one test a day
- From 14 Nov 2026 players see ONE test a day (owner's request). Day files still hold 5 rounds; the game shows the first round that has no twist and whose scenario doesn't start with "Same…", so put the day's best standalone test first. Days before 14 Nov keep all 5. Score is out of 100; 50+ counts as a pass.

## Respectful language (owner's rule, 14 Nov 2026)
- No sexist or misogynistic jokes or stereotypes anywhere: site copy, sass, mascot lines, puzzle clues, X posts.
- Don't use "hormonal", "hysterical", "hysteria", "nagging", "bossy", "shrill", "hag" or similar as insults or jokes. "Hysteria" only appears in an explicitly historical medical context, and preferably not at all in games.
- Don't cast women as carers and men as experts by default. Characters default to female in every role, including doctors, surgeons and scientists.

## Web addresses (changed 14 Nov 2026)
- Dxtective is /dxtective/ (was /dx/), Grand Rounds is /grand-rounds/ (was /grandrounds/), GP School is /gp-school/ (was /unspecialist/). The old addresses are redirect pages: keep them.
- Engines and data did not move: Dxtective data is still cases/, Grand Rounds data and JS are still in grandrounds/, GP School JS and data are still in unspecialist/ (unspecialist.js loads data/ from its own folder). Bump unspecialist.js?v= in gp-school/index.html, not unspecialist/index.html.
- Game ids, storage keys and mascot file names still use the old short names (dx, grandrounds). Don't rename those.

## Mergeon extras (owner's request, 15 Nov 2026)
- Ward rounds (Normie: Dive sites): 10 levels in More (WARDS in mergeon.js), practice runs only, progress in localStorage. Wards 5 and 10 have a boss (merge next to it). Wards 3, 6, 9 unlock costume sets (Halloween, Easter, Christmas) that show any day without a seasonal costume.
- Challenge a friend: after the daily, a link /mergeon/?date=YYYY-MM-DD&vs=SCORE. The friend gets the same drops and sees the score to beat.

## Weekly big versions (Big Gridectomy, Suturix Long)
- Sundays: Big Gridectomy, a 7x7 crossword (rows[7], "big": true), in Medical and Normie. Same format as the daily grid; the engine sizes itself from rows. No 2-letter answers; avoid abbreviations and proper nouns.
- Saturdays: Suturix Long, a 7-wide by 10-tall grid (rows[10] of 7 letters, "long": true), 70 letters, spangram edge to edge, Medical and Normie. Same word/path format as daily. Paths must not cross diagonally.
- **Labs games with ongoing puzzles** (owner, 18 Dec 2026): Sudokrine, Suturix and Sensitosis were archived, then brought back as Labs games. They stay OUT of the daily run, but they keep getting new puzzles: a monthly task on the 22nd writes them through the end of the following month, and the weekly runway check reports them under their own Labs heading. Dx Gauntlet and Dactylosis stay archived with no new content. Cryptoplexy was in that sentence and should not have been: it is live and in the daily run.
- **No trademarked game names in site copy** (Wordle, Connections, Spelling Bee, Strands), with ONE approved exception (owner, 17 Dec 2026): the FAQ question "Is there a medical version of Wordle?" on /medical-word-games/, because that is the phrase people search. Nowhere else, including meta descriptions and game blurbs.
- Comorbix group blurbs ("info") must be **160 characters or fewer** (owner, 17 Dec 2026). Longer ones made the answer reveal taller than a phone screen, so the end-of-game scroll could not show the answers and the Next button together. site_check.py enforces this.
- Other weekly specials: Mon Morphemia Max, Thu Super Comorbix, Sat Long Linkase. (Wordemic Long is daily, not a Friday special.)
- This overrides any "Gridectomy 5x5" or fixed Suturix size in task prompts: the monthly puzzle build MUST write a Big Gridectomy every Sunday and a Suturix Long every Saturday (both modes), and the weekly topical refresh must keep those sizes and flags if it swaps one.


## Secret codes in puzzles (18 Nov 2026)
- At most ONE secret code word per day across all games.
- Each code word turns up naturally as a puzzle answer 3 or 4 times a year (Wordemic, Normie Wordemic or the mini crossword).
- Follow data/secret-seeds.json when writing new puzzle months; check with `python3 _scripts/check_secrets.py`.

## Where shared code lives (24 Nov 2026, lighter pages)
- Game "About" text and FAQs (MW_ABOUT, MW_ABOUT_N) are in `assets/about.js`, not games.js. Add or edit game About blocks there (bump its `?v=` in shell.js's loader).
- Secrets and easter eggs (typed codes, mascot taps, cookie hunt etc.) are in `assets/secrets.js`, loaded after the page is ready. Add new codes to CODES there; `_scripts/check_secrets.py` reads that file. The night-shift dark theme stays in shell.js.
- The one-page print for fact sheets and medicine guides is `assets/medprint.js`, loaded only on pages with `<main class="doc">`.

## Answer options: similar length (26 Nov 2026)
- In every quiz, game and GP School question, the right answer must not be the longest or most detailed option. Keep all options within a few words of each other; put the detail in the explanation.
- Wrong options must be plausible, not silly. Mix up where the right answer sits.
- GP School cases: include red-herring actions (flag "low": wastes time) and harmful ones (flag "harm": costs safety), and curveball patients (rambling, angry, crying, lists, perseverating).

## Home page (4 Dec 2026)
- One metadata row above the headline: day, difficulty and the countdown only. It must stay on one line down to 320px.
- Games come first. The health-day chip and the live site stats sit below the games, not above them. Basil + Clover sits beside the headline.
- One game list. Mergeon and Basil + Clover are pinned to the end of it (MW_PINNED), never move with the rest, and never take a heat badge. Morphemia is an ordinary daily game.
- Today's puzzles: one hero button, then a 7-per-row grid of game icons with ticks. No separate progress bar — the icons are the progress.
- Progress line is two sentences at most, with the streak and My stats together on its right.
- "More daily puzzles" is the single list of games. There is no hide-games feature, and no play-order rule about which game comes last.
- Game of the day (from 5 Dec 2026): one headline puzzle per weekday, badged ⭐ Game of the day on its tile and placed third in the day's run, after Dxtective and Wordemic. Sun Anatomegaly Full Body, Mon Arrhythmix, Tue none (Glimpsathon retired 29 Dec 2026; no badge), Wed none (Super Zebritis retired; no badge, slot falls through to MW_ORDER), Thu Super Comorbix, Fri none (Long Friday retired; no badge), Sat Long Linkase. Set in DAYGAME in shell.js.
- Heat badges are gone (5 Dec 2026). The flame tag and hotRank() were removed; the game of the day replaced them. Tiles below the day's run are still ordered by how popular each game has been over the past week or month.

- **Lunicorn** is a normal daily game as of 8 Dec 2026 (owner), but only on the day of a full moon where the player is: `moon: true` in games.js, gated by `MW_FULLMOON` (the PyEphem list lives in games.js as `MW_FMLIST` and is shared with lunicorn.js). On any other day it is hidden everywhere, not greyed out like a weekly game. Next full moons: 24 Dec 2026, 22 Jan, 21 Feb, 22 Mar 2027.

## Toxiquest difficulty (20 Dec 2026)
- A day's difficulty in `toxiquest/puzzles/<month>.json` MUST match what the home page shows: `DIFF = [Genius, Easy, Easy, Medium, Medium, Hard, Hard]` by weekday (Sunday first) in `assets/shell.js`, unless the date is in the game's `MW_EINSTEIN` list in `assets/games.js`, when it is `Einstein`.
- So an Einstein case needs BOTH: the date added to `MW_EINSTEIN.toxiquest` and `"difficulty": "Einstein"` in the month file. Einstein days are about one in 50.
- Characters keep their species. The `file` line is `Case file NNN · <Name>, <species and trait>`, copied from that character's earlier cases — never a new animal for a name already in the bank.
- Case file numbers must be unique across the bank. Nine January and March cases shared numbers with each other until 20 Dec 2026; the March set was renumbered 121-129.
- Case file numbers: the next free number is 213. Check the whole bank before numbering a batch; two batches have collided on this already.

## Triviosis question style (21 Dec 2026, owner)
The audience is health-adjacent: GPs, nurses, health scientists, med students. Questions must be
**topical to the day's theme but mostly clinical, or genuinely fun.**
- Aim for roughly 7 of 10 clinical or practically useful, and no more than 2-3 history or trivia,
  and those must be the entertaining kind (Bacon and the frozen chicken, Laennec and the rolled
  paper), never institutional.
- **Do not write:** which year a body was founded, which declaration or commission said what, what
  percentage of the world does X, how many people a condition affects, which country tops a league
  table, named taxonomies and frameworks (Bloom, Miller), or the publication date of a report.
- A world day sets the THEME, not the question. "International Day of Education" becomes bedside
  teaching (shifting dullness, SOCRATES, Courvoisier, the 512 Hz fork), not the history of medical
  schools.
- The test: would a nurse on a break enjoy answering it, and learn something they could use?

## Triviosis: the week you just played (21 Dec 2026, owner)
One quiz a week recaps the past week's puzzles: two Dxtective cases, two Toxiquest poisonings, and
one each from Arrhythmix, Anatomegaly, Panelysis, Opacitis, Glimpsis and Comorbix. Built by
`python3 _scripts/trv_weekin.py <date> --write`.
- The window is the seven days BEFORE the quiz date, so nothing is spoiled for someone who has not
  played today yet, and the puzzles are picked at random across the week rather than all from Monday.
- Every question carries its own vignette, so someone who missed the week can still answer it.
- It needs the other games scheduled that far ahead. Most run only to 31 Jan 2027: extend them
  before scheduling recaps past that.
- Placed only where the displaced theme is NOT tied to a date. World days own most slots; 18 Jan and
  29 Jan were free, and the themes that moved (Word roots, Diagnostic puzzles) went to 2 and 3 Feb.

## Comorbix

- Thursday is Super Comorbix: 5 groups of 5, difficulty Hard, and the puzzle record MUST carry `"super": true`. Without the flag the grid renders 5x5 but the game tells the player to make four groups of four and allows four mistakes instead of five.
- Tuesday is bumped one step to Medium (in force since Dec 2026). Every other day follows the weekday map: Sun Genius, Mon Easy, Wed Medium, Fri/Sat Hard.
- Group `info` is capped at 160 characters; site_check.py enforces it.
- Check a new month's group labels against the back catalogue before writing. A label may return, but not with most of the same words inside a couple of months.
- A game with a `special` day can override the one-line rule under the title with `special.help1` in games.js, the same way `special.tagline` overrides the tagline.

## Home page run order

- Fixed: **Dxtective 1, Wordemic 2, Zebritis 3.** Never anything else, and none of the three can be the game of the day.
- **4th is the game of the day**: whatever is genuinely special today (a Super Thursday, an Einstein day). Two specials -> the quieter one takes it. Nothing special -> the old weekday table, then a rotation through the back half.
- **5th onward: ranked by how commonly each game is played**, from `MW_POPULAR` in games.js. Do not hand-edit that block or `assets/popular.json`; `_scripts/popularity.py` regenerates both nightly from the presence service.
- The metric is games **opened** (`/popular`), not finished, so a long game is not punished for being long. While the service is on an older deploy the script falls back to finishes (`/hardest`) and records which in `metric`.
- Counts are normalised **per active day**, so a game that launched mid-window is not penalised.
- A game with **no data yet sits straight after the fixed three**, not at the back. At the back it would never collect any.
- `FALLBACK` in games.js is used if the data is missing or malformed. Keep it roughly current.

## Layout shift (CLS)

- Never create an element in JS and insert it ABOVE existing content. It shoves the page down after load and PageSpeed counts it. Put the markup in the HTML at build time (disabled or empty) and have the script adopt it. `_scripts/list_search.py` and `listSearch()` in shell.js are the worked example.
- Any new font weight used above the fold needs a `<link rel="preload">` in `headkit.py`. Lora was the heading font for months without one, and headings swapped from Georgia on every page.
- Measure with CPU throttling, not just a slow network: the late-JS shifts only appear at 4x. A plain local load reports 0 and tells you nothing.
- **Take a median of three runs.** A single throttled run is noisy enough to be worthless: the same page measured 0 and 0.376 on consecutive runs. Numbers quoted from one sample have been wrong before.
- Verified medians, 390px mobile, 1.6 Mbps, 4x CPU (22 Dec 2026): `/` 0.111 FAIL, `/dxtective/` 0.438 FAIL, `/tropical/` 0.038, `/medicines/` 0, `/conditions/` 0, `/sepsis/` 0.
- The two failures are the same cause and still open: the home page builds its whole body in JS (index.html holds only a noscript list), and a game page builds its board, so everything below arrives late. Fixing them needs a correctly sized skeleton, not a min-height: the tile grid reflows from 844px tall at 390px wide to 578px at 1200px.

## The runs

- **Today's Puzzles** (the daily run), **Arcade**, **Labs** — in that order on the home page.
- The daily run has a play button that counts what is left. Labs has one too, but it counts nothing,
  because Labs games keep no stats and are not a daily habit.
- `LAB_G` in shell.js is the Labs family. A game listed there is **excluded from `runGames()`**, so it
  is not in the daily run, and it appears in the Labs section instead of the game tiles.
- **Next stays inside the run you are in**, decided by the game you are on, not by the URL. Finishing a
  Labs game must not hand you a diagnostic case.
- **Four lists decide what counts as a daily game, not one.** `runGames()` (the run), `order()` (the home
  grid, Keep playing, progress), `breakList()` (Next and "Or try another") and the tile filter. Change one
  and you will see the game in the other three. This caused a real bug on 22 Dec 2026.
- A game with no mascot SVG and no `icon` in games.js renders the word "undefined" in its tile. Give every
  new game one or the other.
- A Labs game added to `LAB_G` also needs a card in `labs/index.html` (a static page, not generated) and an
  entry in `LABS` and `LABS_PAGES` in shell.js. The home page Labs section comes from `LABS`; the /labs/
  page does not, so it goes stale silently.
- **There is no crossword run.** One existed from 22 to 24 December 2026, holding Gridectomy, Fittula,
  Cluetaneous, Acrostasis and Cryptoplexy. It was deleted: splitting five games out of the daily list made
  the home page longer rather than simpler, and three of the five were two days old with no audience to
  split. Gridectomy went back to the daily run; the other four went to Labs. `CW_G`, `CW_ORDER`, `cwGames`,
  `crossTiles` and `cwFoot` are gone. Do not rebuild it without being asked.

- Cryptoplexy is **monthly**, not weekly (22 Dec 2026): a new cryptic on the first Saturday of each
  month, up all month. Twenty-eight sound cryptic clues a week is not writable, and the alternative
  was replaying old grids. It has no `weekly` flag and no `relday`, so it is open every day;
  `sat()` in cryptogenic.js resolves the current month's first Saturday. A 5x5 weekly mini was built
  and rejected: it can hold only 1-2 medical answers, so it would have stopped being a medical
  cryptic. See the note at the top of _scripts/cry_mini.py.

- **A new game needs puzzles for today, not just for next month.** On 22 December 2026 Fittula,
  Cluetaneous and Acrostasis all launched with their first puzzle dated 1 January, so all three showed
  "Couldn't load today's puzzle" from the day they went live. Check the FIRST date as well as the last.

## Weekend Triviosis and the retirement of Grand Rounds (24 Dec 2026, owner)

- **Grand Rounds is retired.** It was hand-written every week and drew 0-3 plays, the worst return for
  effort on the site. It is in `ARCH` in games.js, so it leaves the daily run and the tiles while its
  page and past quizzes stay up. Nothing new is written for it: it is out of the weekly runway check.
- **Triviosis runs 20 questions on Saturdays and Sundays**, 10 the rest of the week, badged "Weekend
  Triviosis". The game already sized itself from `questions.length`, so this is content, not code: a
  weekend entry in triviosis/quizzes.json simply holds 20 questions instead of 10.
- `special.dow` now takes an array as well as a number (`dow: [6, 0]`), because a weekly special can
  run on more than one day. `spDow()` in shell.js is the one place that decides it.
- Keep the splash tagline true on every day of the week. It said "Ten questions... every day" for an
  hour while the badge above it said twenty.

## Lunicorn is a moon-gated daily game (24 Dec 2026, owner)

- Lunicorn appears in the daily games list **only on the day of a full moon**, in the player's own time
  zone, and is absent the rest of the month. It is a normal entry in games.js with `moon: true`.
- The shell has had the rule since November (`openToday` checks `MW_FULLMOON`, and the tile grid drops a
  moon game when it is shut) but no game used it, and Lunicorn was not registered at all. lunicorn.js has
  written stats in the shell's shape since 8 Dec, so nothing in the game itself changed.
- Full moon dates come from `MW_FMLIST` in games.js, the same PyEphem list lunicorn.js uses. It runs to
  2035; when it runs out, Lunicorn silently stops appearing.

## Home page: the whole site, not only the games (24 Dec 2026, owner)

Order: today's puzzle hero, the world-day themes, Today's Puzzles, **Test what you actually know**
(quizzes), **Look it up** (conditions, medicines, blood tests), **For doctors and students**, then
one-line Arcade and Labs rows, Zebra Mail, footer.

- Before this the page held puzzles, Arcade, Labs, GP School and the newsletter and nothing else:
  454 fact sheets, 129 medicines, 94 quizzes, 62 signs, 24 printables and 23 deep dives were
  reachable only from the menu. Labs alone was 738px of a 3,545px page, for games under 8 opens
  a day. Arcade and Labs are now 46px each; the page is the same length and carries far more.
- **Never hand-type a count.** `_scripts/counts.py` writes `window.MW_COUNTS` into games.js between
  the COUNTS markers, and the sections read it. A draft of this page claimed 621 fact sheets
  because it counted top-level folders, which includes every game, hub and about page: the real
  figure is 454, taken from the links on /conditions/. Run counts.py in the build pipeline.
- The "Look it up" box is a button that opens the existing site search (`siteSearch`), not a second
  search of its own.
- The four quiz cards are **ranked by measured opens, not taste**. 7 days to 24 Dec 2026: anatomy 185,
  ECG 30, CT 16, MRI 15, nuclear medicine 15, X-ray 13, pharmacology 3. The first draft of this page
  showed pharmacology on a guess. Every card says "quiz" in its name, because the label is also what
  someone searches for. Re-rank from the data, not from what feels balanced.
- The world-day block stays directly under the hero. The owner asked for it kept.
- GP School moved inside "For doctors and students"; `gpsBanner()` is no longer in the page.

## Linking out to other sites (24 Dec 2026, owner)

Linking out is **encouraged**, and was never banned. The "Never: DermNet, Radiopaedia, LITFL…"
line in Image sources is about **copying their pictures**, and the "never cite" line in the
scheduled tasks is about **sourcing a medical claim from a tertiary summary** instead of a
guideline or paper. Neither was ever a rule against a link, and Claude twice told the owner it
was. It isn't.

- **Link freely** where another site explains something better or deeper than we do: DermNet for a
  skin condition, RCH clinical practice guidelines for paediatrics, LITFL for ECGs and toxicology,
  WHO and CDC for infections, the relevant Australian college or peak body.
- **Still never:** copy their images or text, or pass a tertiary summary off as the source of a
  figure. Cite the guideline or paper the figure comes from.
- The owner is explicit that losing the reader is fine (24 Dec 2026): the site's job is to be
  helpful, useful, fun, sassy, interesting, weird and to fill the gaps in standard care. Send
  people somewhere better when somewhere better exists, and say why it is worth their time.
- Prefer a fact sheet of our own where we can genuinely add something: plain English, what the
  evidence actually shows, what to skip, and the Australian context. Link out as well, not instead.

## What is in the daily run, and what is not (27 Dec 2026, owner's call)

- **In the run, counted, in the streak:** Quantosis, Nomulous, Bunkemia, Sudokrine, Suturix, and the rest of the registered dailies. 20 counted games.
- **Out of the run, on the home page, not counted:** Triagic, Mergeon (both in `EXTRA` with an Arcade chip) and GP School (its own purple tile).
- **Out of the run and in Labs:** Sensitosis (in `LAB_G`), Fittula, Cluetaneous, Acrostasis.
- **Labs games get no more puzzles (owner, 29 Dec 2026): "stop adding labs games, let them run dry."** Sensitosis,
  Fittula, Cluetaneous and Acrostasis are written to 31 March 2027 and nothing further is written for them. When a
  Labs game reaches its last puzzle it simply stops; do not top it up, do not flag it, and do not count it in the
  runway. The reason is in the numbers: between them those four are played about 4 a day, against 71 a day for
  Zebritis, and three months of content was written for them on 29 Dec before anyone checked the usage. Write for
  what is played. Cryptoplexy was listed here too and is not: it is in the run (owner, 28 Dec 2026), confirmed against the code on 29 Dec.
- The static games index on /medical-games/ (hand-edited, no generator) was brought into line with the code on 1 Jan 2027 (owner): its "Archived games" section had drifted to list live daily games (Suturix, Quantosis, Nomulous, Lunicorn, Cryptoplexy, Bunkemia) and arcade or Labs games. It now holds only Fridaemia, Dx Gauntlet, Dactylosis and Grand Rounds. Fridaemia is also in the Labs section because LABS_PAGES still lists it while MW_ARCHIVED calls it archived; settle that with the owner before moving it.
- This list moved three times on 27-28 Dec. Do not promote or demote anything here without the owner saying so, and change `LAB_G`, `ARCH`, `MW_ARCHIVED`, `LABS`, `LABS_PAGES`, the Labs cards and the games index together or the game ends up listed in two places at once.

## Triagic is an Arcade game, not a daily one (27 Dec 2026, after checking the code)

- The owner asked for Nomulous, Bunkemia and Triagic to become daily games "like the rest". Nomulous and Bunkemia are day-based (one eponym, one claim a day, the same for everyone) so they became proper daily games with stores, stats and streaks.
- **Triagic is not.** It is a real-time shift: a randomised deck (`Math.random()` in `reset()`), a running score, a personal best in `mw-triagic-best`, no day key, no `?date=`, and it can be replayed end to end as often as you like. Putting that in the daily grid would let the streak be farmed and would break the one-puzzle-a-day contract the other games keep.
- So it sits with Mergeon and Basil + Clover: in `EXTRA` and `ARCADE_T`, on the home page with an "Arcade" chip, reachable and promoted, but out of the streak and out of the "left today" count. Its finish marker stays `mw-tdone` via `MW_timedDone`.
- Do NOT "finish the job" by giving it a `store` and a day key unless the game itself is rebuilt around a fixed daily deck.

## What makes a page a daily game (28 Dec 2026, learned the hard way)

A game only gets the shell's treatment - the splash, the "Or try another" strip and the Next / More / Skip bar under the answer - if ALL of these are true. Miss one and the game still plays, but silently loses the bar, the tile tick and the streak.

1. **The boot script says it is a game.** `<script defer src="/assets/boot.js" data-mw="game" data-g="<id>"></script>`. With `data-mw="page"` the shell never looks the game up at all. This was the real reason Nomulous and Bunkemia had nothing.
2. **A `#splash` section and a `#game` section.** Both are required. The splash is just `<section class="splash" id="splash"><h1>Name</h1></section>`; the shell fills in the mascot, tagline, Play button and help from the games.js entry.
3. **A `details.archive` panel inside `#game`, present when the page loads.** The shell reads it once, on load, to decide where the bar goes. A panel built later by JS (after a fetch, say) is too late - this is what caught Quantosis.
4. **Something the shell recognises as the answer.** It will not build the bar unless it finds a `.mw-sharerow`, a `-share` `<pre>` or a `.result`; only then does it use an id ending in `-result` to place the bar. Quantosis, Nomulous and Bunkemia each carry both a `result` class and a `<pfx>-result` id on their answer block.
5. **The game writes `{done:true, win:bool}`** to `<store.day><Sydney date>` and keeps `<store.stats>`. The shell watches for that write. Only the live Sydney day may move the stats: guard `?date=` replays, Play again and "Another claim".

The game's own Play handler goes; `window.MW_onPlay` is what the shell calls.

Arcade games (Mergeon, Triagic) are the opposite: `data-mw="page"`, no splash, no banner of any kind.

## Attribute order breaks "is this tag already here?" checks (28 Dec 2026)

Twice in one day a script looked for a tag with a regex that assumed which attribute came first, missed it, and acted as though the tag were absent.

- `check_sitemap.py` wanted `rel` before `href` on the canonical link. Eight pages are written the other way round, so they read as having no canonical and `--fix` quietly dropped them from the sitemap.
- `headkit.py` wanted `name` first on the robots meta. The same eight pages have `<meta content="..." name="robots"/>`, so every run appended another copy. They had reached 48 each before anyone noticed; Deep dives feeds the Research hub's head, so the Research page inherited them weekly.

Swept the rest of `_scripts/` on 28 Dec for the same shape and hardened four more, none of which were misbehaving yet:

- `build_home_reads.py`, `build_llms.py`, `build_search.py` read the description with `name=` first. Ten pages are written the other way, so the read came back empty; the fallback text covered it, which is why nothing looked wrong.
- `criteria_pages.py` and `funny_scales.py` swap the canonical with a `re.sub` that needed `rel` before `href`. Their template is not alphabetised so it works today, but a silent miss would leave every generated page carrying the TEMPLATE's canonical. They now refuse to run rather than write a wrong one.

**Do not re-run `criteria_pages.py` or `funny_scales.py` just to test them.** They strip og:image from the template head, and the OG tags are put back by a later step, so a bare run leaves 17 pages without their share images.

When writing any check of the form "does this page already have X?", match the tag whatever order its attributes are in (`<meta[^>]*\sname=["']robots["']`), and prefer a guard that cannot append twice. These pages get their heads rewritten by a formatter that sorts attributes alphabetically, so the order is not stable and never should be relied on.

## Share cards: every page shows its own subject (28 Dec 2026, owner)

Two faults made search results look generic, both fixed in `og_cards.py`:

- **Sub-topic quizzes took their hub's card.** `/anatomy-quiz/brain/` and the other 17 anatomy
  sub-quizzes shared two cards between them, because the match only caught top-level `-quiz/`
  URLs and eight of them were listed as `extra_urls` on the hand-designed hub card in
  `key_cards.py`. A sub-topic quiz is its own quiz and gets its own card.
- **The art came from a regex, not the page.** `quiz_mascot()` mapped almost every quiz to one
  generic character, so the gout quiz and the POTS quiz looked the same. Every quiz page already
  shows the right drawing at the top (`class="qk-hero"`), so `quiz_hero()` reads that instead.
  Nineteen pages have no hero; for those `hero_by_name()` picks the art from the URL slug
  (`/physiology-quiz/kidney/` → `mascots/quiz/kidney.svg`), with `HERO_ALIAS` covering the ones
  the slug can't match (scans have no organ).

**Adding a quiz page:** give it a `qk-hero` image and the card follows. Nothing else to do.

## Square share cards (28 Dec 2026, owner)

The wide 1200x630 card is right for X, Facebook and a desktop search result, but Search Console's
"Your content" panel and several mobile surfaces **crop to a square**. A centre crop of the wide
card takes the middle 630px, which slices the title on the left and the mascot on the right.

`_scripts/square_cards.py` draws a second 1200x1200 card per page into `assets/og/sq/`, with the
mascot dead centre so it survives any crop and still reads at about 100px. `share_block.py`
publishes both shapes as a JSON-LD `image` array, which is how Google asks to be offered a choice
of aspect ratio. **`og:image` stays on the wide card** — that is the shape the social networks want.

Run order after changing a card: `og_cards.py` → `square_cards.py` → `share_block.py`.
Hubs and the home page draw a collage on the wide card; a collage turns to mush small, so
`KEY_ART` gives them one mascot each (the home page gets a trio, so it isn't mistaken for Zebritis).

## The option rule is now ratcheted (29 Dec 2026, owner)

The rule from 26 Nov 2026 — the right answer must never be the longest or most detailed option —
was being broken on over a thousand questions. An audit of all 4,040 multiple-choice questions on
the site found **1,113** where the answer is two or more words, or fifteen or more characters,
longer than every wrong option. Some ran 68 characters longer. A player can score on those without
reading the question at all.

Fixing them is weeks of judgement work, so `_scripts/giveaway_guard.py` makes it a **ratchet**
rather than a pass/fail. `site_check.py` check 9 compares the live count against the recorded
baseline in `data/quizbank/_giveaway.json`:

- the count **rises** → site_check fails
- the count **falls** → site_check prints a note to re-record

After a fixing run: `python3 _scripts/giveaway_guard.py --record`.

It covers the quiz banks and GP School (cases, huddle and billing all use
`{"options": [...], "answer": <index>}`).

**Done: the count reached 0 on 29 Dec 2026.** All 1,113 were fixed — GP School's 292 (cases 170,
billing 85, huddle 37) and 821 across 84 quiz banks. The baseline is now 0, so the ratchet has
become a plain pass/fail: any new giveaway fails site_check. Write new questions to the rule from
the start rather than relying on a later pass.

**Fix them the way the rule intends: trim the ANSWER and move the detail into the explanation.**
Padding the wrong options clears the check but leaves the question worse — three bloated
distractors nobody reads. The explanation is where the detail belongs, and moving it there usually
improves the explanation too.

**Glossary banks are the one exception.** In `terms-prefixes`, `terms-suffixes` and
`terms-roots` the answer is a one- or two-word gloss with no detail to move, so the distractors
are brought up to match its length instead. That is the only place padding the wrong options is
the right fix; everywhere else, trim the answer.

**Not every repeated stem is a duplicate.** Banks like x-ray, ct, eczema and anaemia carry many
questions reading "What's the diagnosis?" or "What's the sign?". Those have an `img` key: the
picture is the question. Eighty-five of them were once deleted as duplicates. Check for `img`
before touching anything that looks repeated.

## Wikimedia images cannot be fetched from here (29 Dec 2026, tested)

Opacitis and Glimpsis both need freshly licensed images. Right now they cannot get them
from this workspace, and the split is worth knowing exactly:

- The Commons **API** works. `_scripts/glim_find.py` verifies filenames, authors and
  licences fine, and now takes `--game opacitis` as well as searching a category:
  `python3 _scripts/glim_find.py --game opacitis "Category:Radiologic signs"`.
- The **image bytes** do not. `upload.wikimedia.org` answers 400 "use thumbnail sizes
  listed on..." for every width tried, and `Special:FilePath` answers 429 repeatedly.

So a file can be verified and still not downloaded, and nothing can be looked at before it
ships. Writing an image puzzle means asserting what the picture shows, so these two games
cannot be extended from here on trust. Both run dry on 31 January.

Three ways out, all needing the owner: download a batch of Commons files and attach them;
stop the two games cleanly at the end of January as the Labs games were stopped; or accept
a pause until the download route works again.

Note also that **free-text Commons search is unreliable** from a shared cloud IP - it
answers HTTP 200 with `cirrussearch-too-busy-error` and no results, which reads exactly
like "no acceptable images found". `glim_find.py` used to swallow that silently; it now
raises. Prefer `Category:Name` lookups, which keep working.

### The hotlink path is a trap

`opacitis.js` and `glimpsis.js` can serve an image straight from Commons when a puzzle has
`img.file` and no `img.url`, via `Special:FilePath/...?width=1000` (2000 in the lightbox).
Nothing uses it: all 153 Opacitis images and all 99 Glimpsis images are self-hosted. Leave
it that way. Wikimedia no longer serves arbitrary thumbnail widths, and 1000 and 2000 are
not on its list, so a hotlinked puzzle would probably show a broken image.

## Never satisfy a ratchet by editing derived files (29 Dec 2026, learned the hard way)

The giveaway ratchet read 0 all month. Rebuilding the quiz banks took it to 251 in one
command. The November fixing pass had cleaned `data/quizbank/*.json`, which is **generated**
from the daily puzzles, and left the puzzles themselves alone. Nothing had rebuilt since, so
the ratchet looked clean while the fault sat in the source.

Fix the source, or filter at the point of generation. `quiz_banks.py` now drops any harvested
question whose answer is far longer than every distractor, so it cannot drift out of step
again. Before trusting any recorded baseline, rebuild what feeds it and look again.

`bank_guard.py` **writes** the baseline, it does not check it. Running it does not tell you
whether anything was lost; it records whatever is there now. `site_check.py` is the check.

## Triviosis: Wednesday and Thursday read out of order (29 Dec 2026, for the owner)

Since the 25 Dec weekend rule, every week has shipped as: Mon Easy, Tue Easy, **Wed Hard,
Thu Medium**, Fri Hard, Sat and Sun Mixed. Difficulty climbs, then drops, then climbs again.
`triviosis/check.py` encodes what is shipped rather than quietly rewriting played days.
Worth a decision: swap Wednesday and Thursday from some future date, or leave it.

Normie has its own pattern (Wed and Thu both Medium) and is frozen, so the checker records
the two separately rather than aligning them.

## Three owner decisions (29 Dec 2026)

- **Glimpsis and Opacitis: pause and retry later.** Neither gets new puzzles while the
  image fetch is blocked (see the note above). Both run out after 31 January and the pages
  stay up. They are NOT archived and NOT left to run dry like the Labs games: try the
  download route again in a few weeks, and write both the moment it works.
- **Cryptoplexy: keep it going.** Not retired, despite 0.2 opens a day. New cryptics are
  still wanted. Until one is written the game replays its bank, each replay labelled as a
  replay, so nothing goes dark. `runway.py` no longer flags it urgent for that reason, but
  still lists it so new puzzles get written. The hard part is unchanged and documented at
  the top of `_scripts/cry_mini.py`: twenty-eight sound cryptic clues cannot be produced
  at pace, and clue fodder written by eye has been wrong far more often than right. Write
  them slowly, with the fodder machine-verified against a real word list, never by eye.
- **Triviosis: swap Wednesday and Thursday from 1 March 2027.** The week then climbs
  steadily: Mon Easy, Tue Easy, Wed Medium, Thu Hard, Fri Hard, weekends Mixed. February
  is already written the old way and stays as it is. `triviosis/check.py` holds both
  patterns and switches at `SWAP_FROM`.

## The About block is folded (1 Jan 2027, owner)

Measured at 390x844: every game page ran 4.3 to 5.5 phone screens, and the static
`About <game>` block was 890 to 1080px of that, on every one. It is now wrapped in a
**closed `<details>`** with the existing `<h2>` as its summary. Average page height went
4.8 to 3.8 screens.

- `_scripts/about_fold.py` does it, idempotently, with `--check`. **Run it after adding a
  game page.** It keys on the `<section class="mw-about mw-about-s" id="...about-static">`
  element, NOT the `<!-- mw-about-static -->` comments around it: Toxiquest has the block
  without the comments, and the first pass silently skipped it.
- The whole block stays in the HTML, so crawlers and the FAQ markup are unchanged, and a
  closed `<details>` paints nothing, so there is no flash of the full block on load.
- Two things the result taught, both caught by looking rather than assuming:
  `.mw-about details` already styles the FAQ items, so the fold inherited a stray border
  and padding; and the block sits in a centred flex column, so with only a one-line summary
  inside it the card shrank from 358px to 186px to fit its own text.

The games were never what made the pages long. All of them put the puzzle, the input and
the buttons on the first screen. Panelysis is the one real exception: its blood panel runs
past two screens and the options sit below that. Fix that one on its own merits.

## Run check_sitemap.py --fix with site_check (1 Jan 2027)

The sitemap's lastmod dates had drifted on 1031 of 1053 URLs: 903 still predated the
28 December share-card work. `check_sitemap.py` ignores pure `?v=` bumps and takes the last
commit that changed a page's HTML for real, so it is safe to run often and worth running in
the same breath as `site_check.py` before any commit that touches a lot of pages.

## Abbrevix, the first of every month (2 Jan 2027, owner)

Every answer is a medical acronym, clued by what it stands for. The day carries
`"special": "abbrevix"` in `gridectomy/puzzles/YYYY-MM.json`; `grid_build.py` builds it for any
month generated from scratch, and `_scripts/gen/grid_abbrevix.py YYYY-MM` patches a month that
already exists, leaving the other thirty grids untouched. It refuses a date already played.

Abbrevix needs its own 7x7 patterns (`grid_acro.py`, cached in `grid_acro_pats.json`). The
ordinary Gridectomy grids have five-letter runs and there are only twelve five-letter acronyms,
so they cannot be filled. 5x5 does not work either: only six 5x5 patterns have no run over four
letters and none of them fills.

Two things that look optional and are not:
- **Forward checking.** Plain backtracking never finishes on an interlocking grid with a 189-word
  list. Every placement must leave every other slot with at least one candidate.
- **A floor on entry quality.** Without `<=3` two-letter runs and `>=12` runs of three or more,
  the search returns grids of a dozen two-letter answers, which are terrible crossword form.

Acronyms are also in the ordinary Gridectomy bank now, clued "…, in short", so they turn up on
any day and not only on the first.

On the home page a game may carry `special2` as well as `special`, and a special may be dated by
`dom` (day of month) instead of `dow`. `spNow(g, today, dow)` returns whichever is running, and
checks `special2` first so Abbrevix beats Big Sunday when the first falls on a Sunday.
