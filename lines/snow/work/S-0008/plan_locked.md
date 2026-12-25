# Plan S-0008: can three kinds live with free grouping if the sum has odds?

**Locked, 25 December 2026, 04:10.** Copy: [plan_locked.md](plan_locked.md). Nothing below changes after this; deviations go into the record.

Main worker, 25 December 2026. Fourth version, after critic 1 ([first](critic/critique.md), [second](critic/critique_new.md), [plan](critic/critique_plan3.md)). Proofs: [worker/hand_proofs.md](worker/hand_proofs.md).

## Settled by hand and attacked: sums that are sets

- **Three or more kinds: large things cannot always keep their kind** (N1). So some fixed thing moves others without bound, if other kinds get ever farther away as sizes grow.
- **Least openness exactly 1 for every finite number of kinds from three on,** whole and rational sizes (N3, rest rule). *Openness* = greatest distance inside x + y, divided by |x| + |y|, largest over all pairs. Sizes alone: open in general.

## Question: odds

x + y is a finite list of answers with chances. Whole sizes, equal kinds sure, free grouping of the chances, free order, no answer larger than the total. **Every value can cancel** with a positive chance. (Without this, three kinds exist: AB = (1+A+B)/3, and C swallows A and B.)

**Statement (O): then there are at most two kinds.**

| Excluded by hand | State |
| --- | --- |
| Each kind has its own pole | attacked, holds |
| Three kinds with equal rights, or turned in a circle | attacked, holds |
| Numbers kept on the average with signs + + - or + - - (N7; curve in one piece, t0 smooth) | not attacked |
| A line, three simple places, one kind with a single pole (N8) | not attacked |

**Left: unequal rights, shared poles, and the kept numbers all of one sign or one of them 0.** Equal signs do not forbid cancelling: AB = (9/10)A^2 + (1/20)B^2 + 1/20 keeps +9 and +8.

**Serious rival (R):** such a world with three kinds exists.

## Work after the lock

1. **By hand:** all of one sign; a kind with 0.
2. **Search among functions, not tables.** A, B, C are functions on a curve, all 1 at one real point. Then grouping is free for all sizes, and only the signs of the weights are open.
   - F1: a line with three simple places (all real, or one real and a complex pair). 10 free numbers.
   - F2: a hyperbola and a line that meet in one point. **t0 lies on the hyperbola or on the line, never at the crossing** (N7 excludes the crossing). In the swallowing table t0 is on the line of C.
   - No sign pattern is left out. Goal: make the smallest weight in AB, AC, BC as large as possible, and note which pairs cancel. 400 starts for F1, 200 for F2, fixed seeds.
   - **The 40 starts in the cases N7 and N8 exclude run apart from the 400, with the forbidden condition held during the climb:** for N8 one kind keeps residue 0 at two places; for N7 the signs of D(A), D(B), D(C) are kept, each at least 0.05 of the largest. A miss there is weak support. Only a hit says something.
   - **Box and seeds, fixed now.** F1 with t0 at infinity and K = 1 + sum of r_K,i/(t - p_i). Real places 0, 1, p with p in [1.001, 20]; or places 0 and m +- i with m in [-10, 10]. Residues (real and imaginary parts) in [-5, 5]. F2: on the hyperbola K = k_-1/t + k_0 + k_1 t, crossing at t = 1, on the line K = K(crossing) + l_K s, crossing at s = 0. t0 at s = 1, or at t = tau with tau in [-20, 20], at least 1e-3 from 0 and from 1. All free numbers in [-5, 5]. Leaving the box ends a climb. Climb: Nelder-Mead, at most 4000 steps, start uniform in the box. Seeds: 81 (F1 real, 200 starts), 82 (F1 complex, 200), 83 (F2, 100 with t0 on the hyperbola, 100 on the line), 84 (N8 held, 20), 85 (N7 held, 20).
   - **No three-kind table without negative weights is known in F1.** So the power of the search there is tested only by the planted table with a negative weight.
3. **Tests first.** The search must find
   - AB = (1+A+B)/3, and the +9, +8 table, with two kinds;
   - the swallowing table in F2, when only one pair has to cancel;
   - the three-pole table with a negative weight, when this weight is allowed; and nothing there when it is not.

   If one test fails, the search is not used.

## What counts

- *Candidate:* least of the 21 weights >= -1e-9; weight of 0 at least 1e-3 in at least two of AB, AC, BC; condition number of the 7 functions at most 1e8; places, and t0, at least 1e-3 apart. *Hit:* round the free numbers to fractions; all 21 weights >= 0 in exact fractions, the weight of 0 positive in two products, the 7 functions independent. *Everything between:* "open", listed with its numbers.
- **Larger products need no separate proof:** if AB, AC, BC have weights >= 0 adding up to 1, no answer is larger than the total, and 1 and all powers are a basis, then all products have weights >= 0 (critic 1, lemma in [critique_plan3.md](critic/critique_plan3.md); checked by the orchestrator).
- **O** is won only by a proof.
- **"Nothing found" means only:** these starts gave no such world on the curves F1 and F2. It says nothing about higher genus, poles of higher order, longer lists or answers larger than the total. It is not evidence for O in general, which speaks of every finite list.
- "The cheapest third sign" is dropped: we have no measure for it.

**Refuted:** O by one hit; N7 or N8 by one table in a case they exclude.

**Stopping rule.** Stop at a hit, at a proof of O for F1 and F2, or after 3 hours (2 cores, 4 GB). No new family after seeing results.
