# Science Explorer: what to change, based on the misconceptions research

A plan drawn from the six research files in this folder (`misconceptions-{scale,atoms,cells,space,matter,body}.md`). Plain factual errors (neutron counts, moon counts, the planet "one day" label, the planet-distance note, Russian sublimation wording, "pure" meteorite iron, the nucleus "in the middle" duel clue, Turkish moon phase names, hydrogen, mitochondria, kidneys, snow and others) are fixed in [Fix facts found in the fact-check - obulat#35](https://github.com/obulat/obulat/pull/35) and are not repeated here.

**Counts:** 19 fix now, 14 add next, 7 later. Size: S is under a day, M is a few days, L is a new mode.

## Cross-cutting lessons

1. **Children believe what they can see, and pictures beat text.** Before about 11, children reason from what they see and feel. When a picture and a sentence disagree, the picture wins. The app has several pictures that teach the error its text corrects: a Sun smaller than the Earth, an oval seasons orbit, electrons on tracks, a gold-coloured gold nucleus, particles that change colour, vapour drawn as visible lines. Fixing a picture is usually cheaper and does more than adding a sentence. (Sharp 1996; Baxter 1989; Joyce et al. 2008; Harrison & Treagust 1996)
2. **Teach early that tiny, invisible bits still exist and weigh something.** About 90% of 8-year-olds say a speck too small to feel weighs nothing. That one idea sits under "air weighs nothing", "evaporated water is gone", "dissolved sugar disappeared" and "atoms are nothing". A short halving activity moved third graders from under 10% to 60%. It connects Zoom, Matter and Atoms, so it is worth building once and linking from all three. (TERC Inquiry Project, Wiser et al. 2009; Smith, Solomon & Carey 2005; NRC 2007)
3. **Teach connections and chains along with the names.** Children learn organ names and places by 7 or 8 and then stop. Only 2% of drawings show blood circulation. The biggest cell misconception is that cells don't do life's jobs (71%). Middle-schoolers think cells are not made of atoms (27%). The app teaches one part at a time in every topic. The research gaps are chains and journeys: you are made of cells, cells of molecules, molecules of atoms; food goes into the blood; blood comes back to the heart. (Reiss & Tunnicliffe 2001; AAAS 2011; AAAS Project 2061 cell items)
4. **Every picture that simplifies should say how.** Children read diagrams as true size, true colour and true paths. Short honest captions help: "not to scale", "colours are a code", "our pictures are slices", "arrows show the order of steps", "rings show layers". Each costs one line. (Vlaardingerbroek et al. 2014; Talanquer 2006; Joyce et al. 2008; Swarat et al. 2011)
5. **Predict first, then check. "Who is right?" is the best format the app has.** Concept cartoons with real rival ideas, and predict-then-watch experiments, are the methods with the most support at this age. The Matter topic already does both well. Space has the best-documented rival ideas of any topic and has no such items yet. Atoms, Cells and Body have none either. (Keogh & Naylor 1999; Baxter 1989; Samarapungavan et al. 2017; Plummer 2009)
6. **Watch words that mean two things.** Russian ядро and Turkish çekirdek (and English nucleus) name both the cell nucleus and the atom's nucleus, and students mix the two up. Other clashes in the app: "cell" for a periodic-table box, «Дальше» for both "zoom out" and "next", two Turkish words for one electron shell, Turkish "eritmek" (melt) for breaking food down, "mix" for joining atoms, and "leans toward the Sun" heard as "gets closer". (Harrison & Treagust 1996; Keeley 2018; Çakıcı 2005; Sanger 2000)

## Fix now

Things in the app that teach a misconception now: wrong pictures, misleading wording, a scoring bug.

### F1. Sort game marks a correct lysosome answer wrong

*Topic:* Cells · *Size:* S

- **Change:** In the Sort game `CORGS.lyso` is `where:'animal'`, so "Both" is scored wrong. The comparison table (`CCMP.lyso:['y','m']`) shows plant cells with "✓ small", and the label says "Mostly in animal cells". Score lysosomes as `both`, the same way the vacuole (`['m','y']`) is already scored. Add a check that every `CORGS.where` agrees with `CCMP`, so the two can't drift apart again.
- **Misconception:** A child who learns from the table and answers "Both" is told "Not quite". It punishes careful reading and pushes the "one generic cell per kind" idea.
- **Research:** AAAS Project 2061 item CEM001 (generic cell, 43% of grades 6–8); Clément 2007.

### F2. Day and night picture draws the Sun smaller than the Earth

*Topic:* Space · *Size:* S

- **Change:** In the Day and night figure the Sun is `r=60` and half off the edge, and the Earth is `r=90`. Draw the Sun as a huge arc filling the left edge, as the Planets view already does, and draw the sunlight as parallel rays.
- **Misconception:** Children judge real size by drawn size. The Sun-smaller-than-Earth order is common among 10-year-olds.
- **Research:** Sharp 1996 (16 of 42 Year 6 children did not order Sun > Earth > Moon).

### F3. Seasons picture draws a long oval orbit and a tiny Sun

*Topic:* Space · *Size:* S

- **Change:** The orbit is `ellipse rx=150 ry=90`, the Sun `r=30` and each Earth `r=18`. Draw a near-circular orbit seen from above, make the Sun clearly bigger than the Earths, label each position with a month, and draw the axis tilted the same way at every position. Keep the text "not because it gets closer to the Sun".
- **Misconception:** "Closer in summer" is the most common seasons idea at every age, adults included. The stretched oval is the textbook picture that creates it, and here it sits right next to the text that denies it.
- **Research:** Baxter 1989; Trumper 2001 (45% of 13–15-year-olds chose distance); Schneps & Sadler, A Private Universe.

### F4. Planet row puts the outer planets closer together

*Topic:* Space · *Size:* S

- **Change:** In `spaceFigure()` the gap after each planet is 22 px for the inner four and 12 px for the outer four. Make the gaps grow outward, or at least make them equal. The wording of the distance note is already fixed in obulat#35.
- **Misconception:** Children copy the evenly spaced "linear solar system" from wall charts. Here the picture shows the opposite of reality: Neptune is about 30 times further out than the Earth.
- **Research:** Sharp 1996; Miller & Brewer 2010.

### F5. Day and night animation slides the land sideways

*Topic:* Space · *Size:* M

- **Change:** `@keyframes spinx` moves the continents left to right and then jumps back. Replace it with a globe that turns, with a marked stick person who goes into night and comes back out. Show one full turn and label it "one day".
- **Misconception:** Day and night comes from a turning ball. Land that slides and jumps reads as something else. Children who can't picture the spin reuse "the Earth goes round the Sun" for the daily cycle.
- **Research:** Baxter 1989; Vosniadou & Brewer 1994; Plummer 2009 (children acted the spin out with their bodies).

### F6. States slider turns water to gas only at 100 °C, and can show "Sublimation" for ice

*Topic:* Matter · *Size:* M

- **Change:** `mState` makes every particle liquid at 99 °C and every particle gas at 100 °C. `mSetTemp` maps only `liquid>gas` to boiling, so the evaporation card never appears here. Let a few fast particles leave the surface at any liquid temperature (more when warmer) and show the evaporation card when they do. Hold the temperature at 0 °C and 100 °C while the change happens. When one tap on the track jumps water from solid to gas, step through melting and then boiling and show both cards, instead of the sublimation card.
- **Misconception:** The main simulation teaches "water becomes gas only when it boils", while the app's own text says evaporation happens at any temperature. Heated ice melts first; it does not sublimate on a stove.
- **Research:** Stavy 1990; Joyce et al. 2008; Tytler 2000.

### F7. Water particles change colour with the state

*Topic:* Matter, Atoms · *Size:* S

- **Change:** The canvas uses `fillStyle` pale blue for solid, dark blue for liquid and very pale for gas. Use one colour in every state and show the state only through spacing and motion. Pack liquid particles almost touching, and make ice slightly less dense than liquid water, as `CHANGE.freeze.sci` already says.
- **Misconception:** Children give particles the properties of the bulk stuff: they think molecules melt, swell or change. This picture is the one place the app contradicts its own "molecules do not change" message.
- **Research:** Özmen & Kenan 2007 (35–45% of Turkish grade 4–6 pupils said particles grow when heated); Talanquer 2006; Novick & Nussbaum 1978.

### F8. Water cycle draws vapour as visible lines flying to the Sun

*Topic:* Matter · *Size:* S

- **Change:** The `evap` group draws solid blue wavy arrows rising toward the Sun at the top left. Draw them as thin dotted outlines labelled "invisible", point them at the cloud, add one arrow from land or a plant, and add a caption: "Arrows show the order of steps. Water vapour is invisible."
- **Misconception:** This exact diagram teaches that evaporated water goes to the Sun, that vapour can be seen, and that water only evaporates from the sea.
- **Research:** Joyce, Bull, Hipkins & MacIntyre 2008; Bar 1989.

### F9. "Does air weigh anything?" gives two messages

*Topic:* Matter · *Size:* S

- **Change:** The correct `WHO` answer says "Yes, but very little", and its explanation says a bedroom of air weighs about as much as a ten-year-old. Reword the answer to: "Yes. A little air weighs very little, and a lot of air weighs a lot."
- **Misconception:** Children keep one half of a mixed message. Air having weight is an idea children do not form on their own.
- **Research:** Stavy 1988 (via Kind 2004); TERC Inquiry Project.

### F10. Atoms are drawn in the colour of their substance

*Topic:* Atoms · *Size:* S

- **Change:** `atomShells` draws each nucleus "in the element's colour" (gold's is yellow), and metal crystal pieces are tinted gold or copper. Use one neutral nucleus colour in `atomShells` and a neutral code for crystals. Keep CPK colours for molecules, and add one caption wherever coloured atoms appear: "Colours are a code so you can tell atoms apart. Real atoms have no colour."
- **Misconception:** The most stubborn atom idea at every age is that one atom has the properties of the stuff: a copper atom is red, a gold atom is golden. These pictures confirm it.
- **Research:** Ben-Zvi, Eylon & Silberstein 1986; Talanquer 2006; Samarapungavan et al. 2021.

### F11. Electrons run on spinning tracks around a big nucleus

*Topic:* Atoms, Zoom · *Size:* M

- **Change:** The 3D atom (`drawAtom`) puts glowing electrons on visible rings that spin, with a nucleus that fills a visible share of the atom. The shell explainer animates dots on circles. The Zoom carbon art and the `i-atom` icon are the three-orbit logo, though the app shows carbon with two shells. Draw shells as soft fuzzy bands, slow or stop the ring spin, shrink the nucleus and add "Not to scale: a real nucleus would be too small to see here", redraw carbon with two shells, and add to the explainer: "The rings show layers. Electrons don't run on tracks. They make a fuzzy cloud."
- **Misconception:** The planetary atom is the main atom picture students hold, and it lasts into university. Almost every Year 8–10 student drew big nuclei with close, still electrons. Seeing the planetary picture first is what fixes the "set path" idea.
- **Research:** Harrison & Treagust 1996 (46 of 48); BU "Beyond Bohr"; CERP 2024 (75% of Turkish science high school students held a cloud-orbit hybrid).

### F12. Atoms "want" eight electrons

*Topic:* Atoms · *Size:* S

- **Change:** Replace "The outer shell makes friends", "Noble gases like to be alone" and "Atoms share them until each has 8" with pattern wording: "Scientists noticed that atoms often end up with 8 outer electrons" and "Noble gases hardly ever join other atoms". In the explorers layer give the cause: "Positive nuclei pull on negative electrons." "Holding hands" is fine for the youngest.
- **Misconception:** When the octet is taught as the reason atoms join, it becomes "atoms want a full shell", and that blocks later learning about bonding. The app teaches it years earlier than the students in these studies.
- **Research:** Taber 1998; Taber 2002; Talanquer 2015.

### F13. The Lab "mixes" atoms and counts salt as a molecule

*Topic:* Atoms · *Size:* M

- **Change:** Rename "Lab: mix atoms" to "Lab: join atoms" and "Keep mixing!" to "Keep building!". Change "If they make a real molecule, you discover it!" to "real substance". In the collection, mark NaCl, KCl, MgO, CaO, LiF, LiCl, LiH and Li₂O as crystals, and draw MgO, CaO, LiF and LiH as small lattices, the way NaCl already is.
- **Misconception:** "Mixing" hydrogen and oxygen to get water is the compound-is-a-mixture idea. Listing NaCl beside H₂O as an equal teaches that salt is made of molecules, which large shares of students and even teachers believe.
- **Research:** Sanger 2000; Taber 1997; CERP 2016 (Croatian study, 650 secondary students, 264 undergraduates, 86 teachers).

### F14. Shell text contradicts the shell picture, and substance facts read as atom facts

*Topic:* Atoms · *Size:* S

- **Change:** The explainer says the third shell holds up to 18 and shells fill one by one, while `shellsOf` shows potassium as 2, 8, 8, 1. Reword: "The third shell can hold more, but after 8 the next shell usually starts first." On the element card beside the one-atom picture, write substance facts about the substance: "A lump of sulfur is yellow. One sulfur atom has no colour."
- **Misconception:** A careful child sees the shell contradiction. "Sulfur is yellow" next to a picture of one atom turns into "sulfur atoms are yellow".
- **Research:** Talanquer 2006; Kind 2004 (element versus elemental substance); Sanger 2000.

### F15. The nucleus is "the boss", and cell shapes are overgeneralised

*Topic:* Cells · *Size:* S

- **Change:** `ORGT.nucleus` job "The boss" becomes "The instruction keeper". The English DNA zoom line "Most cells have a nucleus in the middle" becomes "inside", as Russian and Turkish already say (the duel clue is fixed in obulat#35). `CELLT.diff` "Animal cells are rounder and softer" becomes "Animal cells have no wall, so they come in many shapes." `DUCELL.wall` "around plant cells only" becomes "around plant cells, but not animal cells".
- **Misconception:** Children think the nucleus is a brain that sits in the centre and runs digestion. The app's own plant picture has the nucleus at the side. "All cells of a kind look the same" is one of the most chosen cell errors.
- **Research:** Riemeier 2005; Bozdağ & Ok 2019; AAAS Project 2061 CEM001.

### F16. Plant sugar never reaches the plant's own mitochondria

*Topic:* Cells · *Size:* S

- **Change:** Add to the chloroplast easy text: "The plant's own mitochondria use this sugar, day and night." Add to the wall easy text: "Under the wall there is still a soft membrane." (The mitochondria wording itself is fixed in obulat#35.)
- **Misconception:** "Plants do photosynthesis, animals do respiration" and "plant cells have no membrane" are both common. The app has the facts, but only in separate lines or in the science layer.
- **Research:** Canal 1999; Haslam & Treagust 1987; Bozdağ & Ok 2019; SAPS.

### F17. Body texts stop before the blood, and the key corrections hide in the science layer

*Topic:* Body · *Size:* M

- **Change:** Lungs: job "Air balloons" becomes "Air sponges", and the easy text ends "…and pass oxygen into your blood". Heart: "pumps blood all around your body" becomes "…round your body and back again". Intestines: "take the good parts of food into your body" becomes "pass tiny broken-down bits of food into your blood". Brain: add "Nerves bring messages back from your eyes, ears and skin. Your brain also keeps your heart beating while you sleep." Move one-line versions of "blood is always red", "bones are alive and grow" and "muscles can only pull" from `sci` to `easy`. Add to the DNA text: "A skin cell and a muscle cell have the same DNA. They use different parts of it." Update the matching duel clues.
- **Misconception:** Children who know "the heart is a pump" still don't know blood comes back. Many think air travels round the body in air tubes, food in special tubes, and that the heart mixes air and blood. Most think different cells hold different DNA. Today 6–8-year-olds never see the corrections, because `sci` is off by default.
- **Research:** AAAS 2011 (air tubes 43%, food tubes 38%, heart mixes 40%, different DNA 58%); Carey 1985; Arnaudin & Mintzes 1985; Çakıcı 2005; Johnson & Wellman 1982.

### F18. Zoom labels promise even steps and use exponents for 6-year-olds

*Topic:* Zoom · *Size:* S

- **Change:** `ZOOMT.hint` says "often 10 times or more", while real steps range from under 2 times to 100 million times. Show each step's ratio in words instead: "About a million times smaller than the last one." Show the `× 10ⁿ` badge only in the explorers layer. Hide the log-length ladder bars in the kid layer, or caption them for explorers: "Each mark along the bar means ten times bigger." Russian `zoomOut:'Дальше'` is the same word as "Next"; use «Отдалить». The carbon line "a million in a row are as wide as a hair" disagrees with the app's own hair width; "about 500,000" fits (check obulat#35 first).
- **Misconception:** Children feel each step as the same amount of shrinking. A 6–9-year-old reads the bars as real lengths, so the bars say a cell is half the size of the galaxy. Negative exponents mean nothing before about grade 4.
- **Research:** Tretter, Jones & Minogue 2006; Siegler & Opfer 2003; Landy, Silbert & Goldin 2013; Swarat et al. 2011.

### F19. Words that mean two things

*Topic:* All topics · *Size:* S

- **Change:** (1) Nucleus: on the first atomic-nucleus screen add "This is the atom's nucleus. A cell has a different thing with the same name.", and the reverse on the cell nucleus. This matters most for ядро and çekirdek. (2) Periodic table: "How to read a cell" becomes "How to read a box", and Russian «Как читать клетку» becomes «…ячейку» (Turkish already says kutu). (3) Turkish shells: pick one of katman and kabuk and use it everywhere. (4) Turkish "eritmek" (melt): the lysosome clue "eriten" becomes "parçalayan"; never use melt for digestion or dissolving. (5) Seasons: "leans toward the Sun" becomes "gets the Sun high in the sky" in all three languages. (6) Moon: pair the nickname "Earth's friend" with "the Moon is Earth's satellite".
- **Misconception:** Shared words make children merge two ideas: atom and cell, table box and living cell, melting and digesting, leaning and moving closer.
- **Research:** Harrison & Treagust 1996; Keeley 2018; Çakıcı 2005; Vosniadou & Brewer 1992; Kaur et al. 2023.

## Add next

Small new content or games that fill the biggest gaps.

### A1. "Cut it in half": tiny pieces still weigh something

*Topic:* Zoom, Matter · *Size:* M

- **Change:** A short activity reachable from the hair step in Zoom and from Matter. Halve a 4 g ball of clay again and again on a scale. Before each cut ask "Will it ever weigh 0 g?". The grams shrink but never reach zero. Past the "too small to see" line the piece becomes a dot labelled "still there, still weighs a tiny bit", and the last steps reach a cell, a molecule and an atom.
- **Misconception:** Tiny or invisible pieces weigh nothing and take no space. This sits under "air weighs nothing", "evaporated water is gone" and "dissolved sugar disappeared".
- **Research:** TERC Inquiry Project, Wiser, Smith, Asbell-Clarke & Doubler 2009 (grade 3: under 10% to about 60%); Smith, Solomon & Carey 2005; NRC 2007.

### A2. Zoom landmarks, "how we see it" bands, and the "made of" chain

*Topic:* Zoom, Cells, Atoms · *Size:* M

- **Change:** Add items in the big gaps: a building or mountain, a city, the Moon and the Sun between Earth and the child; an ant and a grain of sand between hand and hair; a virus between bacterium and DNA. Mark bands on the ladder: eye, magnifying glass, microscope, and "no microscope can show it" at the atoms. At the molecule step add: "You are made of cells, cells are made of molecules, molecules are made of atoms. Atoms are not alive." Beside the cell add: "An elephant has more cells than a mouse. Its cells are about the same size."
- **Misconception:** Size sense breaks far from human size. Children think atoms can be seen in a microscope, that cells are not made of atoms, and that big animals have big cells.
- **Research:** Tretter et al. 2006; Jones & Taylor 2009; AAAS 2011 (27% of middle-schoolers: cells are not made of atoms); Nakhleh & Samarapungavan 1999; Stavy & Tirosh 2000.

### A3. "Who is right?" for space

*Topic:* Space · *Size:* M

- **Change:** Reuse the `WHO` format with the rival ideas the research found. Day and night: "The Sun hides behind the hills" / "The Earth goes round the Sun every day" / "The Earth spins". Moon shape: "The Earth's shadow" / "Clouds" / "We see more or less of its lit half". Seasons: "Closer to the Sun" / "Tilt". Round Earth: "People at the bottom fall off" / "Everyone's feet point to the middle". Gravity: "There is no gravity in space" / "Astronauts are falling around the Earth". Ask for a guess before the answer shows.
- **Misconception:** Space has the best-documented rival ideas of any topic, and the app has no item that puts them side by side.
- **Research:** Baxter 1989 (used this exact format); Keogh & Naylor 1999; Trumper 2001; Sharp 1996.

### A4. The Earth is a ball, and "down" points to the middle

*Topic:* Space · *Size:* M

- **Change:** A globe where the child places stick people anywhere and drops a ball from each hand: it always falls toward the centre. Zoom out from a flat-looking park to the whole ball: "An ant on a football sees flat ground too."
- **Misconception:** This is the base for day and night. Children say "round" and still have people on top only, or "down" fixed in space. All but one of 42 ten-year-olds who picked a sphere had gravity pointing to the surface.
- **Research:** Vosniadou & Brewer 1992; Sharp 1996; Agan & Sneider 2004; Kallery 2011; NGSS 5-PS2-1.

### A5. Stars, and the Sun as a star

*Topic:* Space · *Size:* M

- **Change:** A Stars card or mode: "The Sun is a star. Other stars are suns, many bigger than ours. They look tiny because they are very far away." A daytime sky with a slider that dims the sunlight to show the stars that are there all day. A coin at arm's length that covers a far-away car.
- **Misconception:** Many children say the Sun is not a star, that stars are smaller than the Earth, and that stars are not there in the day.
- **Research:** Sharp 1996 (13 of 42 said the Sun is not a star; 21 said stars are smaller than the Earth); MOSART; NGSS 5-ESS1-1.

### A6. Moon phases: show the cause, and the Moon by day

*Topic:* Space · *Size:* M

- **Change:** Next to the eight-phase grid add a top view (Sun at one side, Earth, Moon on its orbit) linked to "what you see from Earth". Add one line: "It is never the Earth's shadow. That only happens in an eclipse." Add a daytime scene with the Moon in it. If the unreachable `SPACE.moon` card gets wired up, show its distance from the Earth (about 384,000 km) and say "goes round the Earth in 27 days" instead of "one year".
- **Misconception:** The Earth's shadow is the most common phase explanation at every age from 9 to 16. Few children know the Moon is often up in the daytime, and it is one of the hardest facts to shift.
- **Research:** Baxter 1989; Trundle, Atwood & Christopher 2007; Plummer 2009; Trumper 2001.

### A7. Distances, one day against one year, and opposite seasons

*Topic:* Space · *Size:* M

- **Change:** A separate, labelled distance view or scale walk (for example, if the Sun is a football, how many steps away is the peppercorn Earth; compute it from real data). In Day and night and Seasons, show "spins once: one day" and "goes round the Sun once: one year" side by side. Add to Seasons: "When it is summer in Turkey or Russia, it is winter in Australia."
- **Misconception:** Children copy the poster's distances. They merge spinning and orbiting into "the Earth goes round the Sun once a day". The two-hemispheres fact defeats the distance idea of seasons by itself.
- **Research:** Sharp 1996; Trumper 2001 (28% correct on the southern hemisphere item); Miller & Brewer 2010; Baxter 1989.

### A8. "Who is right?" for atoms, cells and the body

*Topic:* Atoms, Cells, Body · *Size:* M

- **Change:** Atoms: "If you could see one gold atom, would it be golden?", "Are atoms alive?", "Are cells made of atoms?", "When wood burns, are its atoms gone?". Cells: "Is a bacterium a whole living thing?", "Does an elephant have bigger cells than a mouse?". Body: "What colour is the blood in your veins?", "Where does your breath go after your lungs?", "Do food and drink go down the same tube?".
- **Misconception:** These target inherence, "atoms are alive", "cells are not made of atoms", atoms destroyed by burning, blue blood, air tubes and separate drink routes.
- **Research:** Talanquer 2006; AAAS 2011; Gençbay 2016; Garcia-Barros et al. 2011; Keogh & Naylor 1999.

### A9. Count the atoms before and after in the Lab

*Topic:* Atoms · *Size:* M

- **Change:** Start reactions from H₂ and O₂ instead of loose single atoms, and show an atom tally before and after: "Same atoms, new partners. None made, none lost." Add one burning example: the wood's atoms go into the air as gases.
- **Misconception:** Many students believe reactions create, destroy or change atoms.
- **Research:** AAAS Project 2061, Lane 2011 (40% created, 40% transformed, 36% destroyed); NRC 2007.

### A10. "Is it made of cells?" sort

*Topic:* Cells · *Size:* M

- **Change:** Sort flower, skin, bone, apple, worm, mushroom, meat and leaf against sand, rock, water, milk and sugar, then show the rule. Add the line: "You are built of cells, like a wall is built of bricks. Unlike bricks, cells are alive and come in many shapes."
- **Misconception:** Children think the body is a bag that contains cells, that some living parts are not cells, and that sugar or water are made of cells.
- **Research:** Keeley 2018; AAAS Project 2061 CEM003 (36% of grades 6–8); Riemeier 2005.

### A11. A cell is a living thing: its jobs, one-celled life, growing and splitting

*Topic:* Cells · *Size:* M

- **Change:** Three short cards in Cells. "Each cell eats, drinks, throws away rubbish and builds new bits of itself." "A bacterium or a yeast is a whole living thing made of one cell. It has no stomach and no legs, but it still eats and grows." "To grow, a cell gets bigger, then splits in two. You began as one cell."
- **Misconception:** The most chosen cell misconception is that cells don't build their own parts. Many think there are no one-celled living things, and that dividing makes cells smaller.
- **Research:** AAAS Project 2061 CEM056 (71%) and CEM005 (39%); Hasiloglu & Eminoglu 2017; Riemeier & Gropengießer 2008.

### A12. Cells are 3D and come in many shapes

*Topic:* Cells · *Size:* M

- **Change:** One line on the cell screen: "Cells are not flat. Our pictures are slices, like an orange cut in half." A gallery: nerve, muscle, red blood, skin, root hair, bacterium. Caption both diagrams "Parts not to scale". In `CELLT.look`, say what onion skin really shows (walls and a dot of nucleus, no colours) beside a real micrograph.
- **Misconception:** Children think cells are flat drawings and that all cells are the round or the brick-shaped one. They read diagram parts as true size.
- **Research:** Vijapurkar, Kawalkar & Nambiar 2014; Clément 2007; Vlaardingerbroek, Taylor & Bale 2014; Lazarowitz & Naim 2014.

### A13. Tap the tubes, and find parts by their job

*Topic:* Body · *Size:* M

- **Change:** Add tap targets for blood and blood vessels (bright and dark red, never blue), the food pipe, the windpipe (already drawn but unnamed), and nerves with the spinal cord. Give the bladder its own target. Add a "Find the one that…" round: "Find the part that sends blood round your body."
- **Misconception:** Children draw scattered organs with no tubes between them. Only 2% of drawings show circulation. Knowing where a part is doesn't predict understanding; knowing what it is for does.
- **Research:** Reiss & Tunnicliffe 2001; Jaakkola & Slaughter 2002; Gençbay 2016.

### A14. New matter experiments and harder sort items

*Topic:* Matter · *Size:* M

- **Change:** Experiments or "Who is right?" cards: a metal and a wooden spoon in one room have the same temperature; a thermometer in an empty mitten doesn't warm up; melted chocolate sets again, a cooked egg never turns raw; an upside-down cup with a tissue pushed into water keeps the tissue dry; a dish of salt water dries and leaves the salt (why rain isn't salty). Sort it: add sand, sugar, sponge, dough, honey, oil and toothpaste, with the reason shown.
- **Misconception:** Heat versus temperature, reversible changes, air taking up space and non-typical solids and liquids have no coverage now. The sort game only confirms the prototypes children already hold.
- **Research:** Erickson 1979; Keeley probes; NGSS 2-PS1-4; Stavy 1988; Stavy & Stachel 1985.

## Later / bigger

New modes and age layering.

### L1. True-scale zoom and a powers-of-ten mode

*Topic:* Zoom · *Size:* L

- **Change:** Keep the previous object visible in the next frame (the hair as a thick bar behind the cell, the child as a dot beside the Earth) and make the zoom animation longer for bigger jumps. For explorers, a mode with exactly ×10 per press and a counter: "You are 7 zooms away from the Earth."
- **Misconception:** Every object fills the same frame, so a galaxy and a proton look alike. Stepping between neighbouring scales with the last one in view improves estimates, and true-scale zooms beat exaggerated ones.
- **Research:** Resnick, Newcombe & Shipley 2017; Schneps et al. 2014; Jones et al. 2011.

### L2. Body journeys and teams

*Topic:* Body · *Size:* L

- **Change:** "Follow your sandwich" (mouth, food pipe, stomach, small intestine, into the blood; the rest goes out), "Follow a breath", "Follow the blood" (heart, body, heart, lungs, heart) and "Who helps you run?". Start with "Put what's inside you" on a blank outline, then reveal the real picture.
- **Misconception:** Children's drawings level off at isolated organs by 7 or 8 and stay there into adulthood. A journey is the simplest way to show a system.
- **Research:** Reiss & Tunnicliffe 2001; Inagaki & Hatano 1994; Teixeira 2000.

### L3. Sky patterns for the youngest, the seasons cause for the oldest

*Topic:* Space · *Size:* L

- **Change:** For 6–8: drag the Sun from sunrise to sunset and guess where it will be at lunchtime; a Moon diary that shows the next shape. For 10–11 explorers: a torch test where straight light and slanted light fall on squared paper, for the cause of seasons.
- **Misconception:** At 6–8 the research supports observing patterns. The causes of phases and seasons fit about 10–11.
- **Research:** Plummer 2009; Agan & Sneider 2004; NGSS 1-ESS1 and MS-ESS1-1.

### L4. Fewer organelles by default

*Topic:* Cells · *Size:* M

- **Change:** Default layer: membrane, wall, cytoplasm, nucleus, chloroplast, mitochondria and vacuole. Ribosomes, ER, Golgi, lysosomes and centrioles move to explorers, together with their Find and Sort items. In explorers, give each analogy its limit: "The nucleus keeps the instructions. It does not think."
- **Misconception:** Twelve named parts compete with the core ideas. Analogies that nobody questions keep misconceptions alive.
- **Research:** NGSS MS-LS1-2 (five parts even for grades 6–8); Dreyfus & Jungwirth 1989; Flores, Tovar & Gallegos 2003.

### L5. Inside the atom, for explorers

*Topic:* Atoms · *Size:* M

- **Change:** An electron-cloud view beside the shell view. Ball-and-stick and space-filling models side by side, each with "what it shows and what it hides". "Atoms stick because positive nuclei pull on negative electrons." A magnet-ball feel for bonds.
- **Misconception:** Students who see one model take it as the real thing. Bonds get pictured as sticks.
- **Research:** Harrison & Treagust 2000; Kaur et al. 2023 (magnetic tennis-ball atoms for Year 3).

### L6. A second substance in the states mode

*Topic:* Matter · *Size:* M

- **Change:** Add chocolate, butter or wax to the slider with its own melting point, and one demonstration of a liquid other than water boiling.
- **Misconception:** Learning about changes of state from water alone doesn't carry over to other substances.
- **Research:** Coştu 2008; Kind 2004.

### L7. An age setting that drives the layers

*Topic:* All topics · *Size:* L

- **Change:** Replace the single "For explorers" switch with a younger or older choice (about 6–8 and 9–11) that sets the defaults: which modes show, whether exponents appear, how many organelles, pattern or cause. Keep "For explorers" as an extra opt-in on top.
- **Misconception:** The research gives clear age orders: patterns before causes, tiny bits before the inside of the atom, organs before systems before cells.
- **Research:** NRC 2007; NGSS progressions; Agan & Sneider 2004.

## Age layering

The kid layer is what every child sees. "For explorers" is the opt-in science layer (`S.sci`), and later the older setting from L7. Rule of thumb from the research: patterns and comparisons first, causes and notation later, and any correction of a common misconception goes in the kid layer.

| Topic | Kid layer (default) | For explorers |
|---|---|---|
| Zoom | Comparisons in words ("about a million times smaller"), body anchors, landmarks, what you can see with which tool, "you are made of cells, cells of molecules, molecules of atoms", cut-it-in-half. | Powers of ten and ×10ⁿ notation, the log ladder with its caption, a constant ×10 mode, quarks and the Planck length. |
| Atoms | Everything, air included, is made of tiny bits that keep existing; one atom has no colour, shine or wetness; about 118 kinds; atoms are not alive; atoms join in fixed numbers; the Lab without the octet. | Protons decide the element, ions and isotopes, shells as layers, the electron cloud, why atoms stick (electric pull), crystals against molecules, atom counting in reactions. |
| Cells | Living things are built of cells; you need a microscope; each cell is alive and does jobs; one-celled life; cells are 3D and many-shaped; grow then split; seven parts. | Ribosomes, ER, Golgi, lysosomes, centrioles, cytoskeleton, analogies with their limits, the plant and animal comparison table. |
| Space | Sky patterns, the Moon and stars in the daytime, the Sun is a star, sizes by comparison, the Earth is a ball and "down" points to the middle. From about 8: spin is a day, orbit is a year, gravity reaches into space. | Why the Moon changes shape, the cause of seasons (tilt and light angle), distances in km, elliptical orbits. |
| Matter | Solid and liquid by behaviour, changes that go back and changes that don't, tiny bits still weigh something, air is stuff, evaporation and condensation, weight stays the same, warm clothes keep your heat in. | The particle rules in full, sublimation and deposition, boiling points of other substances, heat against temperature, why ice floats. |
| Body | Organs and their jobs, one food tube, a windpipe to sponge-like lungs, blood that loops back and is always red, living bones, muscles that pull, nerves both ways. | Villi and air sacs, gas exchange, oxygen-poor and oxygen-rich blood, "same DNA, different pages", genes from both parents. |

## Sources

- [Children's misconceptions: scale and size - misconceptions-scale.md](https://github.com/obulat/obulat/blob/research/research/misconceptions-scale.md)
- [Children's misconceptions: atoms - misconceptions-atoms.md](https://github.com/obulat/obulat/blob/research/research/misconceptions-atoms.md)
- [Children's misconceptions: cells - misconceptions-cells.md](https://github.com/obulat/obulat/blob/research/research/misconceptions-cells.md)
- [Children's misconceptions: space - misconceptions-space.md](https://github.com/obulat/obulat/blob/research/research/misconceptions-space.md)
- [Children's misconceptions: matter - misconceptions-matter.md](https://github.com/obulat/obulat/blob/research/research/misconceptions-matter.md)
- [Children's misconceptions: body - misconceptions-body.md](https://github.com/obulat/obulat/blob/research/research/misconceptions-body.md)
- [Fix facts found in the fact-check - obulat#35](https://github.com/obulat/obulat/pull/35)
