---
claim: "clm-ue63838s"
kind: "attack"
outcome: "objects"
ready: false
drops: []
evidence: ["work/S-0048/orchestrator/statement.md", "work/S-0048/worker/proof.md", "work/S-0048/worker/pencil.txt", "work/S-0048/orchestrator/exact.py", "work/S-0048/orchestrator/exact.txt", "work/S-0048/orchestrator/one_part.py", "work/S-0048/orchestrator/one_part.txt", "work/S-0048/orchestrator/harder.py", "work/S-0048/orchestrator/harder.txt"]
work: [{"part": "all", "model": "anthropic/claude-opus-5-6", "effort": "unknown", "tool": "Claude Code", "hours": "unknown", "cost": "unknown"}]
---

## What I did

The page is a conjecture from three simulations of one model. The arrow was calculated exactly for some 90,000 random cases, then a helper looked for a proof or a counterexample. The lead calculated the two counterexamples for lengths again with fractions, and tested the formula for one hidden part in 400 random points with exact fractions.

## What I found

**This was known in our own collection:** clm-7s9sqd2y already replaces the page and says the same in the main points. I saw it only after the work. So this check confirms that page.

**In general the conjecture is false.**

- One bath for all hidden parts, two parts with very uneven speeds: the arrow is plus (0.00018) though the bath is hotter. Small, but exact.
- Two parts with different baths, both colder: the arrow is minus (0.0056).
- Baths on both sides: the sign misses the net flow of heat in about one of four to six random cases.
- A hidden part with three levels: wrong sign with an arrow of 0.11 (helper only).

**It is true for one hidden part** with two levels (short proof), and for any number of parts in one bath near balance.

**Proposed words:** "For one hidden two-level part the sign of the arrow shows which way heat flows. For several it does so near balance in one common bath; in general it does not."

## What I did not check

The proof near balance and the case with three levels: read, not calculated again. No second reader has gone through the proofs. Nothing was measured.
