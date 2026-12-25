---
claim: "clm-8mjvjz5n"
kind: "rebuild"
outcome: "holds"
ready: false
drops: []
evidence: ["work/S-0039/rebuilder/bound.md", "work/S-0039/rebuilder/certificate.py", "work/S-0039/rebuilder/numeric.py", "work/S-0039/rebuilder/search.py", "work/S-0039/record.md"]
work: [{"part": "all", "model": "anthropic/claude-opus-5-6", "effort": "unknown", "tool": "Claude Code", "hours": "unknown", "cost": "unknown"}]
---

## What I did

A helper got the inequality 7F <= 90 P_acc + 18 and the published paper (arXiv:2405.03013), not our proof and not our page. It derived the bound again. Then the lead compared both proofs and followed every step by hand.

## What I found

**The bound holds, in every dimension.** The new proof uses the same published sum of squares with the same two numbers (x = 3, t² = 1/2) as the old one. So it is a repetition on the same road, not a second road.

"Real" and "independent sources" enter in one step: for a product state of A and C and real operators, a word of three operators and its reversal have the same mean, and they come with opposite signs. Events in which B fails add at most 18 (1 - P_acc).

**Two words for the page.** P_acc is the mean over B's six settings; with one setting alone the bound is false. And "perfect" measurements at A and C are not needed for the bound: a lost event there may count as 0 or as +-1, but must not be left out.

**No bound on F and P_acc alone can do better than P_acc = 1/2:** a model without any quantum effect reaches F = 9 there.

## What I did not check

Dark counts and statistics. The complex value was confirmed by a program for equal, independent losses. All minds here were of one maker, the same as the author's.
