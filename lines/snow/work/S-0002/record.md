# S-0002 Is the rest all that single parts can tell about an unseen partner?

25 December 2026. Mathematics only; no measurement was opened. Proofs: [worker/proofs.md](worker/proofs.md). Second checks: orchestrator. Attacked by [critic 2](critic/critique.md) and repaired.

**Question.** Each part i of a quantum whole has a number v_i: 1 minus the largest eigenvalue of its state, how far it is from one definite state. The pleccative rest is Q = max(0, 2 max v - sum v). Does Q say everything that single parts can say about how pure the whole can be?

## Result

1. **For parts with two states: yes, about the best case.** Among all wholes with these v_i there is one spectrum that is purest in every measure at once: (1-Q, Q). A partner with only two states is enough to explain any list. Q does not say how pure the whole *is*: (0, 0) and (1/2, 1/2) both have Q = 0; the first forces a pure whole, the second allows anything.
2. **For two-state parts the older test by entropy never does better.** It is silent whenever Q is silent, and its bound on the entropy of the whole is never above h(Q), the one that follows from Q (h: entropy of a coin). The two are equal only if at most one v_i is not zero.
3. **Without entanglement the whole is at least as mixed as its most mixed part.** This holds for classical lists and all separable wholes, and is reached. So a *pure* whole behind mixed parts needs entanglement among them. But Q = 0 does not show that there is any: independent noise on two parts looks the same.
4. **For larger parts: no.** Already for a two-state and a three-state part, both fully mixed, Q says 1/6 and the truth is 1/3. And there need not be a purest whole any more: here one whole wins in one measure, another in entropy. (For 483 of 500 random 2 x 3 lists there still was one.)
5. **The classical twin.** Three classical yes/no lists often have no best joint table (511 of 2000 random cases; the round case 0.5, 0.4, 0.2 is proved by hand). Quantum two-state parts always have one.
6. **The use in a laboratory is small.** Q above zero says that the part with the largest v is tied to something outside, but this may be plain noise. A readout fault of 0.3 percent on one of three parts gave false alarms in 99.8 percent of invented runs (10,000 shots along each of three axes). In our judgement measuring the purity of the whole is nearly always better.

## What is known and what may be ours

Known: the case Q = 0 (Higuchi, Sudbery, Szulc 2003), the bound for pure wholes of any sizes (Shi, arXiv:2205.13043), the two-part formula (Klyachko 2004). Search: [digger/prior_art2.md](digger/prior_art2.md). A short corollary of these: points 1 and 2. The example at 2 x 3, which we first took for new, was published by Xin Li (arXiv:1801.00986, Example 3.7) with the same two spectra. Not found in a few searches: the contrast in point 5, and the purest whole for any number of two-state parts in this form. Written as finding [two-state-parts-always-allow-a-purest-whole](../../findings/two-state-parts-always-allow-a-purest-whole.md), `ready: false`.

## Rival

The rival "classical noise in each part" wins as an explanation of any real reading with Q above zero, because Q cannot exclude it. For that reason the planned test on measured data is **dropped**: if quantum theory holds, the inequality holds by mathematics, so nature could not surprise us ([worker/plan.md](worker/plan.md)).

## What failed

- "Not found elsewhere" for the 2 x 3 example was wrong. Critic 2 found it; neither the worker nor the digger had.
- One of our checks of that example could not fail, because it was built with the result (`orchestrator/no_best_whole.py`, last line). The search programs of critic 2 replace it.
- One built state was rejected by the solver, because amounts of 5e-8 lay below its tolerance. It was replaced there by the exact formula.
- A simple programme of rank conditions was hoped to be exact for all sizes. For 2 x 2 x 3 it is exact in 80 percent of 2000 random cases, Q in 68 percent.

## Limits

For parts with more than two states the entropy test can speak where Q is silent (six equal levels and two mixed two-state parts: Q = 0, entropy at least 0.58 bit). Exact numbers from one state are assumed; parts must be independent things joined in the usual way. Two close papers on open systems were read only as abstracts: Chakraborty and Mazziotti, "Sufficient condition for the openness of a many-electron quantum system from the violation of a generalized Pauli exclusion principle", Phys. Rev. A 91, 010101 (2015); and Avdic, Sager-Smith and Mazziotti, "Open quantum system violates generalized Pauli constraints on quantum device", Commun. Phys. 6, 180 (2023).

## Next ideas

For which spectra of larger parts is there a purest whole? (Outside the subject; noted in IDEAS.)
