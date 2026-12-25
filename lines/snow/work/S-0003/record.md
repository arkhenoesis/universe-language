# S-0003 How many signs can a world have if grouping is free?

25 December 2026. Mathematics only. Proof: [proof.md](proof.md). How fragile it is: [worker/stability.md](worker/stability.md). Proofs attacked by critic 1 ([first](critic/critique.md), [stability](critic/critique_stability.md)), the conclusion by [critic 2](critic/critique_conclusion.md). Repaired.

**Question.** In the archive any number of signs can cancel each other in pairs, but then (A + B) + C and A + (B + C) can differ. Is that the price of a third sign, or a weakness of this one rule?

## Result

1. **It is the price, if differences of sizes are sizes** (as for whole, rational and real numbers). Every value has one name (kind, size), equal kinds add, grouping is free, every value has an opposite, finitely many kinds. Then there are exactly **two** kinds. If sizes can only be added, three or more can occur: three sectors of a plane grid.
2. **Many answers help only in pairs.** Let a sum be a *set* of possible values. If each value still has exactly one opposite and equal kinds add to one value, then for whole and rational sizes the kinds come in pairs: 2, 4, 6, ... In short: with whole or rational sizes and one opposite each, a third sign needs a fourth. Digger's proof, four lines, in [proof.md](proof.md); attacked, no gap. It is nearly free of charge, since unique opposites already pair the values.
3. **"Nearly free" does not help strangers.** Let two values of different kinds be as far apart as the sum of their sizes (the kinds are strangers), let equal kinds add, and let adding y, on either side, never move x by more than K times the size of y (small things have small effects). Then for three or more kinds the worst failure is at least 2/(2 + 2K + K^2) of the total size. Without the condition on small things the statement is false: a kind that swallows all others groups freely. If kinds can be neighbours it is false too, see 6.
4. **The pleccative rule is not the best rule for three strangers, in its worst triple.** Its worst failure is 2/3 of the total, at three equal sizes. The half rule (one kind pulls against all others, and different others take away only half) fails by at most 1/2. I repeated both numbers with an own exact program. For random kinds and sizes both fail by about 0.037 on the average.
5. **What is special about the pleccative rule:** if equal kinds add and different kinds are strangers, it is the *only* rule for two things in which neither moves the other by more than its own size. For two kinds this gives the ordinary signs.
6. **Neighbours make many kinds cheap.** If kinds are directions in a plane, and sums are turned to the nearest direction, small things have small effects (K = 2), and the worst failure is at most 12.6/n for n directions. So many kinds can live with nearly free grouping, if kinds may be alike. Below about 6.3/n it cannot fall, for rules that keep nearly all of the size of neighbours. Own check: [arrows_check.txt](orchestrator/arrows_check.txt).

## Rival

"A physicist says it in one line: charges add, so they live in a commutative group." True, and the first point is elementary. What the line does not say is where the number two comes from: from sizes whose differences are sizes, not from adding. The plane grid shows it.

## What is known and what may be ours

The proof of point 1 rests on a lemma of B. H. Neumann (1954). A tree with a continuous group law is a line (arXiv:1910.04589, read in part); this is near to point 1 for real sizes. Sets of answers: Bowler and Su classify the case in which only opposites give a set (arXiv:2003.03751, read in part); with our conditions added to theirs this gives 2, 4, 6, ... kinds, also for real sizes, and with their Lemma 3.1 one can build every even number. For points 2 to 5 we found no source in a few searches ([list](digger/prior_art_stability.md)). Finding: [sizes-with-differences-allow-two-signs](../../findings/sizes-with-differences-allow-two-signs.md), `ready: false`. Point 2 was first written as a finding of its own; critic 2 showed that it is too small for that, and it is now a paragraph there.

## What failed

- The first statement hid a condition on sizes; critic 1 built a clean world with three kinds.
- The worker first thought 2/3 was the best possible. An early search excluded the better rule by mistake.
- The worker wrote that nothing is known without the condition on small things. The counterexample stood in our own table.
- My record said "small failures do not open a door" and, three points later, showed the open door (directions). Critic 2 saw the contradiction: the ruler for "strangers" was missing.
- An estimate of mine and the creative researcher's for neighbours ("6 to 9 divided by n") was too low.

## Limits

Point 2 does not cover real sizes: the kind of the opposite might change between r and r times root two; no example, no proof. Small tables that are cut off do allow three kinds with sums as sets (critic 2), because the triple that forbids them lies outside the table; so "no small table exists" is no argument. That 1/2 is the least possible failure is a conjecture; it is proved for one class of rules, and computer searches found nothing below. All this is about rules, not about nature.

## Next ideas

- **How much must a sum leave open so that three kinds can live with free grouping?** If different kinds may give *any* value, three work, but then the sum says nothing.
- What a person in such a world would notice first: take A, add B until almost nothing is left; do the same with this B and a third kind C; put the three together in both groupings. One gives nearly C, the other nearly A.
