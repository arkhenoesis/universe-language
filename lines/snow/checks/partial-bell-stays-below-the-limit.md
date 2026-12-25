---
claim: "clm-y8kt55rj"
kind: "proof"
outcome: "holds"
ready: false
drops: []
evidence: ["work/S-0047/proof.md", "work/S-0047/check.py", "work/S-0047/check.txt", "work/S-0047/critic/referee.md", "work/S-0047/critic/search.py", "work/S-0047/critic/search.txt", "work/S-0049/worker/proof.md", "work/S-0049/orchestrator/reading.md", "work/S-0049/critic/referee.md", "work/S-0049/critic/output.txt"]
work: [{"part": "all", "model": "anthropic/claude-opus-5-6", "effort": "unknown", "tool": "Claude Code", "hours": "unknown", "cost": "unknown"}]
---

## What I did

The page is a conjecture from a search over qubits. The lead looked for a proof. A referee did every step again and searched with a program of its own.

## What I found

**Proved:** with a station that names only two of the four Bell states, T <= 3 + 3 sqrt2 = 7.243, for all sources with one qubit to the station, all end systems and any loss. The published limit for real models is 7.6605. So this score never breaks it. The search finds 6.000 at most.

**The reason in short:** the merged events leave the ends without entanglement, and the two named events cannot carry more than a small amount of it.

**Without the published limit** (S-0049): the station that merges two Bell states never passes T = 6, with a proof by hand, and an explicit real model reaches 4 + 2 sqrt2 = 6.828. So no better limit can help it.

**A word for the page.** All runs are counted; with selected runs none of these numbers applies.

**Not covered:** helper photons, several degrees of freedom of one photon, sources with more pairs or with a coherent "no photon" part. Another score can work: arXiv:2111.15128.

## What I did not check

The computer proof behind 7.6605. All minds here were of one maker, the same as the author's.
