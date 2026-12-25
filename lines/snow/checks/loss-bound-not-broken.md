---
claim: "clm-8mjvjz5n"
kind: "attack"
outcome: "holds"
ready: false
drops: []
evidence: ["work/S-0039/critic/break.md", "work/S-0039/critic/seesaw.py", "work/S-0039/critic/real.txt", "work/S-0039/critic/controls.txt", "work/S-0039/critic/clever.txt", "work/S-0039/critic/loopholes.py", "work/S-0039/critic/loopholes.txt", "work/S-0039/critic/sos.py", "work/S-0039/critic/sos.txt"]
work: [{"part": "all", "model": "anthropic/claude-opus-5-6", "effort": "unknown", "tool": "Claude Code", "hours": "unknown", "cost": "unknown"}]
---

## What I did

Another helper tried to break 7F - 90 P_acc <= 18 with a computer, without seeing our proof. It searched real models with shares of dimension 2 to 5, 40 to 200 random starts each and 1,100 starts near two clever models.

## What I found

**Not broken.** The largest value is 18.000000 in every size, at F = 9 and P_acc = 1/2. The same program finds 36 with complex numbers, and 14.697 with real numbers and no loss, which is the bound of the paper.

**The smallest model that reaches it** can be checked by hand: A and C always say +1; B says "0" for the three odd settings and fails for the three even ones. Then F = 9, P_acc = 1/2 and 63 = 45 + 18.

**What does break it:** P_acc read at one setting of B; counting only events in which nobody failed, if A or C fail too (24); dividing F by P_acc and comparing with 14.697 (18); sources that are entangled with each other (36). Shared randomness does not break it.

## What I did not check

Shares larger than 5. A search never proves; the proof is in the other check.
