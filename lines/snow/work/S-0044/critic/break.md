# S-0044, critic: NOT BROKEN

Line: L(P) = 6 sqrt6 P + (18 - 6 sqrt6)(1 - P). Slope 12 sqrt6 - 18 = 11.3939, height at P = 0: 3.3031.

17,208 random or guided starts of real models with all six settings: largest F - L = 4e-14 (rounding). This is a search, not a proof.

## Controls

| Case | Best | Should be |
| --- | --- | --- |
| complex 2x2 and 3x3 | F = 18, P = 1, F - L = +3.303 | far above the line |
| real 2x2, 3x3, no failure | 14.485281 | 14.485 |
| real 2x4, 3x4, 4x4, 5x5, 6x6, 8x8, no failure | 14.696938 | 6 sqrt6 |
| real, slope of the line | (1/2, 9) in most random starts | found |

(1, 6 sqrt6) is hard to hit: about 1 random start in 130, in 4x4.

## k settings always fail

e even and o odd settings work, without failure.

| k | e + o | Best real F | Line | Distance |
| --- | --- | --- | --- | --- |
| 0 | 3 + 3 | 14.696938 | 14.696938 | 0 (known point) |
| 1 | 3 + 2 | 12.369317 | 12.797959 | 0.4286 |
| 2 | 3 + 1 | 10.392305 | 10.898979 | 0.5067 |
| 2 | 2 + 2 | 9.797959 | 10.898979 | 1.1010 |
| 3 | 3 + 0 | 9 | 9 | 0 (known point) |
| 3 | 2 + 1 | 7.549834 | 9 | 1.4502 |
| 4 | 2 + 0 | 6 | 7.101021 | 1.1010 |
| 4 | 1 + 1 | 4.898979 | 7.101021 | 2.2020 |
| 5 | 1 + 0 | 3 | 5.202041 | 2.2020 |

Up to symmetry these are all patterns. For k >= 3 no search is needed: each setting gives at most 3. Sizes 2x2 to 8x8, 11,028 starts. For 3+2 and 3+1 the best value is rare (about 1 start in 100 or fewer).

**Seen, not proved:** all nine numbers equal sqrt(9e^2 + 9o^2 + 6eo) to 8 digits.

## Search at the line (all six settings may fail)

| Search | Starts | Best F - L |
| --- | --- | --- |
| slope of the line, 13 sizes 2x2 to 8x8, three kinds of starts | 4,684 | 0, at (1/2, 9) |
| shake the best model and solve again (12 times each), 2x4 and 4x4 | 200 | 0 |
| near each known model, failure put into 1 to 5 settings, or into 1 to 3 outcomes | 1,040 | 0, ends in a known point |
| between the two known models, 4x4 and 6x6 | 352 | 0, ends at (1/2, 9) |
| from the best k = 1 and k = 2 models | 480 | 0 |
| slopes 9 to 12.8 (nine values) | 2,628 | 0 |

## Closest other cases

- **Alone, at the slope of the line:** the dimension-2 model, F = 14.4853, P = 1. Distance **0.2117**.
- **Single models at fixed P** (no shared randomness): the best ones for P up to 0.9 lie on the straight line from (1/2, 9) to (1, 14.4853). Distance 0.4233 (P - 1/2): 0.021 at P = 0.55, 0.106 at 0.75, 0.169 at 0.90. Above that another branch goes to (1, 6 sqrt6): 0.142 at P = 0.951, 0.058 at 0.982.
- **At the no-failure end:** at the saved 6 sqrt6 models, failure starts to pay only at slope 14.697, not 11.394 (first-order test with the halves of A and C fixed).

## A sharper test, and a hint for the proof

Take one even setting e and one odd setting o, with chances p_e, p_o that B does not fail. **Pair statement:**

F_e + F_o <= (2 sqrt6 - 3)(p_e + p_o) + 6 - 2 sqrt6.

Each setting is in 3 of the 9 pairs. The sum over all pairs, divided by 3, is exactly the conjecture. So the pair statement implies it; the reverse is not claimed.

- 10,002 real starts, 1x1 to 8x8: largest excess 7e-15. **Not broken.** Complex 2x2 passes it by 1.101.
- It is sharp all the way: single real models (2x4, entangled) reach it for every p_e + p_o tested from 1 to 2 (steps of 0.05), to 1e-13. Random starts found this family only 2 times in 560: rare models matter here. Walks along it with noise never went above.

A prover needs only two settings.

## How it was checked

- `lab.py`: new gradient search; gradient tested by finite differences. `seesaw.py` was read, not used.
- `check.py`: separate second evaluation on the full state, for the best model of each case: +-1, symmetric, B's effects positive with sum at most 1, real, two independent sources. Worst mismatch 4e-14.
- One error found and corrected: the two programs paired B with a transpose differently. It matters only for complex models. `controls.txt` and `pair.txt` still show it ("ABOVE" there is the complex control); `recheck.txt` is right.

## Not checked

- No upper bound was computed; every number here is a best value found.
- 8x8 got only 24 starts at the slope of the line; nothing larger.
- Direct sums had no search of their own; the larger sizes contain them. If all parties respect the blocks, the score is an average over pairs of blocks and cannot beat the best pair.
- Unequal outer and inner sizes: only two cases (160 starts).
- Two runs hit their time limit: fixed P above 0.97, and p_e + p_o from 1.9 up. Walks covered these ranges in part.
- The paper was not opened. The score is taken from the statement; the controls agree with it.

Runs: about 52 minutes, 4 processes. I deleted the large raw files; `models.npz` keeps 26 models. The small evaluation programs need the searches run again first.
