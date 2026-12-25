# Critique of S-0025: shared radio sources and the shared leftover

Critic, 25 December 2026, anthropic/claude-opus-5-6. Programs: [own.py](own.py), [own2.py](own2.py). "Errors" means standard errors.

## Faults, heaviest first

1. **"1.7 to 1.8" is too narrow.** It holds for one scatter model: equal size, separate for each survey. With the worker's matrix and two free scatters (radio; CatWISE and MALS) I get 1.9. With my higher matrix and half the radio scatter common: 1.1 to 1.2. With none for CatWISE and MALS: 3.8 or more, carried by CatWISE alone.
2. **The page's own warning is left out.** clm-26vw976x says "independent Gaussian errors" and calls its significances upper limits. The record admits that the surveys are not fully independent. New: the cause (same sources) and the size. The real gap: the scope of clm-3ukb5c4r does not name independence.
3. **Table 4 is stretched.** 97 and 99 percent of RACS-low sources above 20 mJy are found in NVSS and RACS-mid, with *no* flux cut on the second survey. The reverse rates are 25 and 19 percent. The overlap at the claim's cuts (0.69 to 0.96) comes from a model with an assumed spectral slope. attack.md does not say so.
4. **Chi-square 64 is fragile:** 35 at correlation 0.3, 51 at 0.6, 89 at 0.8, 121 with my matrix.
5. **The data do not ask for the correlation.** With scatter free, the fit is slightly worse with it (2.2 in -2 ln L).
6. **Labels.** The "artefacts" flip and the one-survey choice are marked as seen afterwards. The "only counting noise" number and the hand example are unplanned too, without a mark.

## What held

- **Formula.** Equal skies: common sources divided by the root of the product of the counts. Different skies: weight the common cells. My own grid gives 0.72 to 0.93 without the match rates, and agrees with the worker once they are put in.
- **Kind of error.** Mostly counting noise: 0.28 to 0.32 of 0.31 to 0.36.
- **Main number, my program:** independent 2.3; correlation 0.3: 2.1; 0.5: 1.9 to 2.0; 0.8: 1.7 to 1.8; worker's matrix 1.8.
- **Weights.** Without scatter NVSS gets -0.02. With the fitted scatter all are positive.
- **Leave one out.** The significance drops each time: 1.7 to 2.9 becomes 1.4 to 2.1.
- **Disagreement.** Surveys of the same sources that disagree have own faults or too small errors. This weakens "shared", not each excess.
- **arXiv 2503.02470** is no evidence against the worker. It removes common sources, but allows no survey scatter, and most of its sources are CatWISE. It supports the size, not the significance.

## Reached

- clm-3ukb5c4r (number, scope), the theme sentence, qst-ahfafuyy.
- clm-26vw976x: only the chance of the scatter. "Undecided" was the rule's result on that fit and stays.
- Not reached: clm-vszwtr8u, clm-mspv64hk, clm-3a4w2afr.

## Verdict: STANDS WITH CHANGES

NARROWER THAN STATED is right, though one of three chances (8.5 percent) passes the border of 8.

1. Give "about 1.8 to 2.1" and name the scatter model.
2. Quote the page's "upper limits".
3. Say that the overlap at the cuts is modelled.
4. Replace "64" by "far beyond the errors".
5. Mark unplanned numbers.

## Best wording

"With independent errors, the shared leftover of the seven surveys stands at about 2.4 errors. But four radio surveys count largely the same sources. With this modelled, and equal separate scatter for each survey, it is about 0.7 ± 0.2 (in 0.01), at 1.8 to 2.1 errors. Other scatter models move this further."

## Look-ups

Two, parts, by reading tool: 2509.16732, 2503.02470. Not checked: real catalogues; nearby structure subtracted.
