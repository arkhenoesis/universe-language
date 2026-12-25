# Three equal goals: what is in print (item G)

25 December 2026. For question 1 of `../creative/ideas5.md`. **Open part.** Reading marks: [full], [part], [abstract], [second-hand].

## 1. Is the measured share already in print?

**Answered, where:** twice.
1. By the authors, in their own supplement: SI Appendix of Sridhar et al., section 1.4.1 "Neural noise" (page 4 of 41), one sentence. It covers flies and locusts.
2. By others who used the same open tracks: Strickland and Bernoff, "A weighted model of perception and decision-making between targets of finite size", arXiv:2608.27670 (August 2026), Results, the paragraph that begins "In tuning our model". The caption of the figure with the walkers says more about it.

**Until the plan is locked, do not open:** that SI section, the text of arXiv:2608.27670 from "Results" on, SI figures S11 and S12, main figure 1H, and the notebook outputs. Search engines also print the content. The numbers are in `SEALED_do_not_open_before_lock.md`.

I have seen the numbers. So I must not choose cuts or thresholds for the plan. What follows is only method and theory.

**Not in print, as far as I read:** an error bar; the number of tracks behind the share; which tracks and which angles were pooled; a count per animal; a count of first arrivals only; any use of the start heading; a separate share for each angle.

## 2. The experiment as described

Sources: PNAS 118 (50) e2102157118 [full text without the reference list]; SI Appendix, bioRxiv version of 25 October 2021 [part: model, flies, locusts, tables, captions; figures not looked at]; the plan databases `*Projects*.db` and `*Experiments*.db` [read by program; they hold post positions and dates, no tracks]; notebooks as program text only, outputs removed before reading.

| | Locusts, three posts | Flies, three posts |
| --- | --- | --- |
| Animals | 99 tested (50 + 49 in two databases); 87 used | 30 tested |
| Distance start to each post | 3 m | 5 m |
| Angle between neighbours | **35 degrees only** | **30, 40 or 120 degrees**, one block each |
| Post width | 0.2 m | 1 m |
| Session | 48 min: 3 blocks of 12 min, before and after 6 min with **two** posts 35 degrees apart | 15 min: 5 blocks of 3 min, first and last with one post |
| Movement | walks freely on a moving ball | tethered, constant speed 0.2 m/s assumed |
| Tracks used | 29 percent | 74 percent |

- **So 120 degrees exists only for flies.** ideas5.md should not expect it for locusts. The text says "three different angular conditions" for flies and that locusts were treated "identically"; the databases show one angle for locusts.
- **Start.** Position is set back to the origin when the animal reaches a post, or after an equal way in any other direction. One such run is an "event". The layout stays the same within a block and is turned as a whole between blocks.
- **Start heading.** The text says that the position is reset. It says nothing about heading. If heading is kept, the next run starts facing the post that was just reached. Then runs in one block are not independent. This is my inference; the tracks can show it. The first run of each block is the clean one.
- **Light.** Black posts, no shading, white surroundings. Locust screen: 360 degrees around, 74.9 degrees high. I found no brightness value.
- **What counts as arrival.** The text: "reached a cylinder"; no radius. The notebooks: a run is kept if it comes nearer than **1.0 m** (locust) or **0.8 m** (fly) to any post. With 35 degrees and 3 m, neighbours are 1.80 m apart. So a locust midway between two posts, 0.90 m from both, already counts. The label "which post" is just the nearest one at each track point.
- **Counting.** The only line in the locust notebook that counts posts is commented out, and it counts track **points**, not runs. How the printed share was counted is not said.
- **Exclusions.** Flies: stopped flying more than five times, glue faults, did not follow the single post. Both: runs that approached no post. Locusts also: filter criteria that are not listed; 122 of 156 used over both experiments. About 30 percent of the animals went straight to a post (main text). The main density maps leave these out.
- **Mirroring.** The three-post tracks are mirrored left to right before plotting, because "some asymmetry" was seen. Left and right must be taken from the raw tracks.

**Licence.** GitHub `vivekhsridhar/GODM` (commit 99a84204, last push October 2021): **no licence file, licence field empty.** The readme only asks for citation. DataCite for the Zenodo copy (10.5281/zenodo.5599711, v0.1) says "Open Access" and names no licence. The article is CC BY. So: analyse and cite, but do not copy tracks into our repository.

## 3. The authors' rule

60 switches ("spins"), 20 for each goal, each on (1) or off (0).
- Energy: H = -(k/N) * sum over i≠j of J_ij s_i s_j, with J_ij = cos(pi (|angle_ij|/pi)^nu). k goals, N switches.
- Switches flip by the Metropolis rule at noise T.
- Step = v0/N * sum of the unit vectors to the goals of all switches that are on. The rule has **no heading** of its own.
- Table S1: N = 60, nu = 0.5, T = 0.2, direction noise 0.02. Only for lopsided layouts: an "overlap" cut with width 0.25.
- Three goals in the simulation: distance 5, 40 degrees apart, start at (0, 0), 500 runs. This is the fly layout.
- The published program differs a little: nu = 0.54, no factor k, T = 0.1 times 0.5, one flip trial per step, arrival at 0.1 m.

**What they say it gives for the middle.** No number for the three-goal runs. Main text: first one outer goal is dropped, then one of the other two. SI: above the critical noise the middle is strongly favoured; below it the goals are visited "with a similar frequency".

**What it really gives: no fixed number.** I wrote the rule anew (`scripts/middle_share_model.c`, not their code) and ran it. Share of the middle goal, standard error 0.01 to 0.03:

| Flip trials per step | 40 degrees, 5 m | 35 degrees, 3 m | 120 degrees |
| --- | --- | --- | --- |
| 1 (as in the published program) | 0.35 to 0.45 | 0.62 to 0.68 | 0.31 to 0.34 |
| 10 | 0.25 to 0.30 | 0.25 to 0.32 | 0.32 to 0.37 |
| 60 | 0.25 to 0.38 | 0.27 to 0.39 | 0.29 to 0.31 |

This is for nu = 0.5 (one row also 0.54) and three readings of the noise unit. With nu = 1 and one flip: 0.50 and 0.92. With high noise: 0.98 to 1.00. **So the model can give every share from about 1/4 to 1.** The middle share alone cannot confirm or refute it. At 120 degrees it must be 1/3 by symmetry for every rule without memory; a different value there shows bias, heading or carry-over.

## 4. Rival rules in print

| Rule | Middle share at 35 to 40 degrees | Source |
| --- | --- | --- |
| Average of the three directions, no feedback | 1 | main text, "left and right cancel"; group model, SI 2.1 and fig. S19 [part] |
| Drawing a direction from the summed "view" of the goals (Collignon et al. 2016) | from 1/3 (sharp view) to 1 (blurred view) | named in the main text [second-hand]; the range is mine |
| Smooth theory without noise, nu = 1 | a run reaches the middle only after endlessly many forks; the paper adds that noise makes it possible | Gorbonos, Gov, Couzin, PRX Life 2, 013008 (2024), arXiv:2307.05837 [part] |
| The same, nu below about 0.55 | three forks only; no share given | same |
| Two clean halvings | 1/2 | Strickland and Bernoff, as "1:2:1" [part] |
| Goals with real width, little noise | nearly all to all | same: the paths fold back to the middle |
| Follower behind three moving fish, no overlap cut | "predominantly" the middle, no number; with the cut it changes between all three | Oscar et al., Phys. Biol. 20, 045002 (2023), arXiv:2302.03374 [part, by a reading tool] |

Two plain rules that I did not find in print for this task (simple geometry, mine):
- Choose at once, all equal: 1/3.
- Turn to the post nearest to a random start heading: neighbour angle divided by 360, so **0.10** at 35 degrees, 0.11 at 40, 1/3 at 120. A straight blind walk hits each post equally (1/3), but it hits any post in only 3 to 30 percent of the runs, depending on the arrival radius (`scripts/straight_walk_null.txt`).

I found no Bayesian model for three equal goals, no formal reply to the paper, and no experiment on people with this layout (four searches). That is weak evidence.

## 5. What this means for the plan

- The bare question "0, 1/3 or 1/2" has been answered in print, and the main model does not predict one of the three.
- What could still teach something: first run of each block only; share against **start heading**; share against arrival radius; flies at 30 and 40 against 120 degrees, with the 120 case as control.
- Heading and carry-over are the serious rivals. The plan must fix the arrival radius before looking. 1.0 m is too wide for locusts.
