# Critique of S-0008: Theorems 1 and 2, the odds proof, the plan

25 December 2026. Critic 1. Written by: anthropic/claude-opus-5-6. Checks: [check8.py](check8.py), [check8.out](check8.out).

| Part | Verdict |
| --- | --- |
| Theorem 1 | **complete**; it proves more than it says; the ruler must be named |
| Theorem 2 | **one closable gap** (division of a cancelling pair), lines below |
| "A rest of one partner" | **complete** |
| Odds, three poles | **complete**, and sharper than stated |
| Plan | **lock after four changes** |

## Theorem 1

- **Lemma, free order?** Not used. A(r+nd) is split as A(nd) + A r, and C s always goes on the right. Good. It does use the reach on the *other* side: A r is the thing that moves C(ns). So the condition for y + x is needed, not only for x + y.
- **r > f(C s):** right. It excludes z = 0 (distance r) and z of another kind (distance more than r). With own units read r as its length.
- **z of size exactly r:** covered. The lemma says r' < r strictly; d = 0 is allowed in its proof (A r stays in A r + C(ns), which runs away).
- **Real sizes:** right, if differences of sizes are sizes. **Infinitely many kinds:** right with the ruler r + s.
- **Which ruler?** Only one property is used: *the distance from K t to everything that is not of kind K goes to infinity with t.* The ruler inside one kind does not matter at all. **The property is essential:** arrows in the plane, kind = direction, ordinary addition, straight-line distance: infinitely many kinds, all have opposites, and y moves x by |y| only. There other kinds come arbitrarily near.
- **It proves more.** The proof uses one single cancelling pair 0 in C s + D s'. So: *with finite reach and a third kind, nothing ever cancels.* "Each value has an opposite" can be weakened to "some value has one".
- **Words.** "Some fixed *small* thing" is not proved. The thing with endless reach is C s or one of the A r. Say "some fixed thing".

## Theorem 2

Steps checked: a kind with two partners exists (three points, each with a line); multiples of a cancelling pair cancel (this needs free order); common multiples exist for whole and rational sizes, **not for real ones**; suprema need not be reached, "near" is enough.

- **Case 1, e = B u, and the left case:** complete, with any units.
- **Gap, case e = A u (medium).** "By cancelling, C(c - cu/p)" divides the pair A p, C c by p/u. Only multiples are allowed, not parts; and cu/p need not be a size.
  *Close it:* (whole sizes; clear denominators first) take everything p times. A(pu) + C(pc) contains B(pb). The pair taken u times gives 0 in A(pu) + C(uc). As u < p, A(pu) + C(pc) also contains C(pc - uc). Distance pb + pc - uc, total pu + pc. With u/p -> 0 and p/c bounded by R_C the quotient tends to at least 1 + b/c. The mirror case e' = A u' the same way.
- **Case e = B u, u >= b:** write the step: A(2p) + B b contains A p + B u = (A p + B b) + B(u - b), which contains B(2u - b). For u = b it is trivial.
- "Openness at least 1" is about a supremum. Do not write that some pair reaches it.

## Odds

- Right. g + pq > 0 makes B a fractional linear function of A; t0 is not a pole because g > 0; the weights B(a), A(b) and (l_b - l_a)/(b - a) - 1 are right.
- It uses only that the products of size 1 have no negative weights.
- **Sharper.** For poles x < m < y the weights of 0 obey (y-x) g_xy = (m-x) g_xm + (y-m) g_my. The outer one is <= 0, so with g >= 0 **all three vanish**. So as soon as two of the three pairs cancel, there is a contradiction, and the text's case split is not needed.
- **One pair can cancel:** AB = (1+A+B)/3 and C swallows A and B (AC = C, BC = C). Exact grouping in 2197 of 2197 triples, no negative weight. Three kinds with chances exist; C has no opposite. So in O the words "**every** value can cancel" carry the whole weight. This is unlike Theorem 1, where one pair is enough.

## The plan

Statement O is the right next question: sets are settled for three kinds, and O decides if a third sign has a price or is impossible. Change before the lock:

1. **O and the search do not meet.** O speaks of any finite list of answers; the search stops at size 3. "Nothing found" then supports only "no table with answers up to 3". Write that sentence into the plan now.
2. **"Cheapest" has no measure.** If R wins you want the least price. Define it before the lock (for example the least chance that x + y is not an ordinary answer), or drop the word.
3. **What is a hit?** A table up to a cut is not a world. Fix the proof of grouping for all sizes in advance: give A, B, C as functions on a curve. Then grouping is automatic, and only the signs of the weights are left to check, for **all** sizes, not only for size 1.
4. **Plant the right cases.** The swallowing table above must be found when only one pair has to cancel. The three-pole table with a negative weight must be found when that is allowed.

Stopping rule: fair with change 1. Three hours is fine. Add: a numerical hit that cannot be made exact is written as "open", not as R.

**My own failed try.** I searched rival R for answers up to size 2 with three simple poles, twice. The search could not pass its test, because my planted table was not of the searched form. I deleted it. It is evidence for nothing.

## Words I would accept

- "If sums are sets with free grouping, some value has an opposite and there is a third kind, then some fixed value can move others without bound. This holds when distances between kinds grow with size."
- "For exactly three kinds, whole or rational sizes, free grouping and order, and an opposite for each value, the openness is at least 1, and 1 is reached by 'a rest of one partner'."
- Four or more kinds, real sizes in Theorem 2, and sizes alone: tables or nothing. Not proved.
