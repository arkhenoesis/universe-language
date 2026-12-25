---
title: "Quantum two-state parts always allow one purest whole; three classical yes/no lists need not"
type: "argument"
result: "positive"
ready: false
assumes: ["Quantum part: finite-dimensional quantum theory with complex numbers, parts joined by the tensor product."]
depends: []
corrects: []
answers: []
related: ["clm-5etcvs9c", "clm-fe9tgy4f"]
evidence: ["work/S-0002/worker/proofs.md", "work/S-0002/worker/scripts/bounds.py", "work/S-0002/worker/bounds.out", "work/S-0002/orchestrator/classical_twin.py", "work/S-0002/orchestrator/classical_twin.txt", "work/S-0002/critic/classical.py", "work/S-0002/critic/classical.out", "work/S-0002/critic/edges.py", "work/S-0002/critic/edges.out"]
plan: null
work: [{"part": "lead, own check, hand proof of the classical example", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "proofs for the quantum part", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "critic, found the classical example", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}]
---

## Statement

Fix only how mixed each single part is: v_i = 1 minus the largest eigenvalue (or chance) of part i, each part with two states. Quantum: for any number of parts and every list v in [0, 1/2] there is a whole with spectrum (1-Q, Q, 0, ...), Q = max(0, 2 max v - sum v), and it majorizes the spectrum of every whole with these parts. So one whole is purest in every measure at once. Classical: for three yes/no lists this can fail. For chances 0.5, 0.4 and 0.2 no joint table is best: any table whose largest entry is 0.5 and whose two largest add to 0.8, both the best possible, has three largest adding to 0.9, while another table reaches 0.95.

## Scope

Single parts only; nothing about links between them is used. "Best" means that the ordered list majorizes all others. Many wholes can share the best spectrum. Two classical yes/no lists always had a best table in 2000 random cases. For quantum parts with more than two states a best whole need not exist (known, see below). Q above zero shows a mixed whole; it cannot tell an entangled partner from noise. Mathematics, no test of nature.

## Why

1. *Quantum, bound.* 1 minus the largest eigenvalue of the whole is at least Q: project all parts but the most mixed one on their top states.
2. *Quantum, reached.* If Q = 0, a superposition of bit strings of even parity has these parts. If Q > 0, add a two-state partner with v = Q and leave it out at the end; the watched whole has spectrum (1-Q, Q). No spectrum has a larger first entry, and the first two add to 1. So it majorizes all.
3. *Classical example.* Write a cell as three answers. The largest entry is at most 0.5, since each answer to the first question has chance 0.5. Two cells that share an answer to a question add to at most the chance of that answer. So two cells add to at most 0.8, and only if they share "no" to the third question, differ in the first two and hold all of the 0.8. With a largest entry of 0.5 this leaves (no,no,no) 0.5 with (yes,yes,no) 0.3, or (yes,no,no) 0.5 with (no,yes,no) 0.3. In both cases the remaining 0.2 must split into 0.1 and 0.1. The three largest add to 0.9. But (yes,no,no) 0.45, (no,yes,no) 0.35, (no,no,yes) 0.15, (yes,yes,yes) 0.05 has the same single lists and reaches 0.95.

Wrong if: a whole of quantum two-state parts had a largest eigenvalue above 1-Q, or one table reached 0.5, 0.8 and 0.95 together. Two programs with different methods agree on the classical example; in random lists of three, 511 of 2000 (one program) and 10 of 60 (the other, another draw) had no best table.

## Known before

Higuchi, Sudbery, Szulc 2003 (quant-ph/0209085): Q = 0 is exactly the condition for a pure whole of two-state parts. Shi, arXiv:2205.13043: the bound for pure wholes of any sizes. So the quantum half is a short corollary. That larger quantum parts can lack a best whole follows from Xin Li, arXiv:1801.00986, Example 3.7: a two-state and a three-state part, both fully mixed, allow the spectra (4,1,1)/6 and (3,3)/6 and nothing above both. Classical tables with given lists: "minimum entropy coupling" (Cicalese, Gargano, Vaccaro, arXiv:1901.07530). In a few searches (25 December 2026) we found neither the quantum half in this form nor the contrast.

## Against it

Both halves are short, and an expert in either field may call them exercises. For the fully mixed two-by-three pair the contrast is the other way round: there the classical world has a best table and the quantum world has none. So this is a property of two-state parts, not of quantum theory in general.
