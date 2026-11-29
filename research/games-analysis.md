# Science Explorer games: what they test, and how to make them teach

A review of every game, quiz and practice mode in Science Explorer, read from `origin/main` (`science-explorer/app.html` at 7de4e71, after [Cells and Body: fix wording and scoring that taught misconceptions - obulat#37](https://github.com/obulat/obulat/pull/37)). It looks at each game as a learning scientist and a game designer would: what a child has to know to win, whether the game can be won without that knowledge, what happens after a wrong answer, who it suits, and what the grown-up gets to do. It builds on the misconceptions research in this folder and on [the change plan in app-changes.md](https://github.com/obulat/obulat/blob/main/research/app-changes.md); item IDs such as A8 or L7 refer to that plan.

Sizes: **S** is under a day of work, **M** is a few days, **L** is a new mode.

## At a glance

The app has 16 game-like modes, and the Duel has four kinds. Three of them are among the best-designed formats for this age that I know of in a free app: Experiments (predict, then watch), Who is right? (concept cartoons with real misconceptions as the wrong answers) and Which is heavier? (its explorer pairs are chosen to break the "more protons means heavier" rule). Most of the rest are recognition games that reward finding a word or a spot, and several can be won without the science.

**The biggest problems**

1. **Many games can be won without the science.** In Space "In order!" the answer is drawn on screen: the eight planets sit in order, labelled and tappable, so a child can tap left to right. In "Who is right?" the cat is never right and the right answer is the longest one in 6 of 7 cards. In the Crossword the letter bank holds only the word's letters plus two extras, and right letters stay while wrong ones are removed, so any word falls to trial and error.
2. **Retrying until right earns the same reward as knowing it.** Cells Find it!, Body Find it! and In order! give the full star however many wrong taps came first. Only the Elements quiz and the puzzles pay less after mistakes.
3. **Feedback marks, it rarely teaches.** A wrong tap in the find games says "That is: the liver. Try again!", which names the wrong part but says nothing about the right one. The two sort games show the right bin with no reason. Only Experiments and Who is right? explain why. The praise is about the child ("Great reading!", "Well read!"), even in games where nothing was read.
4. **Almost everything tests labels and places, not relationships.** Find it! asks where a part is; the research says location is what children already know by 7 or 8, and it does not predict understanding. Function, chains (food into the blood) and causes only appear in the explorer text, the Duel clues and the Matter cartoons.
5. **No memory, no spacing, no mixing.** Each game draws at random from one topic. Nothing brings back what a child got wrong yesterday, and no round mixes topics. The app already logs element errors (`S.log`) but only shows them in the grown-ups report.
6. **The Duel's grown-up side is not meaningfully harder, and it doesn't ask the grown-up to think aloud.** The adult elements question is "What is the number of Rubidium?" with six consecutive numbers: trivia that rewards a lucky guess. The adult body question ("What is the heart's job?") is easier for an adult than the child's question. On one shared screen the adult's prompt shows the child's answer word in the Body and Cells duels. After each round the game moves on in 1.8 seconds with no reason shown and "Too slow this time" for the loser.
7. **The best formats are the smallest.** Experiments has 8 items and Who is right? has 7, all in Matter. Space, Atoms, Cells and Body have no predict or cartoon items (A3, A8 in the change plan).

**Start here**

1. Close the shortcuts: hide the planet labels and figure taps in In order!, shuffle the speakers in Who is right?, count crossword misses (all S).
2. Pay for first tries, and turn every wrong answer into one sentence of why (S).
3. Fix the Duel's adult side: no answer leak, adult questions that need reasoning, a "why" card after each round, and a team mode (S to M).
4. Add a confidence tap and a "why" step to Experiments and Who is right?, then build more of them for the other topics (M).
5. Build one "Review" round that brings back missed items from all games over days (M).

## How each game was read

For each game I traced the code path from the prompt to the star: the item pool, how options are drawn and ordered, what the screen shows while the child answers, what happens on a wrong answer, and how stars are given. Quoted questions are the app's real English strings. "Explorer" means the "More science (for older kids)" switch (`S.sci`). Bloom levels use the revised taxonomy (remember, understand, apply, analyse); knowledge types are labels, facts, relationships, explanations, and misconception-busting.

| Game | Where | Format | Mainly tests | Win without the science? | Wrong answer gives | Stars |
|---|---|---|---|---|---|---|
| Elements Find it! | Elements | tap the symbol on a bare table | name to symbol | partly (first letter) | "Not this one. Read the name again!" | 2 first try, 1 after |
| Which is heavier? | Elements shelf | pick 1 of 2 | order in the table, isotopes | 50% guess | masses shown, "surprise" note | 1 if right |
| Build an atom | Elements shelf | add p, n, e | proton number gives the element | yes, by clicking + until the name matches | step hints | 2 |
| Build a molecule | Elements shelf | add atoms to a tray | composition | yes, "Show formula" | "Oops, too much oxygen!" | 2 |
| Lab | Elements shelf | free mixing | which atoms join | no goal | hints | 1 per new molecule |
| Find it at home | Elements shelf | self-report | link to daily life | yes, honour system | none | 1 |
| Crossword | Puzzles | fill letters from a bank | recall from a clue | yes, letter elimination | wrong letters removed | 3 minus hints |
| Rebus | Puzzles | first or last letters of pictures | spelling | science barely used | letters cleared | 3 minus hints |
| Cells Find it! | Cells | tap a part on an unlabelled cell | location, shape | retry until right | "That is: X. Try again!" | 1 always |
| Plant or animal? | Cells | 3 bins | where a part is found | 1 in 3 | right bin shown | 1 if right |
| Body Find it! | Body | tap an organ | location | retry until right | "That is: X. Try again!" | 1 always |
| Sort it! | Matter | 3 bins | solid, liquid, gas | prototypes only | right bin's name | 1 if right |
| Experiments | Matter | predict, watch, see molecules | conservation, change of state | partly (middle option) | result and why | 2 right, 1 wrong |
| Who is right? | Matter | concept cartoon | misconceptions | yes, longest answer, never the cat | why | 2 right, 1 wrong |
| In order! | Space | tap 8 planets in order | order from the Sun | yes, the answer is drawn | "Which planet comes next?" | 3 always |
| Duel (el, mol, body, cell) | Elements shelf | race, 10 rounds | kid: reading; adult: recall | see the Duel section | correct answer lit, 1.8 s | 1 to the kid's win |

---

## Elements: Find it! (the table quiz)

**How it works.** "Find this element in the table:" shows a name (say "Iron"). In Find mode the CSS hides each cell's number and name (`.finding .el small, .el i {display:none}`), so the child sees only colours and symbols. Kid pool: elements 1 to 36 plus Ag, Sn, I, Pt, Au, Hg, Pb, U. Hint 1 lights the family ("One of the transition metals: the bright cells."), hint 2 adds "It has 26 protons: find that number.", hint 3 reads the name aloud. Explorer mode draws from all 118 and mixes three prompt types: the name, "Find the element with this symbol:" and "Find the element with this many protons:". Right first time gives 2 stars and a sticker; after a miss or hint, 1 star.

**What it really tests.** Name-to-symbol recall, which is a real and useful association (remember, labels). It is not a reading game, though the feedback says so ("Yes! Great reading!", "Not this one. Read the name again!"). Reading the name again does not help a child who doesn't know that iron is Fe. Explorer "symbol" items are pure visual matching (the prompt "Fe" matches a cell "Fe"). Explorer "protons" items are the only reasoning items: with numbers hidden, the child has to count along the rows, which teaches the table's order.

**Can it be gamed?** Partly. In English many symbols are the first letter or two of the name (C, O, N, H, Ca, Ne), so "tap the symbol that starts like the word" wins often; in Russian and Turkish it wins less (Железо is Fe, Kalay is Sn), so the game is harder in those languages for reasons that have nothing to do with science. After hint 1 the bright family is usually 2 to 10 cells, and tapping through them still earns a star.

**Feedback.** A wrong tap shakes the cell and says "Read the name again!" but doesn't say which element was tapped. Hint 2 asks the child to "find that number", but the numbers are hidden in Find mode (a bug in the hint text).

**Age fit.** For 6 to 8, name to symbol is a memory task with little meaning yet; the colours and families are the useful part. For 9 to 11, the explorer protons prompt is the best item in the game.

**Kid improvements**
- Fix the hint: on hint 2, show the numbers on the bright cells, or change the text to "count along the rows to number 26" (S).
- Name the wrong tap: "That's Co, cobalt. Iron is its neighbour." Two neighbours in the table are a better lesson than "read again" (S).
- Replace "Great reading!" with task feedback: "Fe is iron. The symbol comes from its Latin name, ferrum." The app already has the facts (S).
- Bring back missed elements: weight `newQ` toward items in `S.log` with errors and toward items not seen for a few days (M, part of the Review round below).
- For 6 to 8, add a "family" round: "Find a noble gas", "Find a metal that is liquid". It tests the colour key, which is meaningful at this age (S).

**Grown-up side**
- The grown-ups report already lists "tricky names". Add one line per tricky element that an adult can say at dinner ("Iron is Fe, like in ferrum, the old word") (S).

## Which is heavier?

**How it works.** Two element tiles on a balance, symbol and name only (no number). The child taps the one they think is heavier, the balance tips, and the masses appear. If the lighter-numbered element is heavier the app says "Surprise! It has fewer protons, but more neutrons." Explorer mode uses all elements and, 30% of the time, one of the four famous reversals: Ar and K, Co and Ni, Te and I, Th and Pa.

**What it really tests.** That heavier atoms sit later in the table (understand, relationships). The explorer pairs are misconception-busting in the best sense: they set up the rule and then break it, and the message says why.

**Can it be gamed?** It's a 50% guess, and a guess wins a star. A child who knows "later in the table is heavier" wins almost every kid round without knowing why.

**Feedback.** Good: the scale tips, the numbers appear, and the surprise message explains. A wrong pick says "Not quite. Look at the scale!", which points at the evidence.

**Age fit.** 6 to 8 can play by intuition, but the idea of atomic mass is abstract; the scale picture carries it. 9 to 11 and explorers get the reversals, which are right for them.

**Kid improvements**
- Ask for a reason before the reveal on explorer rounds: "Why? It has more protons / It is later in the table / Just a guess". Then show which reason was right (S).
- Add a confidence tap ("Sure" or "Not sure") and make the reversal rounds count double when the child was sure and wrong, with a longer explanation (S, see confidence below).

**Grown-up side**
- This is a good Duel game. Both see the same pair; the adult must say the reason out loud before the scale tips (see Duel).

## Build an atom

**How it works.** "Build this atom: Carbon". The child adds or removes protons, neutrons and electrons. The tile and name change with the proton count, and the message walks the steps: "Start with the protons: as many as the element's number in the table.", "Not enough protons yet." / "Too many protons.", then "Right element! Now make the electrons equal the protons.", then "Right element and electrons! Now the neutrons: the most common atom of this element has 6." A stability badge and the isotope line ("This is carbon-13, a rarer isotope") appear on the way. Kid goals are elements 1 to 10, explorer goals 1 to 36. Done gives 2 stars and a sticker.

**What it really tests.** It is a guided worked procedure more than a test. The child learns by watching that the proton count decides the element (understand, relationships), which is the key atom idea in the research files. Electrons and neutrons are filled by following the hint text.

**Can it be gamed?** Yes: click + on protons until the name matches, then follow the text. The neutron number is given away in the hint. That's fine for a first build; it is a worked example. It is not fine as the only form.

**Feedback.** Specific and step by step. It never asks the child to predict.

**Age fit.** Good for 8 to 11. For 6 to 7 the three particles are a lot; the protons step alone is enough.

**Kid improvements**
- Fade the steps (worked example to practice): first build with all hints, then hide the neutron number ("The most common carbon has the same number of neutrons as protons. How many?"), then ask the child to predict the element before adding the last proton: "One more proton. What will it become?" (S to M).
- A short reverse round: show an atom picture (6 p, 6 n, 6 e) and ask "Which element is it?" (S).

**Grown-up side**
- One "ask me" card: "What changes if we add a neutron? What if we add a proton?" (S).

## Build a molecule

**How it works.** "Make: Water", with a text about it ("We drink it, swim in it, and it falls as rain.") and a palette of the needed atoms plus 2 to 4 distractors. The child adds atoms to a tray. Too many of one atom gives "Oops, too much oxygen!" A "Show formula" button reveals "H₂O = 2 H + 1 O". Done gives 2 stars. A bag deals each molecule once before repeats.

**What it really tests.** Recall of composition (remember, facts) if the formula is hidden; copying if it is shown.

**Can it be gamed?** Yes: tap "Show formula" and copy, for the same 2 stars. Without it, "too much" tells the child when to stop, so adding one at a time until the message appears also works for small molecules.

**Feedback.** "Too much" only; nothing for "too few" until it is done.

**Age fit.** 8 to 11. For 6 to 7, water, carbon dioxide and oxygen are enough; acetic acid is not.

**Kid improvements**
- Give 2 stars without the formula and 1 with it (S).
- Count the atoms on the finished molecule and link to the change plan's A9 ("Same atoms, new partners") (S).

**Grown-up side**
- Hide the formula from the child and give it to the adult as a "hint to give in words" (S).

## Lab

**How it works.** Free mixing: tap atoms, and if the tray matches a known molecule it appears with a description and 1 star for a new discovery. Hints suggest a target and then the missing atoms.

**What it really tests.** Exploration with no wrong answers. It works as a discovery collection. It is not a test, and should not become one. The change plan already covers its science issues (F13 "mixing" atoms, F12 the octet, A9 counting atoms).

**Kid and grown-up improvements**
- Add a "predict" moment when a tray is one atom away: "What do you think it will make?" with three names (S).
- After a discovery, a one-line "ask your grown-up" question ("Is water made of hydrogen gas and oxygen gas?") (S).

## Find it at home

**How it works.** Six household things (a ring, a nail, salt) with the elements inside; the child taps "Found it!" for a star.

**What it really tests.** Transfer to daily life, on the honour system. That's the right call for this age; it is an invitation, not a test.

**Improvements.** Make it a co-play card: the adult hides or points to one object, the child names an element in it (S).

## Puzzles: Crossword

**How it works.** A small crossword built from the app's words. Each clue starts with its hardest form (a use, "Used for: …", or a fact with the name masked), then up to three hints: the element number or the job, then the symbol or first letter, then the first and last letters filled in. Letters come from a bank. When a word is full, wrong letters turn red and are removed; right ones stay. Stars: 3 minus hints, at least 1.

**What it really tests.** Recall from a clue (remember, facts and functions). The cueing ladder is well designed: it starts with meaning and ends with spelling.

**Can it be gamed?** Yes. The bank holds the word's own letters plus two extras, so it is a near-anagram; and because right letters are kept and wrong ones removed, a child can fill the word by trial without knowing it. Misses cost nothing.

**Feedback.** Per letter, which is clear, but it rewards elimination.

**Age fit.** Good for 8 to 11. The clues are long for 6 to 7 even with read-along.

**Kid improvements**
- Count wrong full-word checks: 3 stars for a clean solve, minus one per miss and per hint (S).
- Bank of 8 to 10 letters for explorers; keep 6 for younger children (S).
- When a word is solved, show its clue again with the masked word filled in, so the fact is read once more (retrieval then restudy) (S).

**Grown-up side**
- A "read me the clue" mode: the adult reads the clue aloud and the child answers out loud before typing (S).

## Puzzles: Rebus

**How it works.** Pictures whose first or last letters spell a word from the app (for example a planet name). Hints: the category ("It is a planet."), then the picture names, then the marked letter.

**What it really tests.** Phonics and spelling. The science is only the final word and the category hint. It is fine as a word game for 6 to 8 readers, but it should not count as science practice.

**Improvement.** After solving, ask one science question about the word ("Mars is the … planet from the Sun?") (S).

## Cells: Find it!

**How it works.** "Find this part:" with a name, on the cell picture without labels. A wrong tap says "That is: Golgi body. Try again!" and flashes that part. A right tap says "Yes! Great reading!" and gives 1 star, whatever the number of tries (`CV.tries` is counted but never used).

**What it really tests.** Location and look (remember, labels). It is real visual recall; the wrong-tap message names the tapped part, which is a little lesson.

**Can it be gamed?** Yes: tap parts until right. There are 10 parts; with misses free, the star is guaranteed.

**Feedback.** Names the wrong part. Doesn't say the right part's look or job ("The nucleus is the big round ball"), even though the Duel already has those clues (`DUCELL`).

**Age fit.** The research says 12 organelles is too many for 6 to 11 (cells file, L4). For 6 to 8, the membrane, nucleus, cytoplasm, chloroplast, wall and vacuole are enough.

**Kid improvements**
- Find by job, not only by name (A13 for the body): "Find the part that makes food from sunlight." This tests function, which the research says matters more than place (S).
- On a miss, give the look clue from `DUCELL` ("A big round ball that keeps the DNA"); after two misses, light the right part and re-ask it later in the round (S).
- Stars: 1 for first try, none after; or a streak counter that resets (S).
- Use the age setting (L7) to hide the five explorer parts for younger children (M).

**Grown-up side**
- "Point and tell": the adult taps a part, the child says what it does. The app reads the job to check (S).

## Cells: Plant or animal?

**How it works.** "Where is it found?" with a part's name and three bins: Plant, Animal, Both. One try; the right bin turns green and a wrong answer says "Not quite: Only in plant cells." Answers come from the comparison table since #37, so the lysosome bug (F1) is fixed.

**What it really tests.** A fact per part (remember). Two items have a "mostly" answer (lysosomes, vacuoles) that the bins can't show.

**Can it be gamed?** "Both" is right for 9 of the 12 parts, so always tapping "Both" scores about 75%.

**Feedback.** The right bin without a reason. The reason is the interesting part: plants have walls and chloroplasts because they stand up and make their own food.

**Kid improvements**
- Add the reason to every answer: "Only plants: a stiff wall helps a plant stand up." (S).
- Balance the pool so "Both" is right about a third of the time; for example ask more about wall, chloroplast, centrioles and the big vacuole, or add "Is it made of cells?" items (A10) (S).

**Grown-up side**
- "Which would a plant miss most?" as a talk question after the round (S).

## Body: Find it!

**How it works.** "Find:" with an organ name on the unlabelled body picture. A wrong tap says "That is: Liver. Try again!"; right gives "Yes! Great reading!" and 1 star, with no count of misses at all.

**What it really tests.** Organ location (remember, labels). The body research file names this as a problem: location is what children reach by 7 to 8 anyway, and it doesn't predict understanding of what the organ does (Reiss & Tunnicliffe 2001; misconceptions-body.md, "Find it! trains location only").

**Can it be gamed?** Yes, by tapping until right.

**Feedback.** Names the wrong organ, says nothing about the right one.

**Kid improvements**
- Add find-by-job and find-by-clue rounds using the Duel clues already in the app (`DUBODY`: "It growls when you are hungry.") and the change plan's A13 ("Find the part that sends blood round your body") (S).
- Add a chain round: "Tap the parts food passes through, in order." It tests relationships, the gap the research names (M).
- Pay for first tries, as in Cells (S).

**Grown-up side**
- A "trace it on me" card: the adult traces the path of food or air on the child's own body while the app names each part (S).

## Matter: Sort it!

**How it works.** "Solid, liquid or gas?" with one word from a pool of nine: ice, stone, spoon, water, milk, juice, air, water vapour, air in a balloon. One try; a wrong answer shows only the right bin's name.

**What it really tests.** The prototypes children already know. The matter research says the hard and useful items are the awkward ones (sand, sugar, sponge, dough, honey, toothpaste) and that reasons matter more than bins (misconceptions-matter.md; change plan A14).

**Can it be gamed?** Hardly needed: the items are the easy ones, and repeats come fast from a pool of nine.

**Feedback.** No reason.

**Kid improvements**
- Add the awkward items with a reason on each ("Sand is a solid: each grain keeps its shape. It pours because the grains are tiny.") (S, content is A14).
- Ask "How do you know?" with picture choices: keeps its shape / takes the shape of the cup / spreads everywhere (S).

**Grown-up side**
- One "kitchen" card per round: "Find something that pours but is a solid." (S).

## Matter: Experiments

**How it works.** Eight predict-then-watch items. "Ice in a closed bag sits on a scale. The ice melts. What will the scale show?" More / The same / Less. The child picks, the scene animates ("The scale shows the same: 120 g."), a why follows ("The water molecules did not go anywhere…"), and a button shows the molecules before and after. Right gives 2 stars, wrong 1 star.

**What it really tests.** Prediction from a model, then explanation (understand to apply; misconception-busting). This is predict-observe-explain (White & Gunstone 1992) and the format the research recommends most.

**Can it be gamed?** A little. The middle option is right in 5 of 8. "The same" is right in both conservation items, which is the concept, but a child can learn "the answer is the same" as a rule. Revisiting a seen experiment pays the stars again.

**Feedback.** Strong: the result, a reason and a particle picture. The "explain" step is shown, not asked for: the child never says why.

**Age fit.** Excellent for 7 to 11. The texts are about 20 words; read-along helps younger readers.

**Kid improvements**
- Ask for a reason before the reveal (two-tier item): "Why do you think so?" with three reasons, one of them the misconception ("Water is lighter than ice"). This is how diagnostic misconception tests work (Sadler 1998 for the format; AAAS item bank for the distractors) (M).
- Add a confidence tap before the reveal. When the child was sure and wrong, make the reveal bigger ("Lots of grown-ups think so too!"). High-confidence errors are the most correctable (S).
- Shuffle option order; add items where the answer is "less" or "more" (an open jar weighs less after a week) (S).
- Stars once per experiment; replays for fun (S).
- More items in other topics (A3 space, A8 atoms, cells, body) (M each).

**Grown-up side**
- Make it a shared prediction: both pick on one screen before the reveal, and the app shows both picks. Then a "Say why" card for each. Children's ideas get said aloud, which is what the predict step is for (S).
- A "try it at home" line for the ones that are safe (the cold glass, the jar on the windowsill) (S).

## Matter: Who is right?

**How it works.** Seven concept cartoons. "A puddle on the pavement has dried up. Where did the water go?" Cat: "It soaked into the pavement." Dog: "It turned into invisible vapour and went into the air." Rabbit: "It just disappeared." The child taps who is right, the right one is read aloud, and a why follows. Right 2 stars, wrong 1.

**What it really tests.** Recognising the scientific idea among real rival ideas (understand, misconception-busting). The wrong answers are the documented misconceptions, which is exactly what makes concept cartoons work (Keogh & Naylor 1999).

**Can it be gamed?** Yes. The order is fixed, and the right answer is never the cat (positions 1, 2, 2, 1, 2, 1, 2). The right answer is the longest statement in 6 of the 7 cards, and it is the one with "molecules" or "vapour" in it. A test-wise 9-year-old learns "pick the long sciencey one", which is the opposite of the lesson.

**Feedback.** Good why, specific to the misconception.

**Age fit.** Very good for 7 to 11. The statements are short enough to read with read-along.

**Kid improvements**
- Shuffle the speakers every time and write the wrong answers as long and as sure as the right one ("It soaked into the pavement, like water into a sponge.") (S).
- Ask "Why is the cat wrong?" after the reveal, with two reasons to pick from. Explaining why an idea is wrong is the part that changes minds (S).
- Confidence tap, as in Experiments (S).
- Space, atoms, cells and body cartoons (A3, A8) (M).

**Grown-up side**
- "Pick your friend": each player picks who they agree with before the reveal. If the child and the adult disagree, the app asks each to convince the other first. This is the natural concept-cartoon use, and the most promising grown-up mode in the app (M).

## Space: In order!

**How it works.** "Tap the planets in order, starting next to the Sun." The list buttons are alphabetical, which hides the order. But the figure above them is the planet row from the Planets mode: all eight drawn in order, labelled, and tappable. A wrong tap says "Not that one. Which planet comes next?". All eight give 3 stars.

**What it really tests.** Nothing, as built: the answer is on screen.

**Feedback.** No information on a miss.

**Kid improvements**
- In order mode, draw the Sun and eight empty orbit slots, and fill each slot as the child names it. No labels, no taps on the figure (S).
- On a miss, say why: "Mars is fourth. Which rocky planet comes before it?" (S).
- 3 stars only with no misses; add a "sizes" variant ("Tap from smallest to biggest") and a "which is closer to the Sun?" pair game for younger children (S each).

**Grown-up side**
- A shared mnemonic card: the adult and child make up a sentence for the planet initials together, and the app keeps it (co-creation) (S).

## The Duel

**How it works.** Two players race through 10 rounds on one screen (side by side, or face to face with one half upside down) or on two devices. Each round is about one item; the child and the grown-up get different questions about it. The grown-up's buttons unlock after a head start (0, 3 or 6 seconds, default 3). A wrong answer locks that player for the round ("Oops! Wait for the next one"). The first right answer ends the round, the right option lights up, and 1.8 seconds later the next round starts. The loser sees "Too slow this time". The intro says: "Whoever finds the answer first gets a star. Kids get easier questions; grown-ups get harder ones and start later." On one device only the child's wins add stars.

| Kind | Child sees and picks | Grown-up sees and picks |
|---|---|---|
| Elements (`el`) | "Find:" + a name (1 to 36); 4 tiles with symbol and name | "What is the number of this element?" + a name (1 to 92); 6 consecutive numbers |
| Molecules (`mol`) | a clue ("We breathe it out, and plants take it in."); 4 names | the same clue, "Which formula is it?"; 6 formulas |
| Body | a clue ("It growls when you are hungry."); 4 organ names | the organ's name, "What is this part's job?"; 4 jobs |
| Cells | a clue ("A big round ball that keeps the DNA."); 4 part names | the part's name, "What is this part's job?"; 4 jobs |

**What the child side tests.**
- Elements: word matching. The tiles show names, so a reader matches "Iron" to "Iron". It is reading practice for 6 to 7 and trivial for 9 to 11.
- Molecules, Body, Cells: reading a clue and inferring the thing (understand). This is the best item type in the Duel, and the code comment explains why the clue never contains the name. The body clues locate organs well (the body research file says so).

**What the grown-up side tests.**
- Elements: recall of atomic numbers. Most adults know a handful (1, 2, 6, 8, 26, 79). For "Rubidium" the six options are, say, 35 to 40; knowing roughly where it sits doesn't help, so it is close to a 1 in 6 guess. It is harder, but not in a way that shows thinking.
- Molecules: name to formula from a clue. Meaningful (it needs composition), but the five wrong formulas are random, so many are obviously wrong (C₆H₆ for "we drink it").
- Body: the adult reads one word ("Heart") and picks a two-word job from four. That is easier for an adult than the child's 15-word clue, and faster even with the head start.
- Cells: name to job. Hard enough for most adults (Golgi, lysosome), so this one is fair.

**Can it be gamed?** On one screen side by side, in Body and Cells the grown-up's half shows the organ or part name in big letters, and that name is the child's answer. A child who looks across reads the answer. In face-to-face mode it is upside down, which an older child can still read. In Elements and Molecules there is no leak.

**Feedback.** The right option lights for 1.8 seconds. Nothing says why. A wrong pick locks the player, so there's no retry; this is good for honesty but bad when the reason is never shown.

**Fairness and co-play.** The race rewards reading speed, which favours older and faster readers over thinking. A child who loses rounds hears "Too slow this time" four or five times a game. The design is a contest, while the co-play research recommends shared goals, different roles, and the adult modelling thinking out loud (Takeuchi & Stevens 2011). Normative comparison is also on Shute's list of feedback to avoid.

**Kid improvements**
- Elements: hide the names on the tiles (symbols only, as in Find it!) for readers, or switch the kid prompt to a clue ("It's in nails and frying pans") (S).
- Use the explorer setting and the age setting for the child's pool: clues for 6 to 8 about the 6 everyday organs and 5 cell parts; the full set for 9 to 11 (S).
- After each round, a short card for 3 to 4 seconds: the clue, the answer, and its job or formula, read aloud. Tap to continue (S).
- Replace "Too slow this time" with the fact for the item ("It was the stomach: it growls when it's empty.") (S).

**Grown-up improvements**
- Remove the leak: in Body and Cells give the adult the clue too and ask a harder question about it ("This part: which job?" without its name), or show a picture of the part (S).
- Make the adult question need reasoning, with competitive wrong answers:
  - Elements: "Which is heavier?" for close pairs (Co and Ni), "Which is a metal?", "Which has more outer electrons?" or "Which one is a gas at room temperature?". If the number stays, spread the options (8, 26, 47, 79) so knowing the table's shape helps (S).
  - Molecules: wrong formulas that share atoms with the answer (CO₂ against CO, O₂, C₂H₂, H₂O₂), so the adult must know the composition (S).
  - Body: "What goes in and what comes out?" or "Which part does this job?" with near misses (liver and kidneys for "cleans the blood"), and the change plan's misconception items ("What colour is the blood in your veins?") (S to M).
- A "say why" rule for the grown-up: before tapping, the adult says the reason aloud; the child can award a bonus "good reason" star. This turns the adult's turn into a model of thinking, which is the reason to play together (S).
- **Team mode** (M): one shared question, the adult gets a hint card the child doesn't ("Ask: where does food go after the stomach?"), and the team scores when the child answers. Keep the race as one option, not the only one.
- **Cartoon duel** (M): a Who is right? card; each player secretly picks, then both explain, then the reveal. Points for changing your mind for a good reason.

## The grown-ups report

Not a game, but it is where a grown-up learns what to do. It shows stickers, stars, Find-it accuracy, molecules, the home hunt and "Tricky names". It tracks only the Elements quiz.

- Extend the log to every game and show misconceptions picked, not only scores: "In 'Who is right?' your child picked 'The salt melted'. Try: stir salt into warm water and taste it." (M).
- Show the items due for review and offer a 5-minute "play together" round from them (M).

---

## Cross-cutting findings

1. **The answer is often on the screen or in the pattern.** In order! draws it. Who is right? signals it by length and position. The Crossword bank narrows it to an anagram. Plant or animal? is 75% "Both". Shuffle, balance lengths, and hide what the question asks for. Multiple-choice items help learning only when the wrong options are plausible (Little & Bjork 2015) and are better when they are real misconceptions (Sadler 1998; the AAAS item bank).
2. **Persistence is paid like knowledge.** Retry-until-right is fine for a 6-year-old, as long as the reward shows the difference. Pay first tries, and after two misses show the answer and bring the item back later instead of letting the child tap through. Hints that always end with the answer should be limited (Shute 2008, "avoid using progressive hints that always terminate with the correct answer").
3. **Feedback is verification, not explanation.** Elaborated feedback that says why works better than right or wrong (Shute 2008; Hattie & Timperley 2007). It also prevents children from remembering the wrong option after a multiple-choice test (Butler & Roediger 2008). The app has the explanations already (job texts, Duel clues, easy texts). Most games just don't show them after a wrong answer.
4. **Praise is about the self and stars are the main motivator.** "Great reading!" and "Super! Well read!" are praise about the child and often about the wrong skill. Hattie & Timperley rate self-level feedback as the least effective and note that rewards such as stickers carry little task information. The stickers and stars are fun and can stay; the message next to them should be about the task ("Yes, the stomach. It churns food into mush.").
5. **Labels and places dominate; relationships, functions and chains are missing from the games.** All three find games test location. The science that the research flags (cells do life's jobs, food goes into the blood, molecules don't melt) is in the texts and in two Matter modes, not in the games children repeat most.
6. **No retrieval schedule.** The two techniques rated highest across ages are practice testing and spacing (Dunlosky et al. 2013). Spaced lessons helped 5 to 7-year-olds generalise science concepts (Vlach & Sandhofer 2012), and retrieval practice works for elementary children when they can succeed at it (Karpicke, Blunt & Smith 2016). The app quizzes, but never spaces and never mixes topics.
7. **The grown-up side is a race, not a conversation.** The Duel is the only adult mode, and its adult questions are either trivia or easier than the child's. There is no moment where the adult is asked to explain, predict or ask a question. Joint media engagement works best with different roles, a shared goal and light support for the adult (Takeuchi & Stevens 2011).
8. **The best formats are underused.** Experiments and Who is right? are the strongest designs in the app and exist only for Matter (15 items). Every other topic has rival ideas documented in the research files ready to become cartoons.

## Prioritised improvements

### Fix now

| ID | Change | Side | Size |
|---|---|---|---|
| FK1 | In order!: draw empty orbit slots, no labels or taps on the figure; explain each miss; 3 stars only without misses | kid | S |
| FK2 | Who is right?: shuffle speakers each time; rewrite wrong answers to match the right one in length and confidence | kid | S |
| FK3 | Pay first tries: Cells and Body Find it! 1 star first try only (or a streak); after two misses light the answer and re-ask later | kid | S |
| FK4 | Explain every wrong answer in one sentence: Cells and Body find (look or job clue from `DUCELL`/`DUBODY`), Plant or animal? (why), Sort it! (reason), Elements quiz (name the tapped element) | kid | S |
| FK5 | Task feedback instead of "Great reading!": say the item's job or fact on a right answer | kid | S |
| FK6 | Elements quiz hint 2: show numbers on the bright cells, or reword "find that number" | kid | S |
| FK7 | Crossword: wrong full-word checks cost a star; restate the clue with the answer after solving | kid | S |
| FK8 | Build a molecule: 2 stars without "Show formula", 1 with it | kid | S |
| FK9 | Experiments: stars once per experiment; shuffle options | kid | S |
| FA1 | Duel: remove the Body and Cells answer leak on one screen | adult | S |
| FA2 | Duel: adult questions that need reasoning, with competitive wrong options (Elements: heavier, metal or gas; Molecules: formulas sharing atoms; Body: near-miss jobs) | adult | S |
| FA3 | Duel: a 3-second "why" card after each round; replace "Too slow this time" with the fact | both | S |

### Add next

| ID | Change | Side | Size |
|---|---|---|---|
| AK1 | Confidence tap ("Sure" / "Not sure") in Experiments, Who is right?, Which is heavier?; bigger reveal for sure-and-wrong | kid | S |
| AK2 | A "why" tier in Experiments and Who is right? (pick the reason, including a misconception) | kid | M |
| AK3 | Find by job and by clue in Cells and Body; a chain round for food and air (A13) | kid | M |
| AK4 | "Review" round: one 5-question set from all games, built from missed and old items, due after 1, 3 and 7 days | kid | M |
| AK5 | Mixed "Science mix" round interleaving topics | kid | S once AK4 exists |
| AK6 | New cartoons and experiments for Space, Atoms, Cells, Body (A3, A8) | kid | M each |
| AK7 | Harder Sort it! items with reasons (A14) and "Is it made of cells?" sort (A10) | kid | M |
| AK8 | Fade Build an atom: hide the neutron number, ask "what will it become?" before the last proton | kid | S |
| AA1 | Duel team mode: shared question, the adult gets a hint card, the team scores when the child answers | adult | M |
| AA2 | "Say why" rule in the Duel: the adult explains before tapping, the child awards a reason star | adult | S |
| AA3 | Shared predictions in Experiments and Who is right?: both pick before the reveal, then a "Say why" card each | adult | S |
| AA4 | Talk cards: one question per game for the adult to ask, with what a good answer contains | adult | S |
| AA5 | Grown-ups report: misconceptions picked, items due for review, a home activity each | adult | M |

### Later

| ID | Change | Side | Size |
|---|---|---|---|
| LK1 | Item memory across all games (Leitner boxes per item), driving every game's pool, not just the Review round | kid | L |
| LK2 | Age setting (L7) that sets item pools, prompt type (picture and audio for 6 to 8), and hides explorer parts | kid | L |
| LK3 | Child explains, grown-up listens: record a 20-second explanation after an experiment (the app already records audio) | both | M |
| LA1 | Cartoon duel: both pick a speaker, explain, then reveal; points for changing your mind for a good reason | adult | M |
| LA2 | Two-device Duel in team mode across rooms, with the adult's hint cards on their device only | adult | M |

## Age notes

- **6 to 8.** Prompts should be heard as well as read: every Duel clue and every cartoon needs read-along by default, not as a button. Games should test what the research says fits: whole objects and comparisons, organs and their jobs, everyday parts of the cell, the planets' order and sizes, solid and liquid by behaviour. Retry-until-right is fine if the answer is shown after two misses. Leave out symbol recall for 118 elements and five extra organelles.
- **9 to 11.** These children can handle two-tier items (answer and reason), confidence taps, counting rows in the table, the isotope reversals, and chains. They are also test-wise, so the shortcuts above matter more for them.
- **Grown-ups.** They need questions that are hard in a way that shows thinking: reasons, near misses, predictions. They also need a cue to talk, because the research on co-play finds that useful talk often doesn't happen by itself.

## What the research says, and for whom

- **Retrieval practice.** Testing improves long-term retention more than restudy, even when it feels worse at the time (Roediger & Karpicke 2006, college students). Dunlosky et al. (2013) rate practice testing and distributed practice the two techniques of high utility across ages and materials. With elementary children, Karpicke, Blunt & Smith (2016) found reliable retrieval benefits when children could succeed at the first retrieval; an older free-recall study with very low initial success found none. Takeaway: quiz, but keep early success high and give feedback.
- **Spacing and interleaving.** Spacing helped 5 to 7-year-olds generalise science concepts (Vlach & Sandhofer 2012). Interleaving improved mathematics learning in seventh graders (Rohrer, Dedrick & Stershic 2015); evidence for interleaving with 6 to 11-year-olds in science is thinner, so treat the mixed round as a good bet, not a proven one.
- **Feedback.** Hattie & Timperley (2007): feedback about the task and the process works; feedback about the self (praise) is least effective; task feedback is strongest when it corrects a faulty interpretation; rewards like stickers carry little information. Shute (2008): give elaborated feedback (what, how, why) in small units, avoid normative comparisons, use praise sparingly, give feedback after the learner attempts, avoid hints that always end in the answer, and give more directive feedback to novices. Kluger & DeNisi (1996): over a third of feedback interventions lowered performance, mostly when they drew attention to the self. Most of this research is with older students.
- **Multiple-choice design.** Feedback removes the harm of reading wrong options (Butler & Roediger 2008, college students). Plausible wrong options make multiple-choice tests better for learning (Little & Bjork 2015, college students). Distractors built from documented misconceptions show where each learner is (Sadler 1998, grades 8 to 12); the AAAS (now BSCS) item bank is the main public source of such items, mostly for grades 6 to 12.
- **Confidence.** Errors made with high confidence are corrected more readily after feedback (the hypercorrection effect), shown with adults and with children (Metcalfe & Finn 2011, 2012). It is cheap to add and fits the predict step.
- **Predict, observe, explain and concept cartoons.** White & Gunstone (1992) describe POE as a way to surface children's ideas; Keogh & Naylor (1999) evaluated concept cartoons in primary and secondary classes. The misconceptions files in this folder give the topic-level evidence for 6 to 11.
- **Worked examples.** Studying worked examples before solving, with fading, is effective for novices (Renkl 2014, a review mostly of older learners). Build an atom already works this way; fading is the missing half.
- **Co-play.** Takeuchi & Stevens (2011) list what makes joint media engagement productive (mutual engagement, dialogic inquiry, co-creation, boundary crossing, intention to develop, focus on content not control) and design principles including "differentiation of roles", "scaffolds to scaffold" (light guidance for the adult) and co-creation. They suggest having partners "work toward a common goal together". The report also cites work suggesting young children have little sense of competition, which argues for a team option next to the race. Its evidence is case studies, not trials.

## References and how each was checked

- Roediger, H. L. & Karpicke, J. D. (2006). Test-enhanced learning: Taking memory tests improves long-term retention. *Psychological Science*, 17(3), 249–255. [PubMed 16507066](https://pubmed.ncbi.nlm.nih.gov/16507066/). Checked: abstract and design via PubMed and the journal page (college students; testing beat restudy at 2 days and 1 week).
- Dunlosky, J., Rawson, K. A., Marsh, E. J., Nathan, M. J. & Willingham, D. T. (2013). Improving students' learning with effective learning techniques. *Psychological Science in the Public Interest*, 14(1), 4–58. [doi:10.1177/1529100612453266](https://doi.org/10.1177/1529100612453266); [Duke listing](https://scholars.duke.edu/publication/954654); [AFT summary by Dunlosky](https://www.aft.org/ae/fall2013/dunlosky). Checked: abstract listing and author summary (practice testing and distributed practice rated high utility).
- Hattie, J. & Timperley, H. (2007). The power of feedback. *Review of Educational Research*, 77(1), 81–112. [doi:10.3102/003465430298487](https://doi.org/10.3102/003465430298487); [PDF](https://www.uky.edu/~gmswan3/575/Hattie_Timperly_2007.pdf). Checked: full text read for the four levels, "FS is the least effective", "FT is more powerful when it is about faulty interpretations", and the passage on praise and tangible rewards.
- Shute, V. J. (2008). Focus on formative feedback. *Review of Educational Research*, 78(1), 153–189. [doi:10.3102/0034654307313795](https://doi.org/10.3102/0034654307313795); [PDF](https://myweb.fsu.edu/vshute/pdf/shute%202008_b.pdf). Checked: Tables 2 to 5 read in the full text (elaborated feedback, avoid normative comparisons, praise sparingly, avoid progressive hints that always end in the answer, feedback after an attempt, directive feedback for novices).
- Kluger, A. N. & DeNisi, A. (1996). The effects of feedback interventions on performance. *Psychological Bulletin*, 119(2), 254–284. [Abstract (author site)](https://pluto.huji.ac.il/%7Emskluger/files/Download/Kluger%20&%20%20DeNisi%20abstract.doc). Checked: abstract via search snippets only (d = .41 on average, over a third negative).
- Takeuchi, L. & Stevens, R. (2011). *The New Coviewing: Designing for Learning through Joint Media Engagement*. Joan Ganz Cooney Center and LIFE Center. [Report page](https://joanganzcooneycenter.org/?p=5755); [PDF](https://joanganzcooneycenter.org/wp-content/uploads/2014/03/JGC_CoViewing_iPadPrint.pdf). Checked: full text read for the productive JME list and the design principles (kid-driven, multiple planes of engagement, differentiation of roles, scaffolds to scaffold, previous/next, co-creation, fit) and the note on competition.
- Butler, A. C. & Roediger, H. L. (2008). Feedback enhances the positive effects and reduces the negative effects of multiple-choice testing. *Memory & Cognition*, 36(3), 604–616. [PubMed 18491500](https://pubmed.ncbi.nlm.nih.gov/18491500/). Checked: abstract.
- Little, J. L. & Bjork, E. L. (2015). Optimizing multiple-choice tests as tools for learning. *Memory & Cognition*, 43(1), 14–26. [PDF (Bjork lab)](https://bjorklab.psych.ucla.edu/wp-content/uploads/sites/13/2017/01/LittleBjorkMC2014.pdf). Checked: abstract and a later paper citing it (competitive alternatives).
- Sadler, P. M. (1998). Psychometric models of student conceptions in science: Reconciling qualitative studies and distractor-driven assessment instruments. *Journal of Research in Science Teaching*, 35(3), 265–296. [PDF](https://users.nber.org/~sewp/events/2004.05.28/Sadler_PsychometricModels.pdf). Checked: abstract and summaries (1,250 students in grades 8 to 12, misconception distractors).
- AAAS Project 2061 Science Assessment, now hosted by BSCS. [AAAS release](https://www.aaas.org/news/aaas-testing-web-site-probes-students-misconceptions-about-science); [BSCS site](https://assess.bscs.org/science/). Checked: AAAS news release and the hosting note; the item site itself did not load from here.
- Karpicke, J. D., Blunt, J. R. & Smith, M. A. (2016). Retrieval-based learning: Positive effects of retrieval practice in elementary school children. *Frontiers in Psychology*, 7, 350. [PMC4786565](https://pmc.ncbi.nlm.nih.gov/articles/PMC4786565/). Checked: abstract and introduction via search excerpts.
- Vlach, H. A. & Sandhofer, C. M. (2012). Distributing learning over time: The spacing effect in children's acquisition and generalization of science concepts. *Child Development*, 83(4), 1137–1144. [PMC3399982](https://pmc.ncbi.nlm.nih.gov/articles/PMC3399982/). Checked: abstract (36 children aged 5 to 7, food chains, spaced beat massed for generalisation).
- Rohrer, D., Dedrick, R. F. & Stershic, S. (2015). Interleaved practice improves mathematics learning. *Journal of Educational Psychology*, 107(3), 900–908. [IES record](https://ies.ed.gov/use-work/awards/interleaved-mathematics-practice). Checked: abstract via IES (126 seventh graders, d = 0.42 and 0.79).
- Metcalfe, J. & Finn, B. (2011). People's hypercorrection of high-confidence errors: Did they know it all along? *JEP: Learning, Memory, and Cognition*, 37(2), 437–448. [PMC3079415](https://pmc.ncbi.nlm.nih.gov/articles/PMC3079415/). Metcalfe, J. & Finn, B. (2012). Hypercorrection of high confidence errors in children. *Learning and Instruction*, 22(4), 253–261. Checked: the 2011 paper's abstract; the 2012 children study through later papers that cite it, not opened directly.
- White, R. & Gunstone, R. (1992). *Probing Understanding*. Falmer Press. [NZCER summary of POE](https://arbs.nzcer.org.nz/node/7187). Checked: secondary descriptions only.
- Keogh, B. & Naylor, S. (1999). Concept cartoons, teaching and learning in science: an evaluation. *International Journal of Science Education*, 21(4), 431–446. [doi:10.1080/095006999290642](https://doi.org/10.1080/095006999290642). Checked: cited from misconceptions-atoms.md in this folder; not re-read.
- Renkl, A. (2014). Toward an instructionally oriented theory of example-based learning. *Cognitive Science*, 38(1), 1–37. [PubMed 24070563](https://www.pubmed.gov/24070563/). Checked: abstract only.
- Reiss, M. J. & Tunnicliffe, S. D. (2001), and the topic research: [misconceptions-body.md](https://github.com/obulat/obulat/blob/main/research/misconceptions-body.md), [misconceptions-cells.md](https://github.com/obulat/obulat/blob/main/research/misconceptions-cells.md), [misconceptions-matter.md](https://github.com/obulat/obulat/blob/main/research/misconceptions-matter.md), [misconceptions-space.md](https://github.com/obulat/obulat/blob/main/research/misconceptions-space.md), [misconceptions-atoms.md](https://github.com/obulat/obulat/blob/main/research/misconceptions-atoms.md), [app-changes.md](https://github.com/obulat/obulat/blob/main/research/app-changes.md). Checked: read in this folder.
- App code: `science-explorer/app.html` on `origin/main` at 7de4e71. Checked: read the code of every mode named above; option positions and answer lengths counted from the `EXP` and `WHO` arrays.
