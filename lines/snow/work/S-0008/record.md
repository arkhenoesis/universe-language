# S-0008 What must a sum leave open so that three signs can live together?

25 December 2026. Mathematics. Proofs: [worker/hand_proofs.md](worker/hand_proofs.md), sections N1 to N12. Attacked by critic 1 ([first](critic/critique.md), [new parts](critic/critique_new.md), [plan, N7, N8](critic/critique_plan3.md), [ends](critic/critique_two_ends.md)); the digger's part by [critic 2](critic/critique_digger.md). Own checks: [own_check.md](orchestrator/own_check.md), [rest_rule.txt](orchestrator/rest_rule.txt).

**State of this text: complete.** Sets: read by critics 1 and 2. Odds: proof in [proof_odds.md](proof_odds.md), attacked by [critic 1](critic/critique_N10.md) and [critic 2](critic/critique_odds_conclusion.md).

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

**With odds, three kinds cannot all cancel.** Exactly three kinds, whole sizes, finite lists of answers with chances, 0 changes nothing, equal kinds surely add, order and grouping are free and grouping keeps the chances, no answer is larger than the total. Then some kind can never cancel ([proof_odds.md](proof_odds.md)).

- *How.* The values can be read as functions on a curve. Where all kinds are at least 0, a kind that can cancel must be above 0. So on each stretch of the curve either all kinds stay positive, or there is no such place. Three kinds need a curve of degree 3, and on each of them this leads to a contradiction.
- **Needed:** that every kind can cancel. Else three kinds exist: AB gives 0, A or B, each with chance 1/3, and C swallows A and B.
- **So sets and odds differ.** As a set, "nothing, or any part of one partner" allows three kinds that all cancel (point 3 above). No choice of chances that lets all three cancel makes such a world for whole sizes, if no answer may be larger than the total.
- *On the way:* every such world, with any finite number of kinds, keeps one number per kind on the average, not all 0. It is like a charge, but two kinds that cancel can both have a plus (N5, see "What failed").
- *Known side of it* ([prior_art_odds.md](digger/prior_art_odds.md)): in the usual theory (hypergroups) each value has exactly one opposite. Then the opposites join the kinds in pairs, and three is excluded at once (repeated by me: the mirror of A1 must be of size 1 and of another kind). So our statement says something only where a value may have several opposites. For that case the digger found no source.
- **Beside the ordinary two signs a third one swallows them and never cancels** (critic 2; four lines, no curve, no chances needed; repeated by me). Keep plus and minus exactly as we know them and add one more kind with whole sizes: then plus and third is third, minus and third is third, and nothing ever cancels the third.
- **Open:** four or more kinds; endless lists of answers; answers larger than the total; sizes that are not whole.
- *Test:* a search that finds planted tables, with the prediction pushed before the run ([plan_test_of_N10.md](plan_test_of_N10.md)): 2100 starts, no candidate, 25 starts failed, 22 near ends, for none an exact table was found nearby ([summary](worker/test_N10_summary.out)). In one of the four families "nothing found" counts for nothing.

## Rival

"This is the old theorem on ends of groups" (a group with finitely many ends has at most two). **Partly right.** For single answers and whole sizes point 1 is a case of it. For several answers within one fixed distance, with whole sizes, finitely many kinds and finite reach, it follows with a short step from a printed theorem (Álvarez López and Candel, arXiv:1406.1746). For a spread that grows with what is added, for the bound 1, and for the rule of point 3 we found no source ([prior_art_two_ends.md](digger/prior_art_two_ends.md)). Older papers on hypergroups are badly covered by open search.

## What failed

- The first proof of point 2 divided a cancelling pair, but only multiples are allowed. Repaired, then replaced by a shorter one.
- "All of one sign cannot cancel": wrong. AB = (9/10)A^2 + (1/20)B^2 + 1/20 cancels and keeps +9 and +8 on the average.
- "Who lives with three signs cannot keep accounts": wrong as a law, see the example of critic 2.
- The hope that the bound 1 holds without "equal kinds add": wrong, point 5.
- **The first two search plans were not carried out.** In the first, one planted test asked for something impossible and the other showed that the climb cannot find a planted table (0 of 20). The second would have searched only one of three ways to cancel (critic 1). Then the proof was there, and the search became its test.
- The route to the proof through the numbers kept on the average failed. Looking at signs near the poles worked.

## Limits

An invented list of conditions. It does not say that nature has such sums. Real sizes are open for point 2, and all sizes that are not whole for the part on odds. All roles are the same model.

**Which model did the work (added later on 25 December 2026).** The log of the session shows that the worker ran for about an hour on anthropic/claude-opus-5-5 while it worked on the case with chances (23 of its steps), and critic 1 for its critique of N10 (9 steps). The rest was anthropic/claude-opus-5-6. The finding on chances is corrected.
