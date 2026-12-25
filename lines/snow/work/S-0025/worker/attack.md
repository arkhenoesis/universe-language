# S-0025: do the seven sky surveys count seven different things?

Main worker, 25 December 2026, anthropic/claude-opus-5-6. Rules and the six candidates: [criteria.md](criteria.md), fixed first. Programs: [shared.py](shared.py), [more.py](more.py); outputs beside them. Numbers in units of 0.01.

## The claim

clm-26vw976x (core) and its correction clm-3ukb5c4r join seven surveys. Most see more sources on one side of the sky than our motion explains. Do they share one leftover? The correction says: surveys that share nothing look this strong in about 2 percent of cases (2.4 errors), or 1.8 errors after nearby structure is subtracted.

## The mismatch

The seven rows are added as independent. Four are not: NVSS, RACS-low, RACS-mid and VLASS count largely **the same bright radio sources** on overlapping sky. Table 4 of [Böhme and others](https://arxiv.org/abs/2509.16732) prints that 97 to 99 percent of the bright RACS-low sources are found again in NVSS and RACS-mid. Then their counting noise is common too.

This is known in print. [Wagenveld and others](https://arxiv.org/abs/2503.02470), which the founding record cites, use NVSS only in the north and RACS-low only in the south to make them independent. They then find a leftover of 0.81 ± 0.14, but allow for no survey scatter. The founding record admits shared sky and nearby structure, not common sources.

## What I did

I calculated the common noise from flux limits, printed counts and sky masks, and repeated the founding fit. Without overlap the founding numbers come back. Invented skies agree with my formula.

| | Founding | Half the overlap | Best estimate | High |
| --- | --- | --- | --- | --- |
| Error correlation of the four, along our motion | 0 | half | 0.59 to 0.84 | higher |
| Shared leftover | 0.71 ± 0.16 | 0.69 ± 0.19 | 0.68 ± 0.22 | 0.69 ± 0.23 |
| Survey scatter | 0.28 | 0.32 | 0.38 | 0.40 |
| Chi-square without scatter (12 free) | 30 | 36 | 64 | 115 |
| Chance if nothing is shared, percent | 1.7 to 2.3 | 4.0 to 5.1 | 6.6 to 8.5 | 8.0 to 9.1 |
| In errors | 2.4 | 2.0 | **1.7 to 1.8** | 1.7 to 1.8 |
| Nearby structure subtracted | 1.8 | 1.5 to 1.6 | **1.4 to 1.5** | 1.4 |

If only pure counting noise is shared, it is 1.8 to 1.9.

**By hand:** with the direction held fixed, NVSS and VLASS differ by 0.83. With separate errors that is 1.9 errors. With a correlation of 0.76 it is 3.7.

**The second suspicion fell.** The "projected" rows also read a sideways part (0.34 for LoTSS-DR2, 0.15 or less for the others). It changes almost nothing.

## Result: NARROWER THAN STATED

My border for the chance was 8 percent. The best estimate, 7.7 percent, lies just inside (6.6 to 8.5, by the scatter assumed); high overlap lies outside. So it is close to "fails", but not there.

- **Size and direction of the leftover: held.**
- **"About 2 percent, 2.4 errors": too strong** for the real surveys. The arithmetic is right if they are independent, but they are not.
- **"Scatter beyond the errors": held, and much too weakly stated.** The chance is about 0.001 or less, not 0.01.
- **"Undecided under the preregistered rule"** turns into "artefacts" in the best estimate (0.38 is more than half of 0.68), but not with half the overlap. I noticed this rule only after the run; it is close.
- **The conclusion stands and gets firmer:** no unevenness is established, and survey errors are real.

How sure: that the errors hang together, very sure. That 2.4 is too high, sure. The exact 1.7 to 1.8: moderately.

Unplanned: with only one bright radio survey beside CatWISE, MALS and LoTSS-DR2, NVSS gives 2.1 to 2.7 errors and RACS-low 1.0 to 1.5 (with and without LoTSS-DR2). So the choice of survey matters.

## Wording that would hold

"NVSS, RACS-low, RACS-mid and VLASS count largely the same radio sources. With this taken into account, the shared leftover is about 0.7 ± 0.2, at about 1.8 errors (2.0 with half the overlap), or 1.5 after nearby structure is subtracted. The surveys disagree by far more than their errors."

## What rests on it

- **Reached:** clm-26vw976x (chance of the scatter, verdict); clm-3ukb5c4r (its numbers); the sentence on the theme page; the last assessment of qst-ahfafuyy.
- **Firmer:** clm-vszwtr8u.
- **Not reached in substance:** clm-mspv64hk (0.62 stays); clm-3a4w2afr. clm-ya2enm2v is already marked as corrected.

## Not checked

Real overlap of the catalogues; no list was opened. Masks are approximate (LoTSS-DR2 by hand). Direction errors are treated as small. The overlap of radio sources with CatWISE and MALS is set to zero. Whether survey faults are common to surveys. Look-ups: 4 (three papers in parts, one search).

## For the owner

Seven sky surveys seem to see a few more distant sources on one side of the sky. Our page asks: do they all see the same thing? It treats them as seven separate witnesses. But four of them counted mostly the same radio sources. If four people read the same newspaper, that is not four reports.

I calculated again with this in mind. The hint that all share one cause becomes weaker: such a picture arises by chance in about 8 of 100 cases, not 2. At the same time the surveys contradict each other more than we said. If two count the same sources and still differ this much, at least one probably has a fault of its own.

The conclusion on our page stays right: nothing is proven. One number and one sentence should be changed. At least one other team knows about the double counting and avoids it.
