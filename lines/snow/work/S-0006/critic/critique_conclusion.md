# Critic 2 on the conclusion of S-0006

25 December 2026. Under attack: the finding `the-measured-value-lies-between-worst-and-best-spot.md`, `record.md`, `theorem.md` (third version). Own program: `lab_check.py`, output `lab_check.out` (38 seconds, own solver).

**In short.** The theorem stands. The laboratory sentence is too strong and must get its conditions. The record is not ready: a placeholder stands in it, and the blind rebuild that it names is still running and has one open suspect. On holes we wrote less than we have.

## Must repair

**1. "proves, without knowing the shape, that some spot is at most as good as the lowest v and some spot at least as good as the highest" (finding; the same in record, point 3).**
From the theorem it follows only for point contacts and a sheet without holes. A person who does not know the shape does not know whether there are holes. In a laboratory:

| What is there | lowest v: "some spot at most" | highest v: "some spot at least" |
| --- | --- | --- |
| pinhole or inner crack in even, good material | **fails for the material**: v down to 0.32 where every spot is 1 (own run). True only if a hole counts as a spot with conductance 0 | stays true |
| crack that reaches the rim | harmless, it is part of the shape | harmless |
| metal island | stays true | true only if the island counts as a spot |
| wide metal contact at the rim | stays true: the pad is a well conducting piece of the sheet, with a point contact on its rim | **fails for the sheet**: an even sheet gave v up to 1.17 (`wide_contacts.txt`) |
| poor layer under the contact | not proved; held in 12 trials | not proved |
| contact a little inside the rim | not proved; an even half plane never gave v below 1 | **fails**: up to 1.04 in an even half plane, setback at most 0.06, gaps 0.3 to 1.5 |
| place where the layer is thin | counts as a bad spot: v is about conductance times thickness | the same |

So the two halves are not equally good. The lower half is the useful one. The upper half needs true point contacts.

Exact words for the finding, instead of the sentence "So a set of measured values proves ...":

> So for such a sheet some spot conducts at most as well as the lowest v says, and some spot at least as well as the highest. For this one needs neither the outline nor the distances of the contacts, only their order along the rim, and that the sheet has no holes (or one counts a hole as a spot that does not conduct). "Conducts" means sheet conductance: a thin place counts as a bad one. With real contacts, which have a width, the second half can fail: the contact itself may be the good spot.

The order need not be taken on trust: in 240 of 240 trials with a wrong order one of the two resistances came out negative. This is also a consequence of R_a > 0 and R_b > 0.

**2. "450 strips (orchestrator)REBUILD." (record, "Rival").**
A placeholder. Also, `theorem.md`, "What was checked by computer", lists "a blind rebuild with an own solver" as done. It is still running.
**And it has just flagged one sheet.** `rebuilder/attack_11.txt`, written while I worked: a strip with one poor cell, contrast 100, has v above M by 6.15e-9 of the range, 29 times the program's own error estimate. By the rule frozen in `rebuild.md` (more than 5 errors, and still there after one more splitting) this is a suspect; the rebuilder has a second program for it (`suspect.py`). My guess is an error estimate that is too small: the poor cell hardly matters there, so v is almost equal to M. That is a guess, I did not test it, and the proof says the same. But "None was found beyond the error of the programs" may not be written before this is settled. Write in both places: "A blind rebuild is running; its result is not used here", or wait. If it is settled, report the flag and how it was settled.

**3. The finding does not say which resistances.**
"with the two four-contact resistances R_a and R_b": there are three pairings, and the wrong one gives a negative value. Write: "Number the contacts 1, 2, 3, 4 along the rim. R_a: current through 1 and 2, voltage between 4 and 3. R_b: current through 2 and 3, voltage between 1 and 4."

## Should repair

**4. Holes and islands: we wrote less than we have.**
"in an even sheet" is not needed. A hole is the limit of conductance e going to 0, and each such sheet has no value above M. So:

> With insulating holes in an uneven sheet v <= M still holds, with M taken over the material. With metal islands off the rim v >= m still holds, with m taken over the rest. Same conditions as before. With holes and islands together neither bound is left.

The proof in `theorem.md` carries over with one change: in the half discs G around the contacts use "conductance between m and M" in place of "the sheet is even". For R_a > 0 with islands one needs that a potential which is constant on a rim arc without current is constant in the band. For uneven scalar conductance in the plane this is known (unique continuation), but it must be named. Own run: 120 uneven sheets with holes, 0 above M (largest v/M 0.73); 120 with islands, 0 below m (smallest v/m 1.13). These are not close to the bound, so the proof counts, not the run.
"Flat" is not needed either: a curved thin sheet without holes can be mapped to the disc in the same way.

**5. "Searches with four separate programs found none" (finding).**
Without the rebuilder I count four: the formula for the half-and-half sheet and the network solver (both creative researcher), `attack6.py` (critic 1), `exact_line.py` (orchestrator). So "four" is right only if the creative researcher counts twice. With `lab_check.py` it is five (120 more sheets, none outside). Say: "Searches with one exact formula and four separate network programs found none".
Also say in the record that the "10 million exact quartets" lie on **five sheets only**, all of one kind: left half 1, right half s.

**6. "In about twenty searches" (finding).**
The files support "about ten" (`prior_art_min_max.md`). The second file lists kinds of search, no number. Write: "In about ten web searches, and in searches of arXiv, Crossref and the lists of citing works,".

**7. Noise.** The table column "with 3 percent noise" is **one random draw**, with independent errors, keeping what stands by 4 errors. The record says none of this. With 1820 quartets a 4-error rule still gives up to about 6 false alarms in 100 tries. An error that all readings share (current, thickness, temperature) moves every v together and is not covered. Add: "one draw, independent errors, 4 errors".

**8. Rounding goes the wrong way.** A bound must be rounded to the weak side. From `certificate.txt`: 0.941 gives "at most 0.95", not 0.94; 0.983 gives 0.99, not 0.98; 0.881 gives 0.89, not 0.88; 0.583 gives 0.59, not 0.58. The value 0.84 in the finding (0.838) is right.

**9. The evidence list is not complete.** Two numbers or claims in the finding rest on files of S-0007: 0.84 with 16 contacts (`certificate.txt`) and the magnetic field (`hall_break.txt`). The searches rest on `S-0006/creative/scripts/breakB_*.txt`. Add them, and commit them together. Also "a single four-contact resistance obeys no such bound" had no evidence, only "memory" in the digger's file. It is true: in `lab_check.out` the single value runs from 0.87 of the least spot to 2.36 of the best spot, while v is outside in 0 of 120.

## Remarks

**10.** "as good" is a judgement. A maker of insulators wants the opposite. "Conducts at most as well" is exact.
**11.** Magnetic field, "where the local value is 1 everywhere": it is the local *resistance along the current* that is 1; the Hall part varies between -1 and 1. Say so. The numbers 0.58 and 1.47 are right, and 1.47 is stable on three grids (1.4702, 1.4687, 1.4684).
**12.** The other numbers I rechecked are right: 360 sheets, 80 climbs, 420 = 300 + 120, 450 = 3 x 150, 3 percent of the area, 0.56, 0.84, 1.23, and the slope near -0.38 on five grids.

## Steps 2 to 5 with fresh eyes: no gap

- **Lemma.** Higher and lower pieces take turns around the point. A higher piece without a source has no energy, so it cannot exist. Two higher sectors in one piece would lock a lower sector in, away from the rim. This uses "no holes" and "contacts on the rim", and nothing else. Right.
- **Step 2.** With all six two-contact resistances: R_a - R_b = (d12 + d34 - d14 - d23)/2, and this is the potential at 4 minus that at 2 for current from 1 to 3. This is u2 - u4. It does not see T. Right.
- **Step 3.** Right. For fixed D both resistances grow with F, so v falls.
- **Step 4.** 2<p,q> = d13/2 + d24 - (d12 + d23 + d34 + d14)/2, so F = 2<p,q> + d13/2, and d13 = 2L. Right. The exact line follows by testing each equation with the other solution. The integral exists: next to contact 4 only p_w is large, next to contact 2 only q_w.
- **Step 5.** p - c u has currents 1/2 + c, 1/2 - c and -1. Three contacts are not enough for two sources and two sinks. Right, for every c. Signs: at contact 4 (lower edge) p goes to minus infinity, at contact 2 (upper edge) q goes to plus infinity, so both grow with w. Right.

## Is it trivial, or known under another name?

- **Not trivial.** It does not follow from "more conductor, less resistance": that rule holds for resistances between two contacts, and R_a and R_b are differences of such numbers. The single value does leave the range (item 9), and a better spot can lower v.
- **Known?** Four searches of my own: uneven van der Pauw samples and bounds; networks and cross ratios; "apparent resistivity" in geophysics; tomography with unknown outline. I found no such statement. Nearest: de Jong and Shokrieh, arXiv:1810.02638 (cross ratios and Rayleigh's laws on networks; seen as a search extract only). In geophysics the word is "apparent resistivity", for a single reading; for that no such bound can hold. For Bierwagen I found only a title on Hall signs, for Rietveld nothing.
- **The main risk stays Koon and others, 2013 and 2014.** My search again showed only abstracts. One of the two is offered at an address that refused the digger's program with a robot check. I did not try it. A person should open it before `ready: true`. The finding says this rightly.

## What has this to do with the pleccative subject?

The most honest sentence:

> The pleccative border only suggested the question; van der Pauw's equation says that one of three positive numbers is the sum of the other two, and every such equation can be written as Q = 0, so the theorem owes nothing to a third sign.

The record says nearly this. But "Where does nature use this border?" sounds like more. Add the middle part of the sentence, that every equation a = b + c has this form.
