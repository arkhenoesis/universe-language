# Try to break: 7 F <= 90 P_acc + 18 for real models

**Result: NOT BROKEN. The bound is reached exactly, already by a model without any quantum effect.**

Largest 7 F - 90 P_acc found with real numbers (the statement allows 18), searched with k = 90/7:

| Dimension of shares (A,P) x (Q,C) | Starts | Largest value | Starts that reach it | At (F, P_acc) |
| --- | --- | --- | --- | --- |
| 2 x 2 | 200 | 18.000000 | 159 | (9, 1/2) |
| 3 x 3 | 200 | 18.000000 | 130 | (9, 1/2) |
| 2 x 4 | 100 | 18.000000 | 63 | (9, 1/2) |
| 3 x 4 | 100 | 18.000000 | 62 | (9, 1/2) |
| 4 x 4 | 200 | 18.000000 | 119 | (9, 1/2) |
| 5 x 5 | 40 | 18.000000 | 22 | (9, 1/2) |

Controls:

| Control | Starts each | Found | Expected |
| --- | --- | --- | --- |
| Complex, 2 x 2 and 3 x 3 | 100 | F = 18, P_acc = 1, value 36 | 36 |
| Real, no failed outcome, 2 x 2, 3 x 3 | 100 | F = 14.48528 | at most 14.69694 |
| Real, no failed outcome, 2 x 4, 3 x 4, 4 x 4, 5 x 5 | 100 | F = 14.69694 | at most 14.69694 |

All controls passed. The paper gives only a bound, 6 sqrt 6, no best real model. With a share of dimension 4 the search reaches it. The complex control was run at no loss; with loss it scales by eta^2.

## Scale

The paper's F is 18 for the ideal complex model: no translation needed. I read P_acc as the **mean over the six settings**.

## Why pure states and equal shares suffice

F and P_acc are linear in each source state, and a real mixed state is a mixture of real pure ones. A pure state needs no larger space at A than at P.

## Other weights k in F - k P_acc

Tried k = 6, 9, 11.39, 90/7, 15 for 2 x 2, 3 x 3 and 4 x 4. The best point was always one of two: (9, 1/2), or P_acc = 1 with the no-failure value. 1100 clever starts in 4 x 4 (both models with noise) never passed 18 either.

## Two models that reach 18

1. **Without quantum effects.** A and C always say +1. For the odd permutations (321), (213), (132) B always says b = 0. For the even ones B always fails. Each odd setting gives 3, so F = 9 and P_acc = 1/2: 63 = 45 + 18.
2. **Flags.** Write the ideal complex model in real form: M becomes Re M (x) 1 + Im M (x) J, with J = ((0,-1),(1,0)). Each share is a qubit and a flag; both sources are maximally entangled. B fails when J (x) J on its two flags is +1. Else B measures the ideal model. Each setting has acceptance 1/2 and score 3/2. Code: `flag_model` in `seesaw.py`.

## A check from above

For three operators with square one, 18 - 7(u1+u2+u3) + (1/2)(sum of the six products of all three) seems never negative. A sum of squares confirms it up to 6e-8 (`sos.py`). With the paper's cancelling of triple products this gives the bound in every dimension. This is numerical, not an exact proof.

## Loopholes

| Change | Breaks it? |
| --- | --- |
| Shared randomness between the sources | No, by linearity |
| B's failure depends on state, setting or outcome | No, the search allows it |
| A or C fail, scored 0, P_acc counts only B | No, by linearity |
| **A or C fail, P counts "nobody failed"** | **Yes: 24 instead of 18.** A stays silent for x = 1, all else is classical: F = 12, P = 2/3 |
| **P_acc read at one setting of B** | **Yes.** Model 1 has P = 0 at even settings |
| **F divided by P_acc, compared with 14.697** | **Yes: 18** |
| **Sources entangled with each other** | **Yes: 36**, all four flags in one joint state |

With all three failing the search found no more than 24.

So the statement should say: P_acc is the mean over B's six settings and counts B's failures only.

## Limits

- Not run: 2 x 3, 6 x 6 and larger.
- The first main run hit its time limit and printed nothing. A smaller repeat was cut off too; its two missing cases were run after it. `real.txt` holds both.
- The loophole run (37 s) used more than four cores by mistake.
