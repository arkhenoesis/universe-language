# Four things pair in three ways, S-0006

25 December 2026. Start: my curvature idea ([ideas3.md](../../S-0003/creative/ideas3.md), idea 1). Four things 1, 2, 3, 4 have three pairings: 12|34, 13|24, 14|23. Where distances are tree-like, two pairings tie and the third wins. Programs with fixed seeds and their output are in `scripts/`. All data in them are invented. No result file was opened. Nobody has attacked this yet.

**Verdict.** Idea 1 passes the gate as mathematics; its open data are only a demonstration. Idea 2 passes narrowly, with real votes. Ideas 3 and 4 do not pass as questions, but 3 explains the tie.

**One thing first.** "Two tie" alone proves nothing. In my own view the usual trap is that in a noisy cloud with many dimensions all three pairings nearly tie, and that looks like a tree with a very short middle. So always give two numbers: the gap of the tie **and** the lead of the winner. Biology does this already (delta plots, from memory).

## 1. The scale at which three pairings just cancel: a number for flat, holed and tree-like

**Question.** Put four contacts on the rim of a conducting sheet. What does the sheet inside do to the three pairings?

**The number.** Let d be the resistance between two contacts, and S1, S2, S3 the three sums (d12 + d34, and so on), the largest first. Find L with
exp(L S1) = exp(L S2) + exp(L S3).
This is the zip's border of balance, Q = 0, for the three weights. At L the largest is just held by the other two.
- Tree: the two largest tie, so L is infinite.
- Even flat sheet, any outline, contacts on the rim: L = pi/2 divided by the sheet resistance, **the same for all quartets**. This is van der Pauw's law of 1958 in other words, and also Ptolemy's theorem for four points on a circle. Known.
- In strongly curved space the same equation gives half the curvature scale. The mathematics is known (Ptolemy inequality; Foertsch and Schroeder, arXiv:math/0605418).

**What I found.** L in units of the even sheet, 16 contacts on the rim of a square:
| Sheet | Least | Median | Most |
| --- | --- | --- | --- |
| even | 1.000 | 1.000 | 1.001 |
| insulating disc in the middle | 0.56 | 0.64 | 0.81 |
| metal disc in the middle | 1.25 | 1.77 | 2.44 |
| random, every link up to 20 times better or worse | 0.96 | 0.99 | 1.07 |

A hole moves **every** quartet away from the tree, a metal island moves **every** quartet towards it. Trying to break this: 160 sheets with one to four tilted ellipses of random size, conductance a millionth, 0.2, 5 or a million. No quartet was on the wrong side by more than 0.001.

**Statement A (with proof).** In an even sheet, raise the conductivity a little at any one inner point. Then L rises for every quartet on the rim.
Proof. Map the sheet to the unit disc and the point to the centre. The change of d12 is then minus a constant times |12|^2, with |12| the straight chord. Put U = |12||34|, V = |23||41|, P = |13||24| = U + V. The slope of L has the sign of
P(|13|^2 + |24|^2) - U(|12|^2 + |34|^2) - V(|23|^2 + |41|^2) = 4 U V sin(A) sin(B) > 0,
where A and B are the angles of the four-sided figure at corners 1 and 2. The last step uses |13|^2 + |24|^2 - |12|^2 - |34|^2 = 2 times the dot product of the sides 23 and 14, and the same with the other pair of sides. Checked on 200,000 random quartets, largest error 4e-14.

**Conjecture B.** Start from an even sheet and make any parts worse, by any amount: no L rises. Make them better: no L falls.

**What is false.** "More conductance somewhere always raises L" is **not** true between two uneven networks. In small flat networks (9 to 25 points) one better link lowered L in 13 to 24 percent of the cases, by at most 1.7 percent. So B, if true, needs the even start.

**Rival and earlier work.** For one hole the inequality is known: exp(-pi x) + exp(-pi y) <= 1 (Szymanski and others, arXiv:1301.1625, there without proof; a later paper in Comput. Methods Funct. Theory, doi 10.1007/s40315-021-00409-1, aims at a proof). Koon's work on van der Pauw samples says that places with negative weight can be reduced or removed by averaging; that is close to Statement A. I saw only abstracts and search extracts. We found no statement for metal islands or several inclusions in two searches.
**What the third sign does.** Little: the three pairings are three positive numbers and one equation. The gain is one scale from "hole" over "flat" to "tree".
**Data.** Open 2D impedance tomography archive (arXiv:1704.01178, doi 10.5281/zenodo.1203914, about 24 MB). 16 electrodes on a round tank, 79 current pairs, plastic and metal objects, and a "homogeneous" case. Licence: free for science with citation; a catalogue says CC BY 4.0. Four-contact values can be formed from its adjacent pairs. The electrodes are wide (2.5 cm; if the tank is 28 cm across, nearly half of the rim), and no noise is stated, so I cannot give the error. Effect for a large disc: 20 to 80 percent.
**Against.** Ordinary physics fixes the answer in the tank. So the data can only show that the sign works without computing a picture.
**Test.** One sheet that breaks B. Best tries: metal touching the rim between contacts, thin long inclusions, quartets very close together.
**If no.** The place where B breaks tells how far "hole" and "island" are opposites.
**Gate.** Proof: yes. Rival: yes, one bad sheet. Unknown: B is, to us. Somebody cares: people who measure films, yes. Days: yes. **Passes.**

## 2. Four judges: which of the two losing pairings loses more?

**Question.** Four people vote yes or no. Turning every vote around changes nothing. When they split two against two, there are exactly three ways. The strongest one is the camp line. How do the other two compare?

**What the third sign does here.** All six rates of "these two disagree" fix only the **differences** of the three counts. Adding one case to each of the three splits, taking one from each of the four "three against one" patterns and adding one unanimous case changes no rate. So a balanced crowd of three splits is invisible to every pair and shows up only when four are looked at together (rank 7 of 8, checked). This is a loud zero of three signs that cancel together.

**Four worlds** (voters 1, 2, 3, 4 from left to right; 900 invented votes; "clear" means more than two errors in one single quartet):
| World | 13 against 24 | 14 against 23 | Clear |
| --- | --- | --- | --- |
| two camps, lone changes of mind (tree) | 20 | 20 | 5 percent false alarms |
| one line, unsure near the cut | 20 | 8 | 66 percent, first larger |
| the same line, in 10 percent of the votes the ends join against the middle | 20 | 66 | 100 percent, second larger |
| a second issue | 73 | 9 | 100 percent, first larger |

So: tie = tree with noise; the pairing that crosses larger = one line or a second issue; the outer pair together = ends against the middle. This is the known test for mixed ancestry in genetics (two unlikely trees must be equally frequent), taken to votes. We found no such count for votes in three searches.

**Data.** Supreme Court Database, scdb.la.psu.edu, 2025 Release 01, terms 1946 to 2024, one row per justice and case; the listed CSV files have 0.7 to 2 MB. Licence: none seen on the page; ask or read the terms first. Also voteview.com, file HSall_votes.csv, 703 MB, for Congress; licence not seen.
**Number and error.** (n13|24 - n14|23) / (sum), summed over quartets inside one period with the same nine judges. The order of the judges must come from one half of the cases and the test from the other half. With 900 cases one quartet has about 28 to 86 losing splits in my worlds, so its error is 0.1 to 0.2. The worlds give 0, +0.45, -0.54 and +0.78. The 126 quartets share cases, so cases must be resampled as a whole.
**Already known.** Trees fit the court better than a plane (Giansiracusa 2021; no quartets counted in the part we read). A model with pairs only describes 895 cases well (Lee, Broedersz and Bialek, arXiv:1306.5004). "Ends against the middle" exists as a model and was used on this court (Duck-Mayr and Montgomery 2023; newer models too). **So the third world is partly answered**, by model fits, not by a count.
**What imitates.** A changing order over the years; cases with a missing judge; cases chosen by the court; votes that follow each other.
**Against.** People, not physics. And plain counts say it all; "sign" is only a name.
**If no** (a clean tie): the court would be two camps with noise, and the left-right line inside the camps would be an illusion for these splits.
**Gate.** Data: yes. Rival: yes, three. Unknown: only in part. Somebody cares: yes. Days: yes. **Narrow pass.**

## 3. Why two pairings tie: whoever must meet can swap partners

**Statement.** Take any network of conductances with contacts 1 to 4. Let c12 be the coupling between 1 and 2 when all contacts are held fixed. Compare the three products c12 c34, c13 c24, c14 c23. Each splits into two parts:
product = (pairs of paths that miss each other) + h, and **h is the same number for all three**.
Reason: where two paths meet, they can swap partners. A meeting pair belongs to all three pairings alike. So h is a balanced crowd of three signs that cancel together, and from outside only the differences are seen.
- h is never larger than the smallest product.
- Tree: in two pairings the paths must always meet. Both are pure h, so they tie. The third wins by the pairs that miss each other. **This is why two tie**; no history or descent is needed, only one point that all must pass.
- Flat sheet with contacts on the rim: only the crossing pairing must meet. No tie.
- Four contacts joined directly: h = 0.

Checked with exact fractions on 300 random networks: no failure.

**The same in magnets.** For spins without a field and with friendly couplings, let P1, P2, P3 be the three products of pair correlations. Then the correlation of all four is P1 + P2 + P3 - 2h, with h between 0 and the smallest P. On a tree this gives **exactly the largest product: the winner takes all**. For a flat magnet with spins on the rim it is the sum with a minus for the crossing pair. When all spins touch all others weakly, h fades and all three add. Checked on 400 random magnets, no failure; examples in `ising_meet.txt`.

**Known.** Nearly everything: swapping paths (Fomin; Kenyon and Wilson, arXiv:math/0608422), and swapping currents in magnets (Aizenman; reviewed in arXiv:1612.02436). That paper writes the same thing with a number between 0 and 1 and shows it for critical magnets in two and three dimensions. Perhaps only the picture "tie = forced meeting" is ours.
**Weakest step.** "h at most the smallest P" for magnets: I take it from the swapping argument and the runs; read the original before use.
**Gate.** Fails: no unknown answer. **Use it as the explanation in the text of the line.**

## 4. A zero voltage can be loud or silent

**Question.** Current flows from contact 1 to 2. Between 3 and 4 the voltage is zero. Is nothing there, or do two things cancel?

**Statement (with proof).** The voltage is zero for **all** values of the resistances exactly if one single point separates {1, 2} from {3, 4}. Proof: the voltage is (weight of path pairs 13|24) minus (weight of 14|23), divided by a positive sum. No forest of paths belongs to both, so the two polynomials share no term and can be equal for all values only if both are zero. By Menger's theorem that means one separating point.
So a tree has a silent zero. A balanced bridge has a loud one: change any single resistor by 10 percent and a voltage appears (checked: 0.1 in all four cases; zero in all five links of the tree).

**In nature.** Resistors flicker by themselves. A loud zero then has **noise without signal** when a current flows, a silent zero has none beyond the ordinary heat noise. The noise at zero voltage would tell whether a hidden net has a single bottleneck: a crack, a root, a nerve, a film near the point where it falls apart.
**Rival.** Contact noise and heat noise. Balanced bridges are already used to measure flicker noise (Scofield 1987), so experts know the loud half.
**Against.** We found no public data with noise at a balanced zero (one search). It follows from circuit theory.
**Gate.** Fails today for lack of data. But anybody can build it from four resistors: the cheapest real example of the zip's loud zero.

## Where else distances are said to be tree-like

From memory, not searched now: genes and languages (standard, left out); internet delays; states of glasses; correlations in weakly linked chains; entanglement in tree-shaped states. For energy barriers the tie is **fixed by definition**: the barrier between two states is the lowest pass, and lowest passes always tie in twos. So no test is possible there. I found no question on glasses or entanglement that I could make sharp; this is a gap, not a result.

## Recommendation

Idea 1, Conjecture B: short, new to us, easy to break by machine, with half a proof. The digger should first read Koon's papers and the hole papers. Idea 3 should go into the text of the line, because it says where a third sign with "all three cancel together" comes from in an ordinary piece of wire.
