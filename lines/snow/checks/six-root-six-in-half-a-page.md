---
claim: "clm-eymznxxk"
kind: "proof"
outcome: "holds"
ready: false
drops: []
evidence: ["work/S-0045/worker/short.md", "work/S-0045/critic/referee.md", "work/S-0045/critic/referee.py", "work/S-0045/critic/referee.txt", "work/S-0045/orchestrator/reading.md", "work/S-0045/orchestrator/reached.py", "work/S-0045/orchestrator/reached.txt", "work/S-0045/digger/print.md"]
work: [{"part": "all", "model": "anthropic/claude-opus-5-6", "effort": "unknown", "tool": "Claude Code", "hours": "unknown", "cost": "unknown"}]
---

## What I did

The page rests on a published bound, 6 sqrt6 for real models, "not re-derived". A helper looked for a short proof. A referee who saw nothing else, and the lead, each did every line again. The lead checked with exact numbers that the bound is reached.

## What I found

**The bound holds, and there is a proof of half a page.** It takes one even and one odd setting of the middle station: F_e + F_o <= 2 sqrt6. Six settings give 6 sqrt6.

**The reason:** what helps the even setting hurts the odd one by the same amount, because in real numbers a rotation and its reverse have the same mean. The proof breaks at exactly this line for complex numbers.

**The bound is reached** by a real model with a system of four levels, exactly. The paper calls it "not necessarily tight".

**The page is overtaken:** it gives 0.9036 as the needed efficiency; clm-yw27zptm gives 0.7071.

## What I did not check

Whether this proof is in print: searched, not found, but most papers were read only in parts. All minds here were of one maker, the same as the author's.
