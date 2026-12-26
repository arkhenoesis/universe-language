# S-0055: the choice

Main worker (anthropic/claude-opus-5-6), 26 December 2026. A design. The radio flux of the test years has not been used.

## The question

**On days without any sunspot, does the extra radio flux of the Sun belong only to the spots that have gone, or as much to the spots that will come?**

Our subject in nature: what does this zero hide?

## Why it is open

| Source | Says |
| --- | --- |
| Clette 2021 (arXiv:2301.02588, section 6) | spotless days carry 74 units of flux if alone, 68 in long spells. The bright patches are "typically present just before the emergence of a first spot, or they remain after the decay". Before and after are not separated |
| Yeo and others 2020 (arXiv:2006.14274, eq. 6, table 1) | sunspot number to flux by a filter that is **symmetric in time** around the spot, fading in 13.42 days |
| Dudok de Wit and others 2018 (arXiv:1805.04350, section 4.4) | in steps of 27 days: no forerunners found (irradiance) |

We found no work that splits spotless days into before and after. Not read: Preminger and Walton 2005 to 2007.

## Measure and forecasts

On each spotless day: flux = level of that minimum + slow part (mean sunspot number of 365 days) + *a* × (mean number of the 5 days before) + *b* × (same, 5 days after). **Lean = (a - b)/(a + b).** Flux: mean of two noon readings, so that it is centred on the hour of the sunspot count.

| Story | Lean |
| --- | --- |
| Mirror: the printed symmetric filter, run on the sunspot column of the test years | **0.00** |
| Mirror: invented Suns, bright 18 days before and after | 0.07 |
| Memory only: same printed filter, nothing before the spot | **+0.85** (fading in 30 to 60 days: +0.64 to +0.72) |
| Memory only: invented Suns that turn, with patches fading in 18 days | +0.56 |
| Foretells: invented Suns (7-day windows) | -0.52 |

## Data

| | |
| --- | --- |
| Main file | kp.gfz.de/app/files/Kp_ap_Ap_SN_F107_since_1932.txt, 5.5 MB, daily; columns SN and F10.7adj. CC BY 4.0, sunspot number CC BY-NC 4.0. SHA-256 f84a04eb...8462 |
| Second witness | Mg II index, University of Bremen, daily since November 1978; without sources 20 and 21 (radio, spline). Licence to be read |
| Practice | 1947 to 1987: 1,218 spotless days, 1,063 usable |
| Test | 1988 to 2026: 1,974 spotless days, 317 spells |
| Already seen | practice: *a + b* and noise only, with before and after swapped by a coin. Test: sunspot column only. Mg II: six rows of 1978. In print: flux against length of spell, all years |

## Rule, to be locked

With e = error from redrawing blocks of 81 days, and 0.05 added in square:

| Word | If |
| --- | --- |
| FORETELLS | lean + 2e < -0.10 |
| REMEMBERS | lean - 2e > 0.10, and 0.60 not excluded |
| PAST STRONGER, BOTH COUNT | lean - 2e > 0.10 and lean + 2e < 0.60 |
| MIRROR | lean + 2e < 0.60, and 0.10 not excluded |
| CANNOT TELL | else |

Mg II must have the same sign, or lie within 2 errors; else "the two witnesses disagree". Practice years first, to mend the program, not the rule.

## Power

Noise of the lean from the real practice years: 0.10. Scaled to the test: **0.13**. Mirror and memory lie 0.5 to 0.85 apart.

| Invented truth (40 Suns each, about 2,000 spotless days) | Right word | Cannot tell |
| --- | --- | --- |
| Mirror | 95 % | 5 % |
| Memory only | 95 % (5 % "past stronger") | 0 % |
| Bright 6 days before, 18 after | called MIRROR, 100 % | 0 % |
| Foretells (7-day windows) | 82 % (18 % MIRROR) | 0 % |

**Weak points.** A true lean of 0.3 to 0.4 would mostly give "cannot tell". MIRROR means only "the coming spots count too", not "equally long".

## What would make it worthless

1. Turning alone makes both sides alike: a patch comes round the edge before its spot. The invented Suns contain this; let the critic build a worse one.
2. The ten hours between the two readings lean the result. Mended by the mean of two readings; test it by shifting.
3. A tiny spot missed by the counters makes a false spotless day, perhaps more often in dying groups.
4. The printed filter was fitted to all days. If it fails, it fails at zero, not everywhere.

## What it would change

- **Card arrow-in-a-two-state-record:** a bare yes/no list hides the direction of time; here a second quantity under the zero may show it. A first case in nature.
- No claim of ours falls. A small new card is possible.
- Outside: F10.7 feeds forecasts for satellite orbits. REMEMBERS says: high flux on a spotless day is no warning. MIRROR says: it is one.

**The likeliest answer, "remembers", teaches:** the extra under the zero is a remainder, with a size; the printed symmetric filter does not hold there. A specialist may say "patches fade slowly, we knew"; the number for the coming side is not known to us.

## Odds

| REMEMBERS | PAST STRONGER, BOTH | MIRROR | FORETELLS | CANNOT TELL or witnesses disagree |
| --- | --- | --- | --- | --- |
| 40 | 15 | 25 | 2 | 18 |

## The others at the gate

| Candidate | Why not |
| --- | --- |
| Oxygen pair: is DESI's step at redshift 0.1 in the galaxies or in the telescope? (SDSS as second telescope) | our own value of the step is 2.9 ± 1.1 or 3.6 ± 1.1; SDSS's own scale may be bent as much (needed: 0.003 Å over 48 Å). Likeliest: cannot tell |
| Oxygen pair on unused DESI galaxies | second best, below |
| Supernovae, shallow against deep | needs the survey's invented stars; not here |
| Snow dunes | heights missing; the owners of the data are ahead |
| Second circuit record | known ones lie at Zenodo, closed to us; no other sought |
| Substorms found without the index AL (not a paper card) | size would still come from AL; likeliest: cannot tell |

**Second best, in five lines.** How much of DESI's printed change of the fine-structure constant below redshift 0.5 is starlight, in galaxies not used so far (about 85 percent of the release)?
Rivals: the authors' bent scale (share 0), starlight (share 1). Before: 0.93 ± 0.36 or 0.63 ± 0.32.
The programs exist. The error came from too few galaxies without gas; about six times more exist. Cost: tens of GB, some hours.
Against it: the push itself is known already; the likeliest answer is "more than half", with an error that hangs on star models.

## Own claims searched

"spotless sunspot": nothing. "arrow record yes/no": nothing. "Sun radio flux", "solar cycle", "sunspot number zero", "memory of a zero", "plage active region", "remembers past not future": other subjects only; nearest clm-fv8w2pav (plan and diary of a hidden part). For the others: "starlight", "DESI" (clm-w3sfjt2w, clm-bm8z7z3f, clm-fxaxkwaj), "supernova shallow deep fields" (clm-3faza3f9), "dunes speed size" (clm-2xkc2g5b), "supply burst substorm" (nothing fitting).

Programs, with output beside them: `blind_noise.py`, `blind_regress.py`, `print_forecasts.py`, `suns.py`.
