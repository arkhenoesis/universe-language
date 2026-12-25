# Rebuild: many contacts on one uneven sheet with sigma >= 1

Statement tested: P_ij = exp(-2 pi G_ij), P_ii = 0, has exactly one positive eigenvalue, for n >= 4 different
point contacts on the rim of a sheet without holes and sigma >= 1 everywhere.

## 1. Choices frozen before the first run

**Solver.** `sheet.py` from my S-0006 work, unchanged (P2 elements, sigma constant per coarse cell, graded mesh, currents from
local differences). New on top: current in at contact i, out at the last contact k, for every i. This gives
G_ij - G_ik - G_jk + G_kk; the unknown G_kk is one common number and only rescales, so no infinite part is ever needed.

**Known even part taken out.** For sigma = 1 the exact matrix is the squared chord matrix of n points on a circle (rank 3).
I fit the n points to the solver's own even result, use the exact chord matrix P0, and multiply by
exp(-2 pi (G_h[sigma] - G_h[1])). So the solver's error enters only through the change of G.
The eigenvalues are computed with 50 digits.

**Quantity.** Rows and columns are scaled so that all row sums are 1. Then the largest eigenvalue is 1. lam2 = second largest.
Claim: lam2 <= 0.

**Error of one case.** G on two mesh levels, extrapolated with order 4. err = |lam2(extrapolated) - lam2(finer level)|
+ round-off floor. Floor = sum |y_i y_j| P_ij 2 pi delta, y = eigenvector of lam2, delta = round-off of G, measured by using
another contact as the sink and another mesh order (at least 1e-13).

**Violation rule.** (1) lam2 > 5 err; (2) again so on the next finer mesh pair; (3) again with another mesh grading;
(4) again with another contact as sink. Between -5 err and 5 err: unresolved, counted apart. Below -5 err: claim holds.

**Closed formulas without mesh**, 60 digits, a positive lam2 is repeated with 100 digits:
half plane cut at one rim point into two quarter planes (image charges); disc with round layers (Fourier series).

**Attacks.**
A. closed formulas, n = 4..12, contacts anywhere, in close groups, next to the cut, contrast 1.001 to 1e6; then a downhill search.
B. mesh: 5 to 12 contacts on disc, triangle, L, strip, square; contacts close together; jumps ending on the rim between contacts;
   good spots at some contacts; needles from the rim and inside; layers on the rim; random cells; sigma = 1 with few good cells and
   the reverse; contrast 1.01 to 1e6.
C. gradient search on lam2, from random and from directed starts, sigma in [1, C].
D. low contrast by hand: first order in e for sigma = 1 + e f, then second order where the first is weak.

**Tests of the test.** Even sheet: lam2 must be 0 within err. Even sheet with sigma = s: P = chord^(2/s), known. The half-half sheet
against closed formulas. Must find violations: sigma = s < 1; sigma < 1 only on the rim or part of it; hole in the sheet.

**What refutes the claim:** one sheet that passes all four points of the rule, or a closed-formula case positive at 60 and 100 digits.

## 2. What was changed after the freeze

1. Before the attack: the first scaling to row sums 1 had not converged. The even-sheet tests showed it (7e-2 against 1.2e-1 on a strip). Repaired, tests repeated.
2. The round-off part delta was not measured for each case. I used max(1e-13, 3e-15 |G|). A later check on three sheets with three
   different sinks (`floor.py`) gave a spread 40 to 700 times below that floor. So the floor is too careful, not too small.
3. The first control run crashed: sigma = 1e-4 or 1e-6 on the rim made P overflow (`control_crashed.txt`). Now the poor rim part has sigma = 1/min(C, 4).
4. The control was then written anew (`control4.py`), because it should also say if four contacts already show the break.
5. In the search with closed formulas the comparison value fell below the digits once (R = -3.7 in `exsearch_1.txt`, lam2 itself -3e-38). A guard was added.
6. `deep.py` was added when the search ratio R fell to 0.16: same search, up to 400 steps instead of 40.
7. Stopped by hand: `search.py 2` (to free a core for the control), then `search.py 1`, `deep.py` and the slow first form of the control, on the
   coordinator's word. What they had printed is counted; no search was left out because of its result.

## 3. Tests of the test

| Test | Result |
|---|---|
| Even sheet, 5 shapes, 7 contacts | chords fit to 5e-9 .. 5e-8; lam2 = 0 by construction, so this row tests only the fit |
| sigma = s everywhere, s = 0.5, 0.99, 1.01, 2, against chord^(2/s) | agree to all 4 printed digits; s < 1 gives lam2 > 0, s > 1 gives lam2 < 0 |
| Square, halves 1 and C, 7 contacts, C = 1.01 to 1e5, against image charges | difference 3e-12 to 2e-10, below err each time |
| Gradient against finite steps | 5.027005e-4 and 5.027006e-4 |
| First order by hand against solver, cell by cell | totals agree to 2e-5, cells to 0.4 % |
| Even sheet with a hole (outside the statement) | break found: lam2 = 0.056, 0.45, 0.62 for hole sides 0.2, 0.6, 0.9 |

**Control: sheets partly below 1** (now complete; a break should be found here)

| Set | sheets | broken | of these not seen by any four contacts | not broken |
|---|---|---|---|---|
| mesh, part of the rim at sigma = 1/C, but not below 1/4 | 35 | 21 | 1 | 14 |
| closed formulas, a quarter plane or the outer ring below 1 | 300 | 203 | 3 | 97 |

"Seen by four" was tested on all sets of four: a set of four breaks the claim if one of the roots of P12 P34, P13 P24, P14 P23 is larger than the
sum of the other two. Example of a break that no four show: half plane, sigma 2 on the left and 0.973 on the right, 7 contacts at
-1.567, -0.601, -0.352, -0.036, 0.293, 0.378, 1.101: lam2 = +5.7e-5, while the best four stays 1.3e-3 on the allowed side.
So for more than four contacts the statement says more than its case n = 4, and this test can see the difference.
"Not broken" is no error of the test: a small poor place does not have to break the claim.

## 4. Results for sigma >= 1

| Attack | sheets | claim holds | unresolved | broken |
|---|---|---|---|---|
| mesh, directed and random, 5 shapes, 5 to 12 contacts, contrast 1.01 to 1e6 | 280 | 244 | 36 | 0 |
| mesh, one good cell, 5 or 6 contacts | 48 | 34 | 14 | 0 |
| mesh, end points of gradient searches (101 + 71 with held cells) | 172 | 172 | 0 | 0 |
| closed formulas, cut half plane, 4 to 12 contacts | 500 | 496 | 4 | 0 |
| closed formulas, round layers, 4 to 12 contacts | 500 | 500 | 0 | 0 |
| **together** | **1500** | **1446** | **54** | **0** |

By kind of sheet in the first row (35 or 36 sheets each): spots at contacts 3 unresolved, jumps ending on the rim 2, needles 3, poor walls 0,
rim layers 2, two values 0, many values 0, one cell 26. The unresolved ones have |lam2| up to 1.4e-13, of both signs, below 5 err. They say nothing for or against.
Reason: a small spot acts on few combinations of the contacts, so with many contacts other eigenvalues stay almost 0.
Round spots of any size are also covered by the round layers, where 60 digits resolve all 500 sheets.
Smallest resolved -lam2 on the mesh: 2.5e-14. A first trial of the closed formulas (200 sheets, 0 breaks, output not kept) is not counted.

**Low contrast by hand.** Let sigma = 1 + e f, f >= 0. Take the half plane with contacts x_i and a vector c with P0 c = 0
(sum c_i = sum c_i x_i = sum c_i x_i^2 = 0). Then to first order

  c.P.c = -(8/pi) e * integral of f y^2 |sum c_i/(z - x_i)|^2 dA  <= 0.

All eigenvalues that are 0 for the even sheet move down or stay. So the claim is true to first order in e, for each n.
This is not a proof for finite contrast.

**Search.** R = lam2 divided by its first-order value for 1 - 1/sigma. R < 0 would be a break.

| contrast | searches | smallest R |
|---|---|---|
| 1.05 | 19 | 0.957 |
| 2 | 18 | 0.602 |
| 3 | 10 | 0.384 |
| 10 | 27 | 0.147 |
| 100 | 10 | 0.051 |
| 1000 | 17 | 0.065 |

All 30 searches of `deep.py` (contrast 3, 10, 100) ended before the step limit, with R > 0. In every end point |lam2| is at least 390 times err.
The searches at 1.05, 2 and 1000 had at most 40 steps and may not be at their lowest. The 21 searches with closed formulas ended at R >= 0.96,
apart from the case under 2.5.

## 5. Worst case

No break. Smallest R: 0.051, strip, 5 contacts, contrast 100, lam2 = -9.4e-5 with err 2e-8. R falls with contrast, more slowly than 1/contrast
between 3 and 100, and I saw no sign of a crossing. This is a trend in few searches, not a law.

## 6. What failed, limits

- 50 of 500 mesh sheets are unresolved, nearly all with one small spot and many contacts.
- err is an estimate from two mesh levels, not a strict bound. Points 3 and 4 of the violation rule were never needed.
- Mesh sheets have 200 to 600 cells; a needle is one cell wide. Finer structures were not tested.
- One solver and one author: the closed formulas are the only independent check of the mesh part.
- With seeds 0 and 1 the same pairs of shape and contrast come back, so not all combinations were met.

## 7. Where the statement is unclear

1. "Exactly one positive": zeros must be allowed. For the even sheet n - 3 eigenvalues are exactly 0.
2. "sigma >= 1 at every spot" can only mean up to sets of zero area. It should also say "scalar" (the same in all directions).
3. It needs the hole-free sheet: one hole breaks it with sigma = 1.
4. sigma >= 1 is sufficient in all tests, not necessary: 14 of 35 mesh controls below 1 on part of the rim still have one positive eigenvalue.

Files: `many.py` and `sheet.py` (solver), `t1.py`, `t2.py`, `floor.py`, `control4.py`, `extra.py` (tests), `attack.py`, `exact.py`, `exsearch.py`,
`search.py`, `deep.py` (attacks); outputs in the `.txt` files.
