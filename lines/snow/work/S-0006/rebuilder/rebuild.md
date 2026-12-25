# Rebuild: is m <= v <= M for every uneven sheet?

## 1. Choices frozen before the first run

- A test sheet is finite data: a coarse triangle mesh of a polygon, one sigma for each coarse triangle,
  four boundary corners of the mesh as contacts. m and M are the smallest and largest of these numbers.
  A polygon with 60 sides is an allowed sheet itself, so rounding a disc gives no error in the claim.
- Solver: quadratic (P2) finite elements for div(sigma grad u) = 0, no current through the rim, point
  currents at the contacts. The coarse mesh is split further near contacts and corners, sigma is inherited exactly.
- Error of one run: |v(fine) - v(fine mesh split once less)|, called err. A violation counts only when
  v leaves [m, M] by more than 5 err and stays outside after one more splitting.
- Margins: lo = (v - m)/(M - m), hi = (M - v)/(M - m); err is given relative to M - m too.
- Exact tests: (a) even sheet, v = sigma for every shape; (b) disc cut along a diameter into two halves,
  by image charges; the square with a vertical cut has the same exact values by symmetry;
  (c) disc with a round core, by Fourier series.
- Planned attacks: shapes disc, triangle, L, strip, square; smooth, jumping, random, rim and contact inclusions;
  contrast 1.01 to 1e4; near contacts; first and second order in e; gradient search over sigma.
- The detector must also report violations for sigma_single = R_a(even sheet, same shape)/R_a.
- What would refute the claim: one sheet that passes the violation rule above.

## 2. Changes after the first trial (40 sheets), before the main runs

At contrast 1.01 the solver's error (about 2e-5 of v for four neighbouring contacts) was as large as some margins.
So: v is divided by the solver's own v for the even sheet on the same mesh (exact value 1 for every shape); two mesh
levels are extrapolated with the measured order 4, err is the size of that last correction; the mesh near contacts is finer;
sheets with a margin below 5 err are solved again one level finer. The violation rule is unchanged.

Second change, after the first long run (240 sheets, kept in `attack_first_solver.txt`): it flagged one sheet
(strip, contrast 100, one poor cell; margin -6e-9, err 2e-10). `suspect.py` solved it on several meshes. The excess grew four times
with each splitting: round-off, which err did not contain. With currents computed from local voltage differences the excess
fell to about 1e-12 and changed sign, so nothing is left of it. The first-order margin of this sheet is itself only 1e-12.
After that, 1e-11 (relative to v) for round-off was added to err, and everything was run again. One more run of that first solver
was stopped by its time limit and gave no output. Of 8 planned attack runs, 6 were done (420 sheets).

## 3. Tests of the test

| Test | Result |
|---|---|
| Even sheet: disc, triangle, L, strip 4:1 (v must be 1) | error of v falls 14 to 17 times per halving in most cases (order 4); 1e-9 to 8e-8 on the third mesh |
| Same, four neighbouring contacts | 2e-5, 1.3e-6, 8e-8: larger, same order |
| Square, left half 1, right half 1.01 / 2 / 10 / 1e4, against image charges | relative error 2.9e-7, 2.2e-8, 1.5e-9 for each contrast (no calibration) |
| Disc with round core, contrast 2 and 100, against Fourier series | error falls 4 times per halving, to 7e-5 .. 6e-4; this is the polygon replacing the round core, not the solver |
| First and second derivative in e | agree with the exact half-and-half sheet (0.5, -0.125) to 1e-7 and with finite steps to 2e-6 |
| Would a violation be seen? sigma_single = R_a(even)/R_a | leaves [m, M] in 95 of 420 sheets; in exact formulas 9816 of 19999 and 660 of 6000 |
| Would a violation of v itself be seen? Even sheet with a square hole (not allowed by the statement) | v/sigma = 0.935, 0.614, 0.345, 0.048 for hole sides 0.1, 0.3, 0.5, 0.9: far below m |

## 4. Attacks

Margins are relative to M - m. "err" is the solver's error in the same unit.

**Random sheets** (`attack.py`, 420 sheets, 336 of them not square): 0 violations. 15 are unresolved: the margin is
smaller than 5 err, all are positive, all are single cells or small blobs on or near the rim, all at 1e-9 or below.

| Group | sheets | smallest v - m | smallest M - v | largest err |
|---|---|---|---|---|
| contrast 1.01 | 74 | 3.4e-10 * | 8.0e-13 * | 2.0e-06 |
| contrast 1.1 | 74 | 1.2e-13 * | 4.1e-10 * | 1.1e-05 |
| contrast 2 | 64 | 6.9e-09 | 8.8e-12 * | 5.8e-05 |
| contrast 10 | 74 | 1.9e-15 * | 5.7e-11 | 7.0e-04 |
| contrast 100 | 72 | 1.2e-16 * | 1.4e-10 | 1.9e-03 |
| contrast 1e4 | 62 | 6.8e-14 * | 1.6e-14 * | 1.4e-03 |
| smooth | 53 | 9.7e-05 | 2.1e-01 | 1.7e-06 |
| random cells, two values | 53 | 6.0e-06 | 1.2e-06 | 1.9e-03 |
| random cells, many values | 53 | 6.9e-03 | 3.5e-01 | 1.8e-04 |
| bands | 52 | 4.5e-07 | 8.2e-04 | 3.4e-04 |
| blob on contacts | 52 | 8.8e-07 | 1.2e-07 | 2.4e-04 |
| blob on the rim | 53 | 1.2e-13 * | 1.4e-10 | 2.4e-05 |
| layer along the rim | 52 | 5.0e-10 | 5.7e-11 | 2.3e-05 |
| one cell | 52 | 1.2e-16 * | 1.6e-14 * | 1.1e-04 |

`*` = below 5 err, so only "zero within the error". The largest err and the smallest margin of a group belong to different sheets;
the rule was applied sheet by sheet.

**Closed formulas, no mesh** (`exact.py`): 19999 discs cut in halves and 6000 discs of 2 to 5 round layers, contrast 1.001 to 1e4,
contacts anywhere, also very close: 0 violations. Smallest margins 1.8e-13 (round-off 5e-14) and 1.1e-9 (round-off 3e-13).

**Low contrast.** Put sigma = 1 + e f, then v = 1 + e A(f) + e^2 B(f) + ...
- First order can be done by hand. In the half plane with contacts x_1..x_4 on the rim the change is A = integral of w f with
  w = C y^2 / prod |z - x_i|^2. On the disc w = C (1 - r^2)^2 / prod |z - z_i|^2. The two resistances alone have weights of both signs;
  in the sum of v they join to this square. C is fixed by integral w = 1. So w > 0, and to first order the claim is true:
  A lies between min f and max f. The program agrees with the formula (spread 0.2 % between cells, which is the cell size).
- w is zero on the rim. So second order could win for f close to the rim. `order.py` computes B for all f at once:

| Sheet | largest -B/A, f in [0,1] | largest B/A, f in [0,1] |
|---|---|---|
| disc, contacts spread | 0.630 | 0.831 |
| disc, contacts uneven | 0.574 | 0.845 |
| triangle | 0.590 | 0.988 |

  A violation needs e > A/|B|, so e of about 1 or more; there the two-term series no longer decides. At contrast 1.01 second order
  takes away at most 1 % of the first-order margin. The maxima are the best of 60 starts, not proved. Mesh change of these numbers: below 0.004.
  Single cells in the triangle's far corner (A about 1e-12) are not resolved.

**Search with gradients** (`search.py`; disc, triangle, L, square; contrast 1.01, 1.5, 10, 1000; 60 to 80 steps; one start each).
Goal 1: smallest (distance of v from the bound)/(its first-order value); negative would be a violation.

| contrast | low bound, worst of 4 shapes | high bound, worst of 4 shapes |
|---|---|---|
| 1.01 | 0.9976 | 0.9947 |
| 1.5 | 0.854 | 0.784 |
| 10 | 0.309 | 0.194 |
| 1000 | 0.0054 | 0.057 |

Worst end point: triangle, contrast 1000, margin 2.2e-3 with err 2e-6, about 1000 times the error. The ratio falls towards 0
with contrast but stayed positive. Goal 2, pushing v itself down or up from random sheets: every run ended inside [m, M].
At contrast 10 and 1000 many cells were still between the bounds at the last step, so these searches had not converged.

**The claim is not trivial.** v does not always grow with sigma. At contrast 2 and above, making one cell conduct better lowers v
for 8 to 36 % of the cells of random sheets. So "more conductance, more v" cannot be used as a proof.

## 5. Worst case

- Nearest to the bound with a resolved margin: layers and blobs along the rim, margins 1e-10 to 1e-9, 5 or more times err, on the allowed side.
- Smallest margins of all: one cell on the rim, 1e-16 to 1e-9, not separable from zero.
- No sheet broke the claim. This is a numerical check and a first-order proof, not a proof for every sheet.

## 6. Where the statement is unclear

1. "Point contacts" is essential: finite contacts, or contacts not on the rim, are not covered. It should say that the four points differ.
2. m and M should be the smallest and largest sigma up to sets of zero area, with 0 < m and M < infinity.
3. sigma must be the same in all directions at a point ("scalar" says so). The claim is not about direction-dependent sheets.
4. "Without holes" matters: with a hole v fell to 5 % of sigma. A very poor spot is allowed, because m is then small as well.
5. "Both taken positive": for point contacts in this order both come out positive, no choice is needed. The names a and b may be swapped.
6. "Always" includes equality for an even sheet. Whether equality can happen for an uneven one is not said. I saw none, but margins get arbitrarily small.
7. v is a conductance per square. The formula needs steady current and R in matching units.

## 7. Limits

Strips only to 4:1: at 12:1 one resistance is near 1e-16 and is lost in round-off. The tested sheets have 200 to 600 cells of one sigma each.
In the third order and beyond, and for contrast far above 1, the evidence is only numerical.
err is an estimate from two meshes, not a strict bound.

Files: `sheet.py` (solver), `t1.py`, `t2.py`, `hole.py` (tests), `attack.py`, `exact.py`, `order.py`, `search.py`, `suspect.py`;
outputs in the `.txt` files. `attack.py SEED 70` with seeds 20 to 25.
