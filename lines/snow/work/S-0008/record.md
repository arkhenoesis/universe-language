# S-0008 What must a sum leave open so that three signs can live together?

25 December 2026. Mathematics. Proofs: [worker/hand_proofs.md](worker/hand_proofs.md), sections N1 to N9. Attacked by critic 1 ([first](critic/critique.md), [new parts](critic/critique_new.md), [plan, N7, N8](critic/critique_plan3.md), [ends](critic/critique_two_ends.md)); the digger's part by [critic 2](critic/critique_digger.md). Own checks: [own_check.md](orchestrator/own_check.md), [rest_rule.txt](orchestrator/rest_rule.txt).

**State of this text: the part on sets is complete and was [attacked by critic 2](critic/critique_conclusion.md), who read N3 as a second reader and found no gap; the words were repaired. The part on odds is open: the changed search program found 12 of 12 planted tables it had not seen, but the new plan is not written, attacked or locked, and no free search has run.**

**Question.** S-0003: if every sum has one answer, equal kinds add, grouping is free and every value has an opposite, there are exactly two kinds (for finitely many kinds, and sizes whose differences are sizes). Let a sum have several answers. How open must it be so that three kinds can live?

## Result: sums that are sets

Values are 0 or (kind, size). A sum is a set of answers. Equal kinds add to one answer, grouping is free, 0 changes nothing, each value has at least one opposite, that is, a partner whose sum with it can be 0. *Openness* of a world: take the greatest distance of two answers of x + y, divided by |x| + |y|, and of all these the largest. Distance of different kinds = sum of the sizes, of equal kinds = the difference, from 0 = the size.

1. **If what is large keeps its kind, there are exactly two kinds.** "Keeps its kind": for each fixed y and each kind, all answers of x + y and of y + x are of the kind of x as soon as x is large enough. The difference of two different sizes must be a size. Any number of kinds, no ruler needed (N1).
2. **From three kinds on, some sum is as open as can be.** Finitely many kinds, whole or rational sizes, free order: openness at least 1. So for some sums two answers lie as far apart as all that was put in, or as nearly as you like (N3).
3. **This is reached,** by a simple rule for any number of kinds: *two different kinds give nothing, or any part of one of them, the whole included* (A3 + B2 can be 0, A1, A2, A3, B1 or B2). So the least openness is 0 for two kinds and exactly 1 for every finite number from three on.
4. **With exactly three kinds, cancelling says little about sizes:** the difference of two sizes that can cancel has no bound (critic 2; whole, rational and real sizes).
5. **The condition "equal kinds add" carries this.** Without it three kinds can live even with single answers (S-0003: the whole numbers sorted into three lists). If one also asks that what is large keeps its kind, any number of kinds can live with an openness as small as you like (critic 1): higher levels win, and inside a level things add on a clock.
6. **"Finitely many" is needed too:** points of a grid, with direction as kind and greatest common divisor as size, have endlessly many kinds and single answers.

In plain words: a third sign is possible, but then in some sums two possible answers lie as far apart as all that was put in, or nearly so. In the simplest such world (point 3) a meeting can end in any part of one partner; there one can say what is impossible, but keep no accounts. Other worlds with three signs can keep a part of the accounts, for example odd and even. Critic 2's example, for any whole m from 2 on: two different kinds give every value of any kind whose size is at most the total and leaves the same remainder as the total when divided by m. It groups freely (repeated by me), and the remainder is kept exactly. Its openness is 2.

## Result: sums with odds

Finitely many kinds, whole sizes, equal kinds surely add, free order, finite lists of answers with chances, grouping keeps the chances, no answer is larger than the total, every value can cancel. **Statement O: then there are at most two kinds.** Not settled. All that follows is for exactly three kinds; for four or more we have nothing. The values can be read as functions on a curve; a pole is a place where a function becomes endless. By hand:
- O is true for three kinds with equal rights (N5), and if each kind has its poles at its own place (N5).
- Every such world keeps one number per kind on the average, not all 0. This is like a charge, but two kinds that cancel can both have a plus (see "What failed"). Two of one sign against one of the other, none 0, is impossible, for a curve in one piece with a smooth point where all kinds are 1 (N7).
- On a line with three simple poles at three different places every kind must share its poles (N8).
- Larger products have no negative chances by themselves if the three basic ones have none (critic 1; repeated by me).
- Without "every value can cancel" three kinds exist: AB = (1 + A + B)/3, and C swallows A and B.
- Open: the kept numbers all of one sign, or one of them 0; a curve in several pieces; a corner at the point where all kinds are 1; four or more kinds.

## Rival

"This is the old theorem on ends of groups" (a group with finitely many ends has at most two). **Partly right.** For single answers and whole sizes point 1 is a case of it. For several answers within one fixed distance, with whole sizes, finitely many kinds and finite reach, it follows with a short step from a printed theorem (Álvarez López and Candel, arXiv:1406.1746). For a spread that grows with what is added, for the bound 1, and for the rule of point 3 we found no source ([prior_art_two_ends.md](digger/prior_art_two_ends.md)). Older papers on hypergroups are badly covered by open search.

## What failed

- The first proof of point 2 divided a cancelling pair, but only multiples are allowed. Repaired, then replaced by a shorter one.
- "All of one sign cannot cancel": wrong. AB = (9/10)A^2 + (1/20)B^2 + 1/20 cancels and keeps +9 and +8 on the average.
- "Who lives with three signs cannot keep accounts": wrong as a law, see the example of critic 2.
- The hope that the bound 1 holds without "equal kinds add": wrong, point 5.
- **The locked search did not start.** Two of eight planted tests failed: one asked for something impossible, the other showed that the climb cannot find a planted table (0 of 20). The method was changed once; it now finds all planted tables it was tested on. No free start was run.

## Limits

An invented list of conditions. It does not say that nature has such sums. Real sizes are open for point 2. All roles are the same model.
