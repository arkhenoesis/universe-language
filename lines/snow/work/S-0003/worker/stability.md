# Is the two-signs theorem fragile?

*Corrections by the orchestrator after the attack of [critic 1](../critic/critique_stability.md); the text below is left as it was attacked.*
- *"Without (C) I have neither a bound nor a counterexample" is wrong. The swallow rule (the higher kind wins, equal kinds add) groups freely with any number of kinds. Even + and - with a third kind that swallows both does. Open is only the case where every value has an opposite but (C) fails.*
- *"By a fixed share" means: by a share that depends only on K. The better bound is 2/(2 + 2K + K^2).*
- *Theorem 4: the switch must be done with (P1, 1) kept fixed. Then the defect is at least max(2/(2 + a), 2a/(3a + 2)), and this is 1/2 exactly at a = 2.*
- *Section 5, K = 4: the runs go to total 12, not 14. The rows for whole sizes are weak support for the conjecture, since for K = 2 they give 3/5 where real sizes reach 1/2.*
- *The pleccative rule is worse only in the worst triple. On the average both rules fail by about 0.037 of the total.*

**Short answer.** No, as long as small things have small effects: then three kinds always fail to group freely by a fixed share of the total. But the pleccative rule is **not** the best rule. Its worst failure is 2/3 of the total. A simple other rule fails by 1/2 at worst, for any number of kinds. I found no rule with opposites and real sizes below 1/2. If kinds may be neighbours, the failure falls like 1/n, and not faster under one natural condition.

## 1. Setting

Values: 0 and (kind, size), size any positive real number, n >= 3 kinds. 0 is neutral, equal kinds add. Star distance: |r - s| for equal kinds, r + s for different kinds.
**Defect** = least d such that the distance between (x+y)+z and x+(y+z) is at most d times (|x| + |y| + |z|), for all triples.

**The trap.** A rule could hide failures by making some sizes tiny or some opposites huge. The total then grows and the failure looks small. I exclude it by one condition:

> **(C)** Adding y moves x by at most K|y|, on either side. K is a fixed number.

(C) says "small things have small effects". An opposite is then at most K times as large as its partner, and |x+y| >= |x| - K|y|. Without (C) I have neither a bound nor a counterexample (section 7).

**Known work (ten minutes).** Gowers and Long (arXiv:1904.08732) study rules that group freely for a *share of all triples*, and with x -> x+y one-to-one. Green (arXiv:1911.11866) shows that such rules need not be near a group. Our question is the *worst* triple, and our rules are not one-to-one. I found no work on this question in two searches.

## 2. There is a positive lower bound

**Theorem 1.** Under (C), for every n >= 3: defect >= 2/(2 + 3K + 2K^2). Opposites are not needed.

*Proof.* Let d be the defect. *Two kinds nearly cancel somewhere.* Take x of kind k, size R, and add (l, r) with l != k, r growing from 0. At r = 0 the sum is x. For r > KR it has kind l, since it is within KR of (l, r). Take a last place where the kind is not l. Just after it the kind is l. By the triple x, (l, r), (l, tiny) and by (C) these two sums are at most d(R + r) apart (up to something as small as we like). They are of different kinds, so their sizes add up to that distance. The smaller one, e, has size at most d(R + r)/2, and r <= KR.
*Three kinds.* Choose e1 = (1, 1) + (2, a), a <= K, |e1| <= d(1 + a)/2, and e2 = (2, a) + (3, b), |e2| <= d(a + b)/2. By (C), e1 + (3, b) is within K|e1| of (3, b), and (1, 1) + e2 within K|e2| of (1, 1). So 1 + b <= d(1 + a + b) + Kd(1 + 2a + b)/2. The bound on d that follows is weakest at b = 0, a = K. QED

It is a poor bound (2/7 for K = 1, 1/8 for K = 2), but it is positive. **So near-free grouping does not open a door for a third kind in this setting.**

## 3. The pleccative rule: what is special about it

**Theorem 2.** With K = 1 on both sides there is exactly one rule, the pleccative one.
*Proof.* p = (k, r) + (l, s) must be within s of (k, r) and within r of (l, s). These two points are r + s apart, and on a star there is exactly one such point: go from (k, r) a way s towards (l, s). QED

So "no thing moves another by more than its own size" *is* the pleccative rule. Its exact worst defect is **2/3**, at three equal sizes of three kinds, for every n >= 3 (`certify.py`, exact fractions). The creative researcher's number is confirmed.

## 4. A better rule: the half rule

One kind N pulls against all others, P1, P2, ...
- N against any P: ordinary signs, but one unit of P counts for 2 units of N. (P, r) + (N, s) is (P, r - s/2) or (N, s - 2r) or 0.
- Two different P's: the larger stays and loses half of the smaller: (P1, r) + (P2, s) = (P1, r - s/2) if r >= s.

Every value has an opposite, order does not matter, it scales with size, K = 2.

**Theorem 3.** Its worst defect is exactly **1/2**, for every n >= 3.
*Proof by exact computation.* In each case of "which is larger" both results are linear in the three sizes, so the maximum lies at a corner of a cell. All corners were computed with exact fractions, for all triples of kinds from P1, P2, P3, N. That covers every n. (`certify.py`)

**Theorem 4 (best in its class).** Let n = 3, let (C) hold with any K, and let P1 and P2 each form exact ordinary signs with N, with the same ratio a. Then the defect is at least 1/2.
*Proof.* Suppose d < 1/2. The triple (P1, 1), (N, a), (P2, 1) gives 2 <= d(2 + a), so a > 2. Let p = (P1, r) + (P2, s), r + s = 1. The triple with (N, a) gives |p + (N, a)| <= d(1 + a), because the other grouping gives 0. If p were 0 or of kind N, then a <= d(1 + a), so a < 1, false. So p has kind P1 or P2 and size q >= 1 - d(1 + 1/a). By (C) the kind switches as s grows from 0, and as in Theorem 1 the two sizes at the switch add up to at most d. So 2 - 2d(1 + 1/a) <= d, that is d >= 2/(3 + 2/a) > 1/2. Contradiction. QED

This also shows that the trap does not pay: with a very large the bound goes to 2/3, not to 0.

## 5. Honest search: is anything below 1/2?

**Real sizes, rules that scale.** Annealing over general rules (a switch point and broken lines for each pair of kinds).

| Condition | Best of the runs |
| --- | --- |
| opposites, order free, random start | 0.512, 0.514, 0.520, 0.561: all but the last are visibly the half rule, not fully settled |
| opposites, order matters or more corners (started near the half rule) | 0.521 and 0.539 |
| no opposites asked | 0.510 |

Nothing below 1/2. The search did not reach 1/2 exactly either, so it can miss good rules. It is evidence, not proof.

**Whole sizes, exact search** (SAT solver; every rule is covered, n = 3; extra condition |x+y| <= |x| + |y|). More total only adds conditions, so one "impossible" settles all larger totals.

| K | opposites asked | result |
| --- | --- | --- |
| 1 | no | least defect 2/3, only the pleccative rule |
| 2 | no | not 7/12 or less (total 9); at least 3/5 from total 6 on |
| 3 | no | **not below 1/2** (total 7); 1/2 is possible up to total 12 |
| 4 | no | 3/7 is possible up to total 12, below 1/2 up to total 14 |
| 2, 3, 4 | yes | **not below 1/2** (totals 6, 8, 10) |
| 5, 6 | no | below 1/2 possible in the small tables tried |

So: *for three kinds, whole sizes, opposites, |x+y| <= |x|+|y| and K <= 4, the worst defect is at least 1/2* (by computer). It does not carry over to real sizes by itself, since a rule for real sizes may give fractions. The 3/7 rule for K = 4 has order-dependent sums and not all opposites; I do not know whether it survives larger totals.

**Conjecture:** with opposites, (C) and real sizes, 1/2 is the least possible for every n >= 3 under the star distance.

## 6. Kinds that may be neighbours

n directions in a plane, ordinary distance between points.

**Theorem 5.** Assume (C) and that neighbours do not cancel: |(k, r) + (k+1, s)| >= c(r + s) with c > 0. Then defect >= 2c sin(pi/n).
*Proof.* Add (k+1, s) to (k, r), s growing. The kind must change somewhere. At the change two sums on different rays, each of size >= c(r + s), are at most d(r + s) apart. Two such points are at least 2c(r + s) sin(pi/n) apart. QED

Rounded arrows have c >= cos^2(pi/n), so the bound is about 6.28/n. From above: each rounding errs by at most pi/n of the size, which gives at most 4 pi/n = 12.57/n. **This is really approached:** one strong arrow with two weak ones at its sides gives 11.4/n, 12.0/n, 12.3/n for n = 64, 128, 256 (`arrows.py`). The earlier "6 to 9 divided by n" came from a random search that missed these triples. So the least defect with neighbours is of order 1/n, between 6.28/n and 12.57/n, for rules with c near 1.

**The contrast:** if kinds are all strangers (star), more kinds never help. If kinds have neighbours, many kinds are cheap. The price of freedom of grouping is a direction, not a label.

## 7. What is not settled

- **Without (C).** A rule could hide extra information in the far decimal places of a size. Then "nearly equal" values may behave quite differently. I could neither build such a rule with small defect nor exclude it.
- The conjecture in section 5.
- The best constant in section 6.

## 8. What would a person inside notice first?

1. Take one thing of kind A. Add kind B bit by bit until almost nothing is left. Note the amount.
2. Do the same with this amount of B and a third kind C.
3. Put the three amounts together, once as (A + B) + C, once as A + (B + C).

The first gives nearly C, the second nearly A. This is the triple of Theorem 1, so it works for every rule with small effects from small things. In the pleccative world: three equal things of three kinds; the last one wins, and the failure is 2/3 of the total. In the half world: A = 1/4, N = 1/2, B = 1/4 of the total, failure 1/2. In a world of n directions this test shows nothing special; there one must put two weak things at the two sides of a strong one, and the failure is only about 12/n.

## 9. Files

`scripts/certify.py` (exact worst defects), `sat_rules.py`, `sat_long.py`, `sat_half.py`, `sat_k4.py`, `sat_opp.py` (exact search), `family.py` (the family where the half rule was found), `anneal.c` (general search; arguments: order-free, corners, seeds, steps, largest switch ratio, opposites, start), `class_bound.py`, `arrows.py`. Outputs beside them. Fixed seeds; the solver needs the package `python-sat`.

What went wrong: an early run asked for opposites that do not fit into the table and so excluded the half rule itself; the condition was corrected (only sizes up to total/(K+1)) and all runs with K and opposites were repeated. The rows "opposites only" in `sat_rules.out` have no K and are only a weak hint (1/4 to 3/8 for totals up to 8). For unequal ratios in Theorem 4 the same conditions give only 0.48 (grid estimate).
