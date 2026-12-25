# How long can an imperfect balance hide something? What is in print

25 December 2026, digger. For the proposed question of S-0010. Marks: [part] = the parts named were read, [abstract], [extract] = a search summary only, [title], [memory], [own] = my step, **not attacked**. About 20 queries (11 on the web, 6 on arXiv, the rest in Crossref). One web query, on hiding mass from cargo scanners that weigh by gravity, was refused by the search tool. I did not try again.

## Answer

1. **The whole question was not found:** nobody I saw asks how long a group of bodies can hide from watchers inside, and what they must measure.
2. **Its parts are known.** Which arrangements are unstable, which masses are silent, and how to keep a balance in a machine: each has its own literature.
3. **Laboratories live with this question every day, and one of them has the best answer to "what must they measure": turn the balance round, so that cancelling becomes adding** (section 4).
4. **A real case of a hidden balance of masses exists:** mountains that pull too little (section 5).

## 1. Are symmetric arrangements stable?

| Source | What it answers | What it leaves |
| --- | --- | --- |
| Fusco, Gronchi, Negrini, arXiv:0903.1397, Invent. Math. 185, 283 [part: introduction] | many equal free bodies can move for ever with the turns of a Platonic solid | says nothing of hiding; no central mass in what I read |
| Fenucci, Gronchi, "On the stability of periodic N-body motions with the symmetry of Platonic polyhedra", arXiv:1801.06429, Nonlinearity 31, 4935 (2018) [abstract, word search] | **all their orbits seem unstable**; for some it is proved with a computer | no heavy centre, as far as I saw. Times to grow may stand in their tables; not read |
| Vanderbei, Kolemen, arXiv:astro-ph/0606510, Astron. J. 133, 656 (2007) [part: abstract, introduction] | Maxwell's ring: n equal bodies on one circle. Unstable for n = 2 to 6. For more bodies stable if the centre is heavy enough; for large n the ring must weigh less than 2.298/n^2 of the centre | motion in one plane only. **Such a ring cannot hide its tide**: all bodies lie in one plane |
| Moeckel, J. Dyn. Diff. Eq. 6, 37 (1994) [extract] | a test for stability when all bodies but one are light | bodies that turn like one rigid wheel. Our twelve cross each other's paths, so this does not apply |

**So a stable ring exists but does not hide, and twelve that hide are not covered.** The best open piece: is a hiding arrangement around a heavy centre ever stable? Not found.

*What our own runs suggest [own]* (`scripts/free_bodies_hidden_tide.txt`): two regimes.
- *Very light bodies:* a wrong start only makes each body early or late. The error grows in step with time, so the hiding time goes about like 1/error.
- *Heavier bodies* (1/1000 of the centre): the error multiplies by about 13 in each round (from 2e-4 to 0.5 in three rounds). The run without a push, which grows from rounding errors, shows about 14 and later about 4 in each round. The hiding time then grows only with the logarithm of the care taken.
- One run for each case, one start. A guess to be tested, not a result.

## 2. Limits on hidden masses, from tides or from ranging

- For a ninth planet: Fienga and others, Astron. Astrophys. 640, A6 (2020) [extract]: with ranging to Cassini and Juno, such a planet is not closer than 500 times the Earth's distance from the Sun.
- **One hidden thing can cover another:** Pitjeva and Pitjev (2018) [extract] find that the pull of the small bodies beyond Neptune can mask such a planet. The review arXiv:1902.10103 [extract] says that these bodies, with 0.02 Earth masses, act about like a planet of 10 Earth masses at 540 distances. This is likeness, not cancelling.
- *What is left:* these works fit one body or one ring. I saw no limit that allows for several bodies which cancel. Such a limit would be new in form, but the case is far from nature.

## 3. Silent masses

- Yurtsever and others, "On the gravitational inverse problem", arXiv:1004.4939 [abstract, word search]: endless many mass patterns give the same field. They describe all differences that give none, for the pull and for its gradient. Geology calls these "annihilators" [extract].
- **They look from outside, and there silent means plus and minus mass.** Real masses all pull, so from far away the total always shows.
- **From inside it is the other way round:** an even hollow ball of real mass is silent at every order (Newton) [memory]. So the perfect hiding place for watchers inside is a shell. Twelve bodies are a coarse shell [own].
- *What is left:* the step from few bodies to many. With N bodies of fixed total mass placed at random, the tide falls about like 1/sqrt(N) [own]. How long must watchers look to tell a swarm from a smooth shell? Not found.
- Sources of waves that send out nothing ("non-radiating sources") are a large subject [memory]; my one query brought nothing on gravity.

## 4. Where such a balance is used and feared, with public numbers

**LISA Pathfinder** (satellite, 2015 to 2017). Two free cubes 38 cm apart; the satellite's own mass pulls at them. Tungsten pieces cancel this.
- Source: arXiv:1604.08360 [part: LaTeX, balance and errors]. Allowed difference 0.65 nm/s^2. The inner pieces can cancel up to about 50 nm/s^2. Calculated rest 0.012, with an error of 0.283 nm/s^2. **So the claimed zero is about twenty times finer than its error.**
- **The balance ages by itself.** Burning fuel shifts it from -0.086 to +0.086 nm/s^2 over the mission (calculated). The paper gives the day for which it is right.
- In flight: arXiv:2405.05207 [part: word search, one section]: a slow drift was seen in all runs; emptying tanks and bending parts are two predictable causes, and a rest remains. This is an imperfect balance watched from inside. I did not find the measured size of the constant part.

**Torsion balance in Seattle** (Eöt-Wash), arXiv:1207.2442 [part: apparatus, errors].
- Large masses nearby cancel the uneven pull of the hillside "by more than two orders of magnitude".
- **To see what is still hidden they turn these masses by 180 degrees. Then they no longer cancel but double the effect**, and the small rest can be worked out.
- They also fear a false zero in nature: a new push and a new pull could cancel. Against that they use 9 materials and 3 different sources of pull. They call an accident as good as that unreasonable.

**The lesson for our question [own].** Waiting is the weak way. The strong ways are: (a) turn or move part of the balance; (b) repeat with another material or place; (c) look one order higher; (d) wait, if nothing can be moved. Watchers who can move themselves have (b) and (c) for free.

## 5. A wrong or puzzling zero that hid a balance

**Mountains that pull too little.** Pratt, Phil. Trans. R. Soc. 145, 53 (1855) [abstract]: in North India the plumb line is off by 5.236 seconds of arc between two stations. The computed pull of the Himalaya is much larger. Airy, same volume, 101, and Proc. R. Soc. [abstract]: he was surprised at first, then said it could have been expected: the crust floats on something denser. So light matter below hides heavy matter above. Bouguer had seen too small a pull in the Andes a century before [extract].
- It is a real balance of hidden mass, with a cause (floating), so it lasts. It is not a full zero: about a third of the expected pull was left [extract].
- *What betrayed it:* a calculation of what should be there. The watchers knew the mountain.

**Magnets with total zero.** Shull and Smart, Phys. Rev. 76, 1256 (1949) [extract]: in manganese oxide neutrons showed magnets in two opposite sets. The sum is zero, the parts are strong. Betrayed by a probe that sees the pattern and not the sum. It was predicted by Néel, so it was no wrong null result.

**Not found:** a famous null result in an experiment on forces that was later shown to be two errors cancelling. One query only.

## 6. What would remain for us

1. **A small clean theorem or number:** the hiding time of N light bodies around a heavy centre, in the two regimes of section 1, with the least N and the best arrangement. I found nothing on it. A rival says: "it is only the known growth of errors in orbits, with a new name." That is mostly true.
2. **The better half is "what must they measure".** The rule "turn it round" is known to every good laboratory. New could only be a sharp statement: which *one* act of the watchers uncovers *every* balance of N bodies? This stands close to our claims clm-k5hgsk43 and clm-5g8cq3ad (how many test bodies are needed against an unseen tide). Search those first.
3. **A test on nature:** the drift of LISA Pathfinder is the best public case, but its causes were studied by its own team. Whether its data are open I did not check.

My honest view: point 1 is cheap and safe but small. It will not surprise anybody.

## Limits

One afternoon's search, open pages, English. Most sources only in part. The word "stealth" was not searched in cosmology, and the large literature on orbits that become unstable by close meetings was not opened; it may hold the growth law of section 1.
