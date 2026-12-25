# S-0025: what would break the "shared leftover" of seven sky surveys?

Main worker, 25 December 2026, anthropic/claude-opus-5-6. Written before any program of mine and before any look-up.

## Six candidates

| Claim | Rows that are joined | Mismatch I suspect |
| --- | --- | --- |
| **clm-26vw976x** (core), with its correction clm-3ukb5c4r | the uneven source counts of seven sky surveys, fitted for one shared leftover | the rows are taken as independent, but several radio surveys count the same sources; and three rows are called "projected", but come from a fit with the direction held fixed on part of the sky |
| clm-kaa9hh5y (core) | sky pattern limit times free-fall limit | limit on the field and limit on the coupling under different conditions; looks sound at first sight |
| clm-b3jx6ymj (core) | averages of 13 questions to one ion | the ion is pumped back after a "yes", so the device itself has an arrow; logic seems to hold |
| clm-983pdy2n (core) | neutron lifetimes from a bottle and one beam | one age for all bottles; the other beam is left out |
| clm-7r3kva29 (core) | missing circles in the sky and a packing theorem | the circle search leaves out some pairs of circles; by hand the gap seems closed |
| clm-s5ce7tdu (core) | a calculated mismatch and an observed agreement of speeds | the observed number may belong to other particles |

**Choice: clm-26vw976x with clm-3ukb5c4r.** The theme page "Is the sky even?" rests on them, and so do clm-ya2enm2v, clm-mspv64hk, clm-vszwtr8u and two questions. Printed numbers can decide. A fault would matter: the 2 percent (2.4 errors) is the programme's only number for "do the surveys share something?".

## Seen before (not a blind test)

Both claim pages, both founding records and their programs. From them I know the published dipoles, the flux limits, the source counts and rough footprints. In the head: the errors are mostly counting noise, and NVSS and RACS-low share more than half of the sky, so I expect a correlation of some tenths. I do not know which way the chance of 2 percent moves: shared noise makes a shared leftover easier to fake, but it also makes a given disagreement harder to explain. I had not read the survey papers.

## Exact statement

- **P1** The leftovers scatter beyond their errors (chance 0.008 to 0.02; about 0.3e-2 per component).
- **P2** They share a leftover of 0.66 to 0.94e-2, towards galactic (238, 44), 19 degrees from the direction of our motion.
- **P3** (clm-3ukb5c4r) If nothing is shared, a set this strong comes in 1.7 to 2.3 percent of cases (2.4 errors), or 1.8 errors after nearby structure is subtracted.
- **P4** (clm-vszwtr8u) Survey errors and a real unevenness both remain; nothing is established.

## Conditions and fair readings

On the page: published values, independent Gaussian errors, shared nearby structure not modelled "so significances are upper limits". The page of the correction names Gaussian errors, not independence.

- **Reading A:** "independent" is an assumption that the reader must grant. Then only a wrong number under that assumption counts.
- **Reading B:** the page is meant to say something about the real seven surveys. Then the assumption must be nearly true. I judge B, and say what A gives.

## What counts

The founding fit is repeated with two corrections: (1) errors that hang together because sources are shared; (2) the three "projected" rows treated as what they are. Fair settings: overlap at the best estimate, at half and at a high value.

- **FAILS:** P1 loses its ground (chance above 0.05), or the chance in P3 leaves 0.005 to 0.08 in the best estimate, or P4 turns round.
- **NARROWER THAN STATED:** P1 or P3 hold only in some fair settings, or the size or direction in P2 moves by more than its own error.
- **DERIVATION FAILS BUT RESULT STANDS:** a pair of rows has an error correlation of at least 0.3, or a projected row takes in at least 0.3 of a sideways component, but all numbers stay inside the borders above.
- **HELD:** neither happens.

## Likeliest weak places

1. NVSS, RACS-low, RACS-mid, VLASS: bright radio sources counted up to four times.
2. LoTSS-DR2 sees a small northern part of the sky, far from the direction of our motion.
3. The survey scatter: one size for all rows, also for the projected ones, and independent.
4. MALS: large direction errors, treated as small.
5. The seven rows look at different depths; "one leftover" may not be one thing. Not decidable here.

## Test of the program

- With no overlap and plain projection the founding numbers must come back: 0.71, 0.29, chance 0.008, and 0.017 to 0.023.
- Invented skies with known shared sources must give the error correlation of my formula; full sky and equal sources must give 1.
- A planted sideways dipole must come back in the fixed-direction fit as my formula says; on a full sky it must give 0.
