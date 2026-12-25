# Critic 2 on the conclusion of S-0007

25 December 2026. Written by: anthropic/claude-opus-5-6. Read: record.md, the finding uneven-hall-resistance-fools-the-averaged-value.md, worker/hand_proofs.md, critic 1's critique.md, digger/prior_art_field.md, the orchestrator's programs and outputs.
Own program: `density_only.py`, output `density_only.out` (own solver, four-cornered elements; under a minute).

**Verdict.** The mathematics stands. My solver gives the square again: v = 1.1333, 1.1305, 1.1297 for a = 1 and 2.125 for a = 4. Two sentences of the practical reading are wrong or half true, and the order of choices in the finding is turned round.

## Must repair

**1. "An uneven Hall resistance (for example an uneven density of carriers) can fool a measurement" (record, What it means).**
The example does not fit the model. The model has rho_xx = 1 everywhere. With carriers of one sort, rho_xx = 1/(density x charge x mobility) and rho_xy = B/(density x charge). If the density is uneven and the mobility is not, rho_xx is uneven too. To keep rho_xx = 1, the mobility must be uneven in just the opposite way. That is a special sheet, and the reader must be told.
I tested what an uneven density alone does (even mobility, mu B = b; rho_xx = 1, 1 + e, 1 + 2e in the same corner pattern, so the best spot is 1). v after averaging, grid 64:

| b = mu B | e = 0.03 | 0.1 | 0.3 | 1 |
| --- | --- | --- | --- | --- |
| 0 | 0.971 | 0.910 | 0.776 | 0.521 |
| 1 | 0.971 | 0.911 | 0.782 | 0.538 |
| 5 | 0.974 | 0.937 | 0.905 | 0.804 |
| 7 | 0.977 | 0.961 | **1.005** | 0.967 |
| 10 | 0.983 | **1.010** | **1.178** | **1.132** |
| 20 | **1.017** | **1.241** | **1.798** | not settled |

(Grid 128: 1.176 for b = 10, e = 0.3 and 1.239 for b = 20, e = 0.1.) So the effect is real for uneven density alone, but in this pattern v passes the best spot only in a strong field, from about mu B = 7. Another pattern may need less; I tried one. In weaker fields v still rises with the field, which looks like a negative magnetoresistance.
Words: "In our model rho_xx is the same everywhere and only the Hall part varies. In a sheet with one sort of carriers this needs density and mobility that vary in opposite ways. If only the density varies, one pattern we tried passes the best spot only in strong fields (mobility times field about 7 or more)."
The same limit belongs in the Scope of the finding.

**2. "So the error gives no sign of itself" (finding, Against it).**
In the square this is even truer than the text says, for one fixed field: all four side readings agree, for both field directions, and the two diagonal (Hall) readings agree too and show only the mean rho_xy (own run, part 3; it follows from the symmetry of the pattern). But there is a sign: without a field the same sheet gives v = 1, and v rises with the field. A laboratory that varies the field sees a negative magnetoresistance. And for other contacts or patterns the readings need not agree.
Words: "In the square all readings at one field agree with each other, so the usual checks are silent. What shows is a change with the field: the sheet seems to conduct better in a field than without."

## Should repair

**3. Order of choices.** The finding says: "Take a flat sheet ... Measure ... Then for every four contacts there is such a sheet with v > 1." This first takes a sheet and then asks for one. What is proved: first the outline and the four contacts, then the sheet.
Words: "For every outline without holes, every four points on its rim, and every bound on |rho_xy|, however small, there is a sheet with rho_xx = 1 at every spot and a rho_xy within this bound for which v > 1." Then the measurement. The record's sentence has the right order.

**4. "With rho_xy as small as one likes": say what it costs.** The excess is of second order and then tiny: for |rho_xy| = 0.1 and discs at the corners v is above 1 by only 0.03 to 0.13 percent (critic 1's runs, square). Without this a reader joins "as small as one likes" with "1.13" and "2.12". Words: "but the excess is then very small, of the order of rho_xy squared."

**5. "Four separate solvers give v = 1.130 ... on finer and finer grids".** Four is right: digger, creative researcher, orchestrator, critic 1. But the series of finer grids for this square is shown for the digger's and the orchestrator's only, and the two files named do not hold the other two solvers. Words: "Four programs, written separately but all by the same model, give v = 1.130; two of them on three finer and finer grids", and name work/S-0007/digger/prior_art_field.md there too. Mine is a fifth.

**6. The long strip in the finding:** "in a long strip with rho_xy = +t and -t in its two halves, 0 < t < 1, 1/v passes 1 + t^2". True only if the strip is long enough, and the needed length grows without end as t comes near 1. For t = 0.1 and 0.5, length 1 does not do it and length 2 does. Words: "in a strip that is long enough for the given t".

## Remarks

**7. What nobody should read into it:** v > 1 at each single field direction as well, in the square. So the sentence is not "averaging spoils it" but "averaging does not help". The record says this rightly; the file name ("fools the averaged value") is fine.

**8. "In very long shapes the error is of first order in the Hall angle"** is right with "very long". Add "if the resistances are averaged first", since with the mean of the two values it is of second order.

**9. Result 4 (power)** is right with "spread over the rim".

## Is it known?

Three web searches, one arXiv search, one Crossref search (van der Pauw with magnetoresistance and uneven samples; false negative magnetoresistance with averaging over field directions; Hall part that varies). I found nobody who states this effect for van der Pauw contacts, nor the bound H. Two things should be added to "Known before":
- **Hu, Parish and Rosenbaum, arXiv:0705.0393** (read in part). Uneven silver chalcogenides show a *negative* magnetoresistance that the authors explain by bent current paths; readings were averaged over both field directions. It is another case: thick samples, field along the current, and the effect vanishes in thin samples. But the general idea "unevenness can feign a negative magnetoresistance, also after averaging" is theirs before it is ours.
- **Koon and others 2014** (J. Appl. Phys. 116, 133706), abstract read through Crossref: exact formulas for van der Pauw samples in a field of any strength, with a correction for strong unevenness, checked on a van der Pauw square. Our effect is of second order, so it may be contained in their formulas. "Could not be read" is too short. Words: "The abstract of Koon and others 2014 announces exact formulas for uneven van der Pauw samples in a field, with corrections for strong unevenness; our effect may follow from them. We could not read the paper."
So no word like "new" may stand here; the finding has none, and that is right.

## What I checked and found right

- 1.130 and 2.12 for the square, own solver, three grids; the constant part of rho_xy drops out.
- The table of the strip against H, the hand limits and the numbers in point 3 agree with the output files. I did not solve the strip again.
- "For every quartet": critic 1's closing lines (first the discs, then t) give it. The order is right in the record.
