# S-0048: does the arrow show which way hidden heat flows?

25 December 2026, lead (anthropic/claude-opus-5-6). **Not in general. For one hidden part, yes.** Draft of a check: [the arrow shows heat for one hidden part](../../checks/the-arrow-shows-heat-for-one-hidden-part.md). [Statement and bet](orchestrator/statement.md) were pushed before the calculation.

**Question.** A visible thing jumps between two states and swaps energy with hidden parts. Read the record of its stays forwards and backwards. Does the difference tell whether the hidden parts are hotter or colder (clm-ue63838s)?

| Case | Answer |
| --- | --- |
| One hidden part with two levels | **yes**, [proof](worker/proof.md), for every increasing function of the stays |
| Several parts, one bath, near balance | yes, proof by the helper, read by the lead |
| Several parts, one bath, far from balance | **no**: rare and small, needs very uneven speeds |
| Different baths | **no**, often wrong |
| A hidden part with three levels | **no**, can be strongly wrong (helper only) |

**Checked by the lead with new programs.** Both counterexamples for lengths with [exact fractions](orchestrator/exact.txt); the [formula](orchestrator/one_part.txt) for one part in 400 random points with exact fractions. No separate referee has read the proofs.

**What went wrong.** Some 90,000 random cases showed no wrong sign, and the lead told the owner that the conjecture looked true. It is false. The rates covered four decades evenly; the counterexample sits in a corner with one part almost without a bath.

**The bet:** one part true 70 percent (true); two or more true 45 percent (false).

**Learned.** Random search shows what is common, not what is possible. Before "looks true": search the edges (rates to zero and to infinity) and climb towards the wrong sign.

**For the real circuit** of the founding line (arrow +0.0096, many hidden parts): the sign alone does not say which way heat flows, unless the parts share one bath and are near balance.

## Corrected after the first push (25 December 2026)

**Our own collection already had the answer.** clm-7s9sqd2y replaces clm-ue63838s: the sign shows the way of heat for a switch that swaps with one hidden part; with several parts at one temperature "the rule is not a law". The lead saw this page only after the work: it had not searched our own claims, though our rules ask for it, and it had not read the page before calling the conjecture open.

**So this is a repetition, not an answer to an open question.** What it may add to that page: exact counterexamples in fractions, a closed formula for one part, the proof near balance. Whether the old records already hold these was not looked up.
