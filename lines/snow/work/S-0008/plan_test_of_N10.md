# The search becomes a test of a proof

Orchestrator, 25 December 2026, written and pushed before any free start was run. Plans v3 (locked) and v4 (never locked) are not carried out. Why:

1. The worker's proof N10 ([hand_proofs.md](worker/hand_proofs.md)), with a gap closed by the orchestrator ([own_check.md](orchestrator/own_check.md)), says: on the curves F1 and F2 there is no world with three kinds, all chances at least 0, in which every kind can cancel, at any size.
2. Critic 1 found that plan v4 would have searched only one of three ways to cancel ([critique_plan4.md](critic/critique_plan4.md)): 0 in AB and in AC (I); 0 in AB and B in AC (II); 0 in AB and B^2 in AC (III).

**What is run.** The climb of plan v4, same families, box and half of the starts on faces, for ways I, II, III. 200 starts for each way in F1 real, F1 complex and F2 hyperbola, 100 in F2 line: 2100 starts. Seeds [family seed of plan v4, way 1 to 3, number]. Order mixed with seed 77. Each start is written down when it ends; a crash counts as failed. 2 cores, at most 2 hours; if time runs out, all finished starts count.

**Candidate:** least of the 21 weights at least -1e-9 and both wished weights at least 1e-3. Every end with least weight at least -1e-3 and condition above 1e5 is listed too. All of these go through `exact_hit.judge`, with the two wished weights of its way.

**Prediction, fixed now:** no HIT and no "OPEN, strong".

**What a result means.** A HIT: N10 is wrong, and three kinds can live with odds. Nothing found: N10 has passed a test that could have failed (the climb finds planted tables), no more. The proof does not rest on it. For F2 hyperbola "nothing found" counts for nothing (two of four extra tables were missed).
