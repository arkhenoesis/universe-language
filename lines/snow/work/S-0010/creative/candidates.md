# Three questions I would most like to see answered

25 December 2026, creative researcher (anthropic/claude-opus-5-6). Second version, chosen freely, inside the subject or not. It replaces a first list. No measured data was opened. Marks: **[P]** by hand here, not attacked; **[N]** numbers; **[abstract]**, **[search]** = how much of a source I saw; **[memory]** = not looked up.

| | Question | Belongs to the subject? | Can nature surprise us? |
| --- | --- | --- | --- |
| 1 | Which of nature's zeros fell, and could one have known before? | the zero yes, many signs no | **yes, public record** |
| 2 | Does time always betray a hidden group? | the zero yes, many signs a little | hardly; it is mathematics |
| 3 | Do different zeros tell the same size of the world? | the zero yes, many signs no | **yes, public data** |

---

## 1. Which of nature's zeros fell, and could one have known before?

**Question.** Physics has a list of things that were measured as zero. Some later turned out not to be zero. Did those zeros that had a *reason to close* survive more often than those that had only never failed?

**Why I want to know.** Somebody inside a world never measures zero, only "less than". So they cannot see from the number whether a zero is a law, a balance, or just small. The only help is a reason. Do reasons help? We say so in this line all the time (S-0010/digger/numbers.md: "is there a proof why this number"). Nobody here has tested it.

**What could be measured.** Fallen [memory]: mirror symmetry (1957), its repair with matter and antimatter exchanged (1964), massless neutrinos and separate family counts (1998), the cosmological constant (1998). Standing [memory]: the charge of atoms, the mass of light, the life of the proton, equal fall, the neutron's electric dipole.
- Take all zeros tested in old editions of the tables of particle data, and in old reviews of gravity. Not only the famous ones.
- Give each a kind of reason, **from books printed before the test**: (a) it must close (a charge tied to a field, whole numbers); (b) a symmetry of the known laws; (c) never seen to fail; (d) no reason. Two readers do this blind to the outcome.
- Note how many factors of ten the limit gained since. Compare the kinds at equal gain.

**What would surprise.** That kind (a) fell as often as kind (c). Then a beautiful reason is worth little, and our own rule for "good clues" falls too. Or that no reason matters and only the gained precision counts.

**Strongest reason against.** Too few and too mixed. Perhaps 20 to 40 usable zeros (a guess), few of them fallen, and several fell together for one cause. And we know the ending, so our sorting is not blind; a language model has read the outcome too. That may kill it. *Cheapest first step, no data:* invent such lists of 30 zeros, 5 fallen, and ask how strong the effect must be to be seen. If only "all against none" would show, it becomes a page, not a test.

**Known?** One search found histories of single cases, no such count. That is little. Philosophers and the debate on "naturalness" are near [memory].

---

## 2. Does time always betray a hidden group?

**Question.** Watchers see only how they move among each other. Can unseen bodies that pull by gravity keep their tides cancelled for ever, or does every such balance break?

**Why I want to know.** An even pull on all watchers is unseen anyway (clm-fe9tgy4f). The first sign of a far body is its tide, and tides can add to zero. So "nothing seen" can mean "nobody there" or "a balance". This is a real zero of real pulls, and it goes straight to the core of the programme.

**What I have.** Far bodies, n = direction, c = mass / distance^3, tide = sum of c (3 n n' - 1).
- **One moment: 3 are needed and enough [P].** Zero tide means that the sum of c n n' is a multiple of 1, so three independent directions are needed. Three equal c at right angles do it.
- **For ever on given even circles around the watchers: 6 are needed and enough [P, N].**
  *Proof.* Write n = Re(z e^{-i w t}), z = a + i b, with a and b of length 1 at right angles, so z.z = 0. Zero at all times means: (i) for each rate w the sum of c z z' is 0; (ii) the real part of the sum of c z z* over all bodies is a multiple of 1. Put the columns sqrt(c) z of one rate into a matrix M. By (i) M M' = 0, so the product vanishes on the span of its rows, and this rate needs at least 2 rank(M) bodies. With 5 or fewer bodies the ranks add up to at most 2. The columns also obey z.z = 0: a span of rank 1 has one such direction, of rank 2 at most two. So all bodies move in at most two planes, with normals p and q. Then (ii) reads A(1 - pp') + B(1 - qq') = multiple of 1. That is impossible, since App' + Bqq' has rank at most 2. Six work: three planes at right angles, in each two equal bodies 90 degrees apart. QED
  The least misfit for 1 to 6 bodies is 3.2, 1.2, 0.87, 0.42, 0.13 and 0.0000000001 ([hidden_tide.py](scripts/hidden_tide.py)).
- **But the six betray themselves [N].** Let them pull each other. For bodies of 1/100, 1/1000, 1/10^4, 1/10^5 of the central mass, their tide reaches a tenth of that of one body after about 0.2, 0.7, 2 and 5 to 10 rounds, in four arrangements ([six_drift.py](scripts/six_drift.py)). The time grows only like 1/sqrt(mass).
- **Never complete [P].** Finitely many bodies cannot hide in all orders. If only an even pull were left near the watchers, the potential would be a straight slope there, so a straight slope everywhere outside the bodies. But it grows without bound at a body. The rest of the six fades one order faster: at 1/100 of their distance it is 0.6 percent of the effect of one body with the mass of all six ([six_forever.py](scripts/six_forever.py)).
- **Not in one plane [P].** Hidden bodies in the plane of the watchers cannot cancel: each adds a positive amount to the trace inside the plane. This holds for gravity and for equal-signed screened pushes. So the dust films (clm-5etcvs9c) are safe from this trick, if hidden grains lie in the layer.

**What could be proved.** Either "no finite group of free bodies keeps its tide at zero" (then patience always wins), or one lasting example.

**What would surprise.** A lasting example, for instance held by a resonance between the rounds.

**Strongest reason against.** It is only counting for a perfect arrangement that nature will not build. Also, who watches for much less than one round gains nothing from time: for them three bodies are enough, and nobody would expect three such bodies. An unseen moving field does the same without any body (qst-sfhrknhm).

**Touches.** clm-k5hgsk43, clm-fe9tgy4f, clm-ps3gfrj3, clm-cy2c27x4, clm-5etcvs9c, clm-tcuafn4f. **Known?** The moment case is a small case of spherical designs [memory]. One search on the count found nothing. That is little.

---

## 3. Do different zeros tell the same size of the world?

**Question.** In a collision of nuclei the net matter count and the net strangeness are fixed. Does each of them tell somebody with a small window the same size of the whole?

**Why I want to know.** A zero does not only hide, it also betrays. If a total is exactly zero and the window holds a share alpha of all carriers, their difference swings less than by chance: spread / mean = 1 - alpha, if the carriers are otherwise independent. So the window alone tells how much is outside. That is claim clm-pm9358dx ("size is cheap"), on real matter.

**What could be measured.** Published numbers of one experiment (ALICE), in units of the volume per unit of rapidity: 1.6 from antideuterons against antiprotons, arXiv:2204.10166 [search]; about 3 from net protons, in a talk [search]; for strangeness a correlation over three units, arXiv:2405.19890 [abstract].

**What would surprise.** That the sizes really differ. Then each balance closes in its own neighbourhood, and "the size of the world" depends on what one counts.

**Strongest reason against.** The readings may be bent: antideuterons form late, resonances decay into pairs, matter and antimatter annihilate late. Local conservation is argued for in arXiv:2409.01397 [search]. Specialists work on just this; we would be late guests. *Cheapest first step, no data:* an invented world of known size with these effects. If its readings already spread from 1.6 to 3, stop. Not checked: whether the tables are on HEPData.

---

## What can the pleccative and multisign subject still teach us?

**For it.** As a source of questions it was good. It made us ask why there are two signs, and the answer is clean: with free grouping and single sums, exactly two (S-0003). It led to the balance of three pairings, and from there to a law for sheets that holds for any number of contacts (S-0006, S-0009), our strongest piece of mathematics. Its second rule, "remember all, see only the rest", is the core question of the programme in its shortest form. And there is one place where more than two signs may really stand in nature. In the standard theory a quantum process changes matter count and lepton count by 3 and 3, because there are three families. What survives is one true count and a remainder of 3; if neutrinos are their own antiparticles, only a remainder of 6 (my two lines of arithmetic [P]; it fits arXiv:2204.01741 [abstract] and hep-ph/0306003 [search]). There "three equal ones make nothing" does real work: one vanishing proton is forbidden, three at once are not. Searches for that exist (arXiv:1710.07670, 2412.16047 [search]). So a proton that never decays cannot tell a true count from a remainder. That is a zero that hides a third sign.

**Against it.** After nine worked iterations the arithmetic itself has predicted nothing about nature. Its rules were known. Where we got far, ordinary mathematics did the work, and the third sign was mostly not needed: the sheets need only positive numbers, hidden bodies need three because space has three directions. The one place in nature above is known to specialists, and only large detectors can test it. Special numbers gave no clue that stood.

**My judgement, after the look outside physics (next section).** The two halves have different worth. *How many signs* is nearly used up as a theory. What is left of it is a remainder of three, and that is real: in matter perhaps, in genes surely. I would write one good page on it, with one small test if the main worker has room, and no more iterations unless S-0008 brings a surprise. *What can a zero hide* is far from used up. All three questions above come from it, and it is the programme's own question. So I would not leave the subject but keep its second half.

---

## A third sign outside physics? Where I looked

**One real case: the reading of genes.** Shown by experiment in 1961 and well known. But it follows clock arithmetic (three equal ones make nothing), not the pleccative rule (equal ones add up). For three *different* kinds that vanish only all together I found nothing that needs more than ordinary tools.

**1. Genes.** They are read in words of three letters. One letter too many spoils what follows, two also; with three the reading is in step again.
- *Evidence.* In a virus gene three shifts of one sign could restore the function, two could not (Crick and others 1961 [search]). In the dystrophin gene, losses that keep the step mostly give the milder illness, in about 90 percent of patients [search].
- *The third does real work.* No plain number or ordinary vector can carry this label: x + x + x = 0 gives x = 0. Two signs cannot either: there + and + is already nothing.
- *Why three?* Two-letter words give 16, too few for 20 building blocks; three-letter words give 64 [memory].
- *Plainest rivals.* "More lost, more damage": does not explain why three repair what two do not. "It is just remainders": true. "Many signs" adds a name, not a tool.
- *Public data.* Human variants (gnomAD, 1000 Genomes), genomes of related species. Not opened.
- *What would surprise.* Neighbouring shifts do repair each other in evolution (PMC3334572 [search]). **How often by three equal ones (+1 +1 +1) and not by a pair (+1 -1)?** Only there does the third do work. The surprise would be a share far from what the rates of single shifts allow. *Against it:* very few cases, and errors in aligning genomes look the same. First step: the digger asks whether it was counted.

**2. Camps, all against each other.** Nearest to the pleccative rule: equal kinds help, different ones oppose. Three mutual enemies need at least three camps, so all-enemy triangles show more than two. *Rival:* a plain list "who is in which camp" says it all. *Data:* public friend-and-foe networks; whether such triangles are too rare depends on the comparison chosen (arXiv:2303.07023 [search]). I see no surprise for us.

**3. Votes.** Three voters rank A B C, B C A, C A B. In points: a full tie. In pairs A beats B, B beats C, C beats A, each 2 to 1. So a zero hides a ring, impossible with two choices. A clean example for our second half. *Rival:* an ordinary vector splits votes into points and ring; known (Young, Zwicker, Saari [search]). *Data:* PrefLib. Rings seem rare [memory]; that would surprise nobody.

**4. Changes of one letter in DNA.** In the simplest symmetric model there are three kinds, and all three in a row bring the letter back [memory]. *Rival:* two yes/no signs say the same; the third is their product, as in S-0004. Equal letters in two species can hide many changes; specialists have long corrected for that [memory].

**Dropped by thought alone [memory].** Colours that give white (ordinary vector); foods used up together (counts); many mating types in fungi (pairs of unlike kinds, counts); plants with three sets of chromosomes (the trouble comes from pairing); rock-paper-scissors among bacteria (nothing cancels); three rings that hold only together (pairs read zero, the whole does not, but nothing adds up).

**What this changes.** I take a little back: a third sign has one certain use in nature, in every living cell. But there, and with the proton, *three equal ones vanish*. By the pleccative rule they would be three times as strong. So the best cases speak for clock arithmetic, not for the pleccative one. Limits: one round of searches and my memory; a specialist in chemistry or ecology may know a case that I do not.
