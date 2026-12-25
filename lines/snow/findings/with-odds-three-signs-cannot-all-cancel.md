---
title: "If equal signs add, grouping is free and the answers of a sum have chances and are never larger than the total, three signs cannot all cancel"
type: "argument"
result: "positive"
ready: false
assumes: []
depends: []
corrects: []
answers: []
evidence: ["work/S-0008/proof_odds.md", "work/S-0008/record.md", "work/S-0008/worker/hand_proofs.md", "work/S-0008/orchestrator/own_check.md", "work/S-0008/critic/critique_N10.md", "work/S-0008/critic/critique_odds_conclusion.md", "work/S-0008/critic/check_odds.py", "work/S-0008/critic/check_odds.out", "work/S-0008/critic/critique_plan3.md", "work/S-0008/critic/critique_plan4.md", "work/S-0008/plan_test_of_N10.md", "work/S-0008/worker/test_N10.py", "work/S-0008/worker/test_N10_summary.out", "work/S-0008/digger/prior_art_odds.md", "work/S-0012/orchestrator/swallow.md", "work/S-0012/critic/critique_swallow.md", "work/S-0032/critic/own_findings.md", "work/S-0032/orchestrator/repeat.txt"]
plan: null
work: [{"part": "proof of most cases, test run", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "a part of the same proof and test run", "model": "anthropic/claude-opus-5-5", "tool": "Claude Code"}, {"part": "question, one closing step, own check, writing", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "second critic, the simple case, a shorter step", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "search of the literature", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "critic, one case, frame of the proof", "model": "anthropic/claude-opus-5-5", "tool": "Claude Code"}]
---

## Statement

Let a value be 0 or have a kind (a sign) and a whole size, and let there be exactly three kinds. Let a sum x + y have finitely many possible answers, each with a chance (the chances add up to 1). Let 0 change nothing, let equal kinds surely add their sizes, let order and grouping be free (grouping keeps the chances), and let no answer be larger than the total of the sizes. Then some kind can never cancel: whatever is added to a value of this kind, 0 is not among the answers. With two kinds both can cancel: the ordinary signs.

A simpler case needs neither chances nor a limit on the size. Keep plus and minus exactly as we know them and add any finite number of new kinds, with all whole, all rational or all real sizes above 0. Then every new kind must swallow both. If each sum has only finitely many answers, no new kind can ever cancel. With one new kind this holds even if a sum has endlessly many answers.

## Scope

Pure mathematics about a list of conditions; it does not say that nature has such sums. Exactly three kinds: for four or more we do not know. For the case with chances: whole sizes only, and it is open what happens if an answer may be larger than the total, or if a sum has endlessly many answers. The simpler case has none of these limits. It needs free grouping, plus and minus exactly as we know them, and that equal kinds add. With several new kinds it needs all sizes of the stated sort: with chosen sizes that only add, plus and minus can move the new values. With endlessly many new kinds, or with two new kinds and endless lists of answers, new kinds can cancel each other. The condition that every kind can cancel is needed: if A and B of size 1 give 0, A or B with chance 1/3 each (the larger sums follow by grouping), and C swallows both, all other conditions hold with three kinds. Without chances the statement is false: with plain lists of possible answers three kinds can all cancel, for example by the rule "two different kinds give nothing, or any part of one of them, the whole included" (our finding on wide open sums). Proved by hand, read by two critics inside this line, not by an outside expert. The part on several new kinds was found by the critic and read by one other reader, both the same AI model.

## Why

**The simple case, with one new kind C, in full.** Let g be a plus or minus value and -g its opposite. Adding -g to (g and C of size s) gives only C of size s. Adding -g to 0, a plus or a minus never gives a C, so every answer of g and a C is a C. Two C make a larger C. So 0 is never an answer: C never cancels. Could g make a C smaller, of size x instead of s? C of size s is C of size s - x and C of size x. Adding g to the first of them gives some C, and with the second it is larger than x. So no. Could g make a C larger? Then -g would make that one smaller again. So g changes no C: C swallows both. For any finite number of new kinds the proof has four steps more (work/S-0012/orchestrator/swallow.md).

**The general case.**

1. Values can be read as functions on a curve: a sum becomes a product, and the chances become the weights with which a product is written in the values. All chances add up to 1, so there is a place where every kind is 1.
2. Look at the places where all kinds are 0 or more. If a kind can cancel, its product with something holds a fixed positive share of 1, so it cannot be 0 there. So a stretch of the curve has either all kinds positive everywhere, or no such place at all.
3. With three kinds, and no answer larger than the total, the curve has degree 3. Either it contains a straight line, or it is one flat curve with a point added, or it is one curve winding through space. On a straight line all kinds are 0 or more far out at one end, and some kind is negative far out at the other. Step 2 forbids this. The flat case fails by comparing the weights of the squares.
4. The winding curve is a line with three poles, where some may fall together or be complex (a pole is a place where a kind grows without end). The signs of the kinds beside the poles must fit step 2, and the chances must not be negative. Going through the ways to place the poles, none fits.

Wrong if: a table of chances for three kinds obeys all conditions and every kind can cancel. A computer search that finds hidden test tables tried 2100 starts on four of the possible shapes of the curve and found none (25 starts failed; for one shape this says nothing).

## Known before

Sums with chances are studied as hypergroups (Dunkl, Jewett, Spector) and, without the rule of a single opposite, as "semiconvos" (arXiv:1707.09004, read in part) or as positively multiplicative algebras (arXiv:2205.08889, read in part). In a hypergroup each value has exactly one opposite. If equal kinds surely add, the opposites then join the kinds in pairs, so their number is even and three is excluded at once, whatever the size of the answers. Our statement is about the case where a value may have several opposites. For that case we found no such statement in about 24 searches on 25 December 2026 (arXiv abstracts and open web pages). We also found no example with three cancelling kinds when answers may be larger than the total. Older work on hypergroups and algebras with a positive basis is badly covered by such searches.

The simpler case is partly in print and we claim no novelty for its main idea. For whole numbers with one answer per sum it is an easy consequence of known theorems: one new kind is Theorem 5.5.1 in Abu-Ghazalh's thesis (St Andrews 2013, hdl.handle.net/10023/3687), and several reduce to it by her Theorem 8.5.2 and McAlister and O'Carroll (Glasgow Math. J. 11, 134, 1970). In general, a group beside an ideal acts on it by translations (Clifford 1950, not read by us; Grillet and Petrich, Pacific J. Math. 26, 493, 1968). For sums with several answers we found only a related class in print, where every value has one opposite (Bowler and Su, arXiv:2003.03751, read in part); the example with endless lists is their "wedge sum". We did not find our sentence itself, nor a version for fractions and reals, in 24 searches.

## Against it

The conditions are invented, and "no answer larger than the total" is a strong one. An expert on curves may find the proof short. The result may be a known fact on algebras with a positive basis under another name.
