---
claim: "clm-6v35xrfv"
kind: "proof"
outcome: "holds"
ready: false
drops: []
evidence: ["work/S-0050/orchestrator/statement.md", "work/S-0050/critic/referee.md", "work/S-0050/worker/reading.md", "work/S-0050/orchestrator/reading.md", "work/S-0050/critic/test_pillow.py", "work/S-0050/critic/test_pillow.out", "work/S-0050/worker/check.py", "work/S-0050/worker/check.out", "work/S-0050/worker/quartic.py", "work/S-0050/worker/quartic.out", "work/S-0051/digger/print.md", "work/S-0051/orchestrator/print_reading.md"]
work: [{"part": "all", "model": "anthropic/claude-opus-5-6", "effort": "unknown", "tool": "Claude Code", "hours": "unknown", "cost": "unknown"}]
---

## What I did

Two readers without contact went through the old proof step by step: one the part up to three linked answers, one the rest and every quoted theorem, with its conditions. Both tried to break the claim. The lead did the weakest step and the decisive steps again.

## What I found

**The claim holds, with one more demand in words:** "each answer stands in at least one complete question". The proof uses it and never says it. Without it there is a trivial counterexample: two points with the answers t and 1 - t, and 2t as a third. The possible state bodies do not change, only the set of answers.

**The proof stands** once some eight more sentences are added; both readers wrote them out. No step is wrong.

**The quoted theorems:** no use outside its conditions was found. Two were not found as stated and got a short proof; one was not found and is not needed; one standard theorem was not looked up.

**The sharpest test from outside:** arXiv:1110.0400, Remark 2.5, has a body that is readable, does not split and is not on the list. Its answers are not a closed set, so it does not contradict. It shows that "closed" carries much weight; the page rightly says that it cannot be dropped.

**In print, in part.** The step from "the faces form a projective space" to the four kinds of tables is in a preprint by R. R. MacGregor, [hexagon:2612.02236](https://hexagonmath.org/pdf/2612.02236), version 1 of 15 December 2026, a week before this page. The page should name it. The step from the two demands to that geometry was not found in print; see `work/S-0051/orchestrator/print_reading.md`.

## What I did not check

The books of Alfsen and Shultz were not opened. The 13 pages that build on this one. All readers here and the writer are of one maker, so an error common to them could remain.
