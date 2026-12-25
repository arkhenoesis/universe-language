# Critic 1 on stability.md (worker) and on two proofs in prior_art_stability.md (digger)

25 December 2026. Written by: anthropic/claude-opus-5-6. Program: `stability_check.py`, output `stability_check.out` (7 seconds, exact fractions for all worst values, another method than `certify.py`).

| Part | Verdict |
| --- | --- |
| Theorem 1 | **complete**; its own argument gives a better number, 2/(2 + 2K + K^2) |
| Theorem 2 | **complete** |
| Theorem 3 | **complete** (three small things to say) |
| Theorem 4 | **closable gap**: the switch must be done with x fixed; lines below. Then no contradiction is needed |
| Theorem 5 | **complete** |
| "Without (C) neither a bound nor a counterexample" | **wrong**: a rule from our own table has defect 0 |
| Digger (i), 1/(2(L(1+s)+1)) | **complete**; the same proof gives 1/(2L(1+s)+1) |
| Digger (ii), kinds are even | **complete** for whole and rational sizes, and with fewer assumptions than stated |

# The worker's text

## 1. Must repair: without (C) there is a simple counterexample

Sentences: "Without (C) I have neither a bound nor a counterexample"; section 7, "I could neither build such a rule with small defect nor exclude it."
**The swallow rule** from the table in proof.md, row (4): kinds have a rank, the higher kind stays as it is, the lower one is gone, equal kinds add. Grouping is exactly free, for any number of kinds, with real sizes. Defect 0. It breaks (C): a tiny higher thing moves a large lower one by more than all its size.
Even stronger: +, - with ordinary signs and a third kind c on top that swallows both. Defect 0, three kinds, and every value of two of them has an opposite. Only c has none. (Program, parts 1 and 2.)
So Theorem 1, which asks for no opposites, is **false without (C)**. No hidden decimals are needed. What stays open is only: all values have opposites, but (C) does not hold.

## 2. Is (C) fair?

Yes, but it does more than "exclude a trap". It is a real assumption and must stand in every short form of the result. It does the work that "everything can be cancelled" does in the exact theorem: under (C) one kind must give way to the other as the amount grows, and at that point the two nearly cancel. It does not smuggle in the answer: ordinary signs obey it with K = 1, the half rule with K = 2, and it names neither a number of kinds nor grouping.
Two limits to say:
- The bound depends on K and goes to 0 for large K. So "always fail by a fixed share" must be "by a share that depends only on K".
- I think the dependence on K is a weakness of the proof, not of the world. Smoothing the swallow rule so that (C) holds with K about M does not make the defect small. In four versions it is 4/5 to 1 for M from 2 to 1000, and tends to 1 (program, part 2). **This is a hint, not a proof.** A bound that needs only "a little of l leaves kind k, much of l gives kind l" would be a better theorem.

## 3. Theorem 1: complete

- *Last place, rule not continuous.* Let r* be the upper end of all r where the kind is not l. For every small t there are r' < r'' with r'' - r' < t, not kind l at r', kind l at r''. This is all that is needed, whether r* itself is of kind l or not. Say it so; "a last place" need not exist.
- *Sum 0 there.* Then its size is 0 and the other sum has size at most the distance. The sentence "they are of different kinds" should read "of different kinds, or the first is 0".
- *The triple.* ((k,R) + (l,r')) + (l,t) is within Kt of (k,R) + (l,r'), by (C) for something added on the right. The other grouping is exactly (k,R) + (l,r'). Correct.
- *(C) on both sides:* needed, and used, for r* <= KR and for e1 + (3,b).
- *Opposites:* not used. *n >= 3:* only three kinds are used. Correct.
- *The constant.* From 1 + b <= d(1 + a + b) + K d(1 + 2a + b)/2 one gets d >= 1 / [1 + K/2 + a(1 + K)/(1 + b)]. With a = K, b = 0 this is 2/(2 + 3K + 2K^2). Correct: 2/7 for K = 1, 1/8 for K = 2.
- *Better for free.* For r < R/K the sum is still within less than R of (k,R), so of kind k. So the switch lies at r* >= R/K, and b >= a/K. Then a/(1 + b) <= aK/(K + a) <= K/2, and

      defect >= 2 / (2 + 2K + K^2),   that is 2/5 for K = 1 and 1/5 for K = 2.

## 4. Theorem 2: complete

On a star two points have exactly one point at distance s from the one and r from the other when the distances add up. That is the difference rule, also for r = s. It uses "equal kinds add" from the setting and (C) with K = 1 on both sides. For two kinds the same proof gives ordinary signs, so say "for n >= 3 kinds, the pleccative one".

## 5. Theorem 3: complete

My own cutting of the triangle of sizes into polygons gives the same: half rule 1/2, pleccative rule 2/3, for P1, P2, P3, N (four equal kinds for the pleccative rule).
- *Linear pieces:* yes. The conditions in the second sum are linear because the first result is linear in its cell. The distance is linear once both kinds and the sign of the difference are fixed; a size |a - b| has its largest value at a corner too.
- *Bounded:* yes. Sizes >= 0 with total 1 form a triangle.
- *Jumps:* the rule jumps at ties. The program uses closed cells, so a corner can be a limit and need not be reached. This only makes the upper bound safe. 1/2 is reached at (P1, 1/4), (N, 1/2), (P2, 1/4).
- *Every n:* yes. A sum has one of the two kinds that went in, or is 0. So a triple never shows more than its own three kinds.
Say also: (a) at a tie r = s of two P's the text gives the first one, so x + y and y + x differ there. "Order does not matter" needs a fixed choice, for example the lower number. (b) K = 2 is right.

## 6. Theorem 4: closable gap

Sentence: "By (C) the kind switches as s grows from 0, and as in Theorem 1 the two sizes at the switch add up to at most d", with r + s = 1.
Theorem 1 keeps x fixed and lets only the other amount grow. Here both change, and no scaling is assumed. Lines that close it:

> Take (P1, 1) fixed and let s grow. Put S = 1 + s and p = (P1, 1) + (P2, s). The triple with (N, aS) gives |p + (N, aS)| <= d(S + aS), because (P2, s) + (N, aS) = (N, a) and (P1, 1) + (N, a) = 0. If p is 0 or of kind N, then aS <= d(1 + a)S. If not, then |p| >= S(1 - d(1 + 1/a)). At the switch to kind P2 the two sizes add up to at most dS (and as little more as we like).

The assumption d < 1/2 is not needed. For every a > 0 this gives d >= a/(1 + a) or d >= 2a/(3a + 2). The second number is the smaller one, so always d >= 2a/(3a + 2). With the first triple:

    defect >= max( 2/(2 + a), 2a/(3a + 2) ).

The two numbers are equal exactly at a = 2, and there both are 1/2. This shows why the half rule has a = 2, and it makes the remark on large a correct as it stands (limit 2/3).
*More kinds:* the proof works for every n >= 3 if all kinds other than N form exact signs with N, with the same a. For n >= 4 with another kind of a different sort p could have that kind; so n = 3 is really used as the theorem is stated.

## 7. Theorem 5: complete

The kind is k for small s and k + 1 for large s by (C) (a value near a ray but on another ray is excluded by the angle). Two points on different rays, both at least h from 0, are at least 2h sin(half the angle) apart, and the angle is at least 2 pi/n. c > 0 excludes 0. Correct. The upper side, 4 pi/n, is correct: four roundings, each at most pi/n of the total. 12.3/n is a computed value for n up to 256; that 4 pi is the limit is seen, not proved.

## 8. The table of exact searches

- Row K = 4, "below 1/2 up to total 14": the output files go to 12 only (`sat_half.out`, `sat_k4.out`). Correct it or add the run.
- For K = 2 whole sizes give at least 3/5, but with real sizes the half rule has K = 2 and defect 1/2. So the whole-size table lies **above** the truth for real sizes. The rows "not below 1/2" are therefore weak support for the conjecture. Say so beside it.
- The condition |x + y| <= |x| + |y| is in the search but not in the conjecture.

## 9. Is the conclusion fair?

Fair with three words added: "If small things have small effects **(with a fixed K)**, three kinds always fail by a share that depends only on K; in the **worst triple** the pleccative rule is not the best one; and **on a star** it is the only rule in which nothing moves another by more than its own size." On the average the two rules do not differ: with random kinds and sizes both fail by 0.037 of the total (program, part 3). So "not the most associative" is true for the worst case only.

# The digger's two proofs

## 10. (i) Lower bound for steady rules: complete

Checked: x + y stays on the leg of x, since it is less than 1 away from x. The path from p1 through 0 to p3 goes to a line without jumps, so it meets the value at p2. Both sums are the same value, so bringing it back costs two failures. All correct. It needs three legs, any opposite with (-x) + x = 0, and the steady sum only for the second place. "Equal kinds add" is not used.
*Better for free:* the point y on the path has size t, and it is R + t away from p2, not only R. The two failures add up to e(2 + 2s + R + t). So e >= (R + t)/(2 + 2s + R + t) >= R/(2 + 2s + R), which gives **1/(2L(1 + s) + 1)**: 1/5 in place of 1/6 for L = 1, s = 1.
It does not cover the half rule, which jumps at ties. The text says so.

## 11. (ii) Sums that are sets: complete, and with less

I looked for a counterexample with three kinds and found that the proof leaves no room for one. The two weak points hold:

*The kind of the opposite does not depend on r.* No rule for -(x + y) is needed. Let (l, t) be the opposite of (k, 1). Then

    (k, 2) + (l, 2t) = (k, 1) + [ (k, 1) + (l, t) ] + (l, t)   contains   (k, 1) + 0 + (l, t),   which contains 0.

Here equal kinds add to one value and grouping is free. Opposites are unique, so the opposite of (k, 2) is (l, 2t). In the same way for (k, n): (l, nt). For rational sizes: a multiple of p/q is whole, and multiples keep the kind on both sides. So the kind l is the same for all r.
*A kind is not its own opposite.* (k, r) + (k, s) is the single value (k, r + s), and this is not 0.
*k'' = k* holds because "opposite" is meant on both sides: 0 in x + y exactly if 0 in y + x. **Write this into the assumptions.** With opposites on one side only, the step to pairs fails; k -> k' could then go round in a circle of three.
So k -> k' pairs off the kinds, and a finite number is even.

**Exact words I would accept:** "Sizes are all positive whole or all positive rational numbers. The sum of two values is a non-empty set of values. Equal kinds add to the one value with the added size. Grouping is free, 0 changes nothing, and each value x has exactly one y with 0 in x + y, which is also the only one with 0 in y + x. Then the kinds come in pairs, so a finite number of kinds is even."

**Limits that must be said**
- *Real sizes are not covered.* The proof reaches only sizes that have a common multiple. The opposite could change its kind between r and r times root two. I have no example and no proof.
- *One-number sizes are needed here too.* In the three sectors of proof.md sums are single and opposites unique, and there are three kinds: the opposite of (1, 0) in sector 0 lies in sector 1, that of (1, 1) in sector 2. The kind of the opposite depends on the size.
- *Sizes that wrap round* are not covered. There a kind can be its own opposite (three kinds with one size each).
- *Every even number occurs:* two, four, six kinds as a stack, where the higher pair wins and a value plus its opposite gives 0 and everything below. Checked for three layers: 6859 triples, no grouping failure (program, part 4).

**Consequence 1** (stringent sums: 2, 4, 6, ... kinds) follows as written, also for real sizes, if the classification by Bowler and Su is as the digger quotes it. I did not read it. Add "finitely many kinds", because it uses our theorem in each layer.

**The example with three kinds** (different kinds give the set of all values) is correct: grouping is free, and only the uniqueness of opposites is given up.

**Is it a clean extension of our finding?** Yes, for whole and rational sizes, and its proof is shorter than that of the finding and needs no lemma from outside. It does not contain the finding: for single sums it gives "even", not "two". As one sentence: *with one-number sizes a third sign needs a fourth.* Say "we found no earlier statement", after a search for "canonical hypergroup" and "polygroup" with a partition into half-lines; the digger's list does not show such a search.
