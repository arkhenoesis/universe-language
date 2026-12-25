---
claim: "clm-hhdag5qn"
kind: "proof"
outcome: "holds"
ready: false
drops: []
evidence: ["work/S-0044/orchestrator/statement.md", "work/S-0044/worker/proof.md", "work/S-0044/worker/verify.py", "work/S-0044/worker/cert_acc.json", "work/S-0044/worker/cert_fail.json", "work/S-0044/orchestrator/second_checker.py", "work/S-0044/orchestrator/second_checker.txt", "work/S-0044/critic/break.md"]
work: [{"part": "all", "model": "anthropic/claude-opus-5-6", "effort": "unknown", "tool": "Claude Code", "hours": "unknown", "cost": "unknown"}]
---

## What I did

A helper got the conjecture and tried to prove it. Another, who did not know of the first, tried to break it by computer. The lead checked the argument by hand and wrote a second program that checks the large calculation, without opening the first program.

## What I found

**The conjecture is true, in every dimension,** with shared randomness allowed: F <= 6 sqrt6 P_acc + (18 - 6 sqrt6)(1 - P_acc).

**How.** One operator X, a sum of 78 words, has mean zero over B's six settings if the sources are independent and everything is real. With it two inequalities hold: sqrt6 + X - S >= 0 for each accepted outcome and 3 - sqrt6 + X >= 0 for the failed one. Both are exact sums of squares with numbers r + s sqrt6. Two programs confirm them, by different ways; a changed number is noticed.

**The line is the exact limit** for 1/2 <= P_acc <= 1, since real models reach both ends.

**Not broken** by 17,208 starts in dimensions up to 8.

**To add on the page:** P_acc is the mean over the six settings; a lost event at A or C counts as 0 or +-1.

## What I did not check

The large calculation cannot be followed by hand; one must trust a program, best one's own. Whether it is in print. All minds here were of one maker, the same as the author's.
