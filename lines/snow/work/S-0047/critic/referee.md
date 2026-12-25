# Referee on S-0047/proof.md

25 December 2026, anthropic/claude-opus-5-6, no part in the proof. Own program `search.py`, output `search.txt`.

**Verdict: the theorem STANDS. Five sentences are missing.**

| Step | Verdict | Reason |
| --- | --- | --- |
| T_b is three CHSH | STANDS | Eq. (E3): settings A (1,2), (1,3), (2,3) with C (1,2), (3,4), (5,6). Signs only flip outputs of A |
| 1 Pure sources | NEEDS A SENTENCE (S1) | Shared randomness is not named |
| 2 What the ends hold | NEEDS A SENTENCE (S2) | Exact: ((sqrt r1 x sqrt r2) e)\*, not (sqrt r1 x sqrt r2) e\*. Harmless for the real vectors used here. Singular r1, r2: d = 0, fine |
| 3 Events psi | NEEDS A SENTENCE (S3) | Larger ends need a word. The inequality is used in the right direction |
| 4 Events phi | STANDS | \|00> and \|11> give products for every source |
| 5 Sum | STANDS | 6 + 3 (sqrt2 - 1) |
| Other basis, phases, names | NEEDS A SENTENCE (S4) | True, not said |
| Loss before the station | STANDS | A mixture of products |
| Loss inside the station | NEEDS A SENTENCE (S4) | With unequal detectors a single click can leave the ends entangled. The reason given fails, the bound holds |
| Loss at the ends; "cannot refute" | NEEDS A SENTENCE (S5) | Right only if no run is thrown away, and only against the published limit |

## Sentences to add

- **S1.** "T is linear in P, so with shared randomness the bound holds for each value and for the mean."
- **S2.** "Up to local isometries the ends hold the complex conjugate of (sqrt r1 x sqrt r2) e; its weight is <e| r1 x r2 |e>."
- **S3.** "On the two levels an observable is an operator between -1 and 1. The score is linear in it, so take ±1 (CHSH <= 2n) or a spin direction (Horodecki)."
- **S4.** "Each event is bounded alone, whichever T_b receives it. So names, phases and rotations before the beam splitter do not matter, and detector loss only mixes the names of the lossless click patterns."
- **S5.** "T is counted over all runs. If one keeps only some runs (psi+ and psi-, or clicks at the ends) and divides by their number, neither this bound nor 7.6605 applies."

## A stronger form

For clicks in modes i and j the station vector has concurrence 2 |det U_ij| |det V_ij| (U, V: mode columns of the two photons). The squares of each determinant add up to 1 (Cauchy-Binet), so the concurrences add up to at most 2. Steps 3 to 5 then give the same bound for **every** passive linear network with empty extra modes, also with loss inside. 20000 random networks: largest sum 1.996.

## Scope

- Covered: the Hong-Ou-Mandel analyser; time-bin qubits in passive networks.
- Not covered: helper photons, hyperentanglement, more than one pair, and (missing in the list) sources with a coherent "no photon" part, where one click can entangle the ends.
- A station that names Bell states in a share f of cases has T <= 6 [1 + (sqrt2 - 1) f]. It needs f > 0.668 to pass 7.6605. So f = 3/4 with helper photons is not excluded.

## The limit 7.6605

Same normalisation (Theorem 3). It is an **upper bound** from a relaxation (SDP); the paper leaves open whether it is tight. So the station cannot break the published inequality. Not shown: that real models reach all its values. Mine reach 4 + 2 sqrt2 = 6.828, below 7.243.

arXiv:2111.15128: four settings in the middle, each picks one Bell state. Another score, so the remark is right (read through a page summary only).

## Search

| Case | Best |
| --- | --- |
| Check: full Bell station | 8.485281 |
| Standard station, all r1, r2, all end observables | 6.000000 |
| Linear networks, 4 and 6 modes | 6.000000 |
| Real models, full station, sizes 2, 3, 4 | 6.828427 |

A first run failed its check (trapped at 6); starts corrected, run again. The bound is probably not tight.

**Not checked:** the SDP, the author's program, the full text of 2111.15128.
