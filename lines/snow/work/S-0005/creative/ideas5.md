# Questions to nature, S-0005

25 December 2026. Rule for this search: only data that are already measured and public; no result file, table or plot was opened. Read were descriptions, methods, file lists, the tables that set up the experiments, and the authors' program text without its stored output.

**Verdict.** One question passes the gate of [STRATEGY.md](../../STRATEGY.md) (question 1). One passes only narrowly (question 2). I found no third one. The list of what failed is at the end.

## 1. Three equal goals: does an animal sort them out in pairs?

**Question.** A locust sees three equal posts, one in the middle and one on each side. How often does it reach the **middle** one?

**Why this is our subject.** Three equal pulls in three directions are a balanced crowd. If only one goal can win, the way of grouping decides, as in the zip:
| Rule | Share of the middle |
| --- | --- |
| zip's sum, neighbours cancel first: middle and one side cancel, the other side wins | 0 |
| go to the post nearest to a random first heading (sectors of 35 out of 360 degrees) | 0.10 |
| no grouping, all equal; also the zip's sum with random pairs | 0.33 |
| halving: drop one outer post first, then choose fairly between the last two | 0.50 |
| go to the mean direction and stay there | 1 |

The authors say in words that animals halve: one outer post is dropped, then one of the last two. The number 0.50 is **my** reading of that, with a fair second choice. A later theory paper (arXiv:2307.05837) says that the middle is reached in a different way and needs noise. So the authors' model must be simulated before a plan is locked.

**Data.** Sridhar and others, "The geometry of decision-making in individuals and collectives", PNAS 2021.
- Address: doi 10.5281/zenodo.5599711 (one file, 511.6 MB, version v0.1), same as github.com/vivekhsridhar/GODM, tree 99a84204.
- Licence: "Other (Open)" at Zenodo; no licence file in the repository. So we may analyse, but should not copy the data into ours.
- Files: 157 for locusts (823 MB), 60 for flies (681 MB), one `results.csv` per animal. According to the program text its columns are x, y, z, event, time, stimulus number (for flies also a direction).
- Set-up tables: 99 locusts with three posts. Each has 3 sets with three posts and 2 sets with two posts; 297 sets with three posts in all. In the rows I printed, the posts stand 3 units away and 35 degrees apart, turned differently from set to set.
- 30 flies with three posts, 90 sets, 5 units away, with several angles. One of them is 120 degrees: three goals **all around**, the exact balanced case.

**Number and error.** Main number: share of the middle among the **first** arrivals of each set, locusts, animals as the unit. Scatter from invented data: 0.027 to 0.044, depending on how many sets end with an arrival (all or 60 percent) and how alike the choices of one animal are.
Distance between 0.33 and 0.50: **0.167, or 3.8 to 6 errors**. Between 0.10 and 0.33: 5 errors or more. Flies are a weak second test, with at most 90 first choices.

**What can imitate an answer.**
- *Going straight.* If an animal is put back to the start but keeps its heading, it tends to repeat its last goal. Use first arrivals, and test later ones apart.
- *Heading at the start of a set.* The recorded track shows it. Compare animals that start towards the posts with the others.
- *Walking straight ahead* lifts the middle for any rule. The sets with two posts help: with a mean heading, how often does an animal walk between them?
- *Sides.* Left and right must be equal, in both kinds of sets. If not, stop.
- *Definition of an arrival.* The authors use nearer than 1 unit for locusts. At 3 units and 35 degrees two posts are 1.8 apart, so the circles of radius 1 overlap a little. Fix a smaller circle before opening.
- *Dropping tracks.* The authors sort tracks by length. We keep all.

**Second test, harder to fool.** Among tracks that clearly lean to one side at half way, how many end in the middle? Halving says about half. "All equal from the start" does not say this by itself, so a simulated rival is needed.

**Already known.** Tracks fork; the first fork and the second fork are printed. **Did the authors answer it?** According to our reading of the main text no share per post is given, and no test against 1/3 or 1/2. Not seen: their supplement. The printed density maps may show the answer to the eye. A comment line in their program counts track points per post, and the stored output of that notebook may show the result. **Do not open those outputs.**

**Strongest reason against.** The result says how locusts choose, not how the world is built. And if the share is 0.42, nobody wins.
**From "no".** If the middle gets 1/3, forks do not mean pairwise elimination, and the authors' picture in words needs repair. If it gets 0, the zip's rule has a first real example.

**Gate.** Real data: yes. Serious rival: yes, four. Answer unknown to us: yes. Somebody outside would care: students of animal choice, yes. Days: yes.

## 2. Three signs that cancel together: how often is one of them alone?

**Question.** In a real machine whose rule says "red, green and blue vanish together", how often does one colour appear without its partners?

**Why this is our subject.** In the colour code, one fault in the inside lights three alarms, one of each colour. A fault in reading lights the same alarm twice. So inside, the numbers of red, green and blue alarms have the same parity: this is "three cancel together" and "equal ones cancel in pairs". A **lone** alarm inside then needs a partner that is not seen: a level outside the two used ones (leakage), or a fault far away.

**Data.** Google Quantum AI, "Scaling and logic in the color code on a superconducting quantum processor" (arXiv:2412.14256).
- Address: doi 10.5281/zenodo.14238944, version 1.0.0. Licence CC BY 4.0.
- One file: `google_superdense_color_code_d3_d5.zip`, 738.5 MB, MD5 a17f410331ddddcf8b786cd9da2e456d, with a README inside (not read). Our script gets "403" from Zenodo, so the file must be fetched in a browser by a person or in another allowed way.
- From the paper: 19 data qubits and 9 tiles at distance 5; averages over 50,000 runs; up to 29 cycles.

**Number and error.** Chance per cycle of a lone alarm on a tile that touches no corner, corrected for chance meetings of several faults. If about 1.25 million places in time can be used per tile and about one in ten has quiet neighbours, the error is near 1e-4 for a chance of 1e-3. These numbers are my estimate, not from the file.

**Rival.** All faults are of the ordinary kind (bit and phase flips of single gates). Then the chance is **zero** on such tiles. Lone alarms of 1e-3 would stand about 10 errors away from it.

**What can imitate an answer.** Partners outside the window that one looks at; several faults at once; rates that drift; first and last cycles; and alarms that repeat on the same tile. The zero of the rival must first be shown with an exact simulation of the published circuit. If one ordinary gate fault can light one inner alarm alone, the question falls.

**Already known.** That leakage exists and is fought in this machine is in the paper. Methods to estimate such rates exist (arXiv:2504.20212, arXiv:2512.10814), also for alarms that stand alone, on surface and repetition codes. **Did the authors answer it?** In the text we read, no analysis of triples, of colour parity or of lone alarms. We found no such analysis of this data set, in three searches.

**Strongest reason against.** People built this rule into the machine, so it is a test of a device and not of nature. And most experts would bet on "more than zero". Open are only the size and the pattern.
**From "no".** If the chance is zero within 1e-4, the three-sign rule holds better than expected, and leakage must hide in another way.

**Gate.** Real data: yes. Rival: yes. Answer unknown: only its size. Somebody cares: yes. Days: probably, if the file can be fetched. **Narrow pass, second choice.**

## What did not pass

| Candidate | Why not |
| --- | --- |
| Pairs of light on two camps (arXiv:1709.00083) | the authors print the matrices, without errors on the entries; the sum rule is expected by everybody |
| Closed triangle of three pair pumps | only proposed in arXiv:2203.09247; no measurement found |
| Rings of three vibrating modes (arXiv:2110.14710) | the ring with pair links that we saw described is balanced; the authors explain rings with squeezing themselves |
| Three-path tests of light (arXiv:1508.03253) | no public raw data found; lost contrast looks the same as a larger family of phases, so the rival cannot lose |
| Baboons with leaders in different directions (Movebank, doi 10.5441/001/1.kn0816jn, CC0) | the authors already give following against number and agreement of the leaders |
| Three strains of bacteria that all kill each other | only experiments with two strains found |
| Three species: loud or silent zero in jumping genes | the bird and mammal papers test equal shares themselves |
| Three lights that cancel | the site with single-observer data did not answer; failures of the mixing law are already studied |
| People choosing among three with recorded single pieces of evidence | only data sets with two choices found |
| Three equal options, strong or weak (osf.io/8jumk) | the main answer is published |

## Recommendation

Take question 1. First step, on invented data only: write the authors' rule, the four rivals and a "straight walker" as programs, and see whether the share of the middle and the second test tell them apart with 99 animals. Critic 1 should then attack above all the starting heading. If the straight walker can produce every share between 0.33 and 0.50, drop the question before the data are opened.
