# Attack on clm-qd9bwk8k: when is an outside influence invisible?

> **After the critic (lead):** read "sectors" as sectors without copies; the point about operator systems is taken back as a fault; the 200000 trials for span{1, X, Z} prove nothing, a short proof in the [critique](../critic/critique.md) does. See the [record](../record.md).

Worker, 25 December 2026, anthropic/claude-opus-5-6.

## Choice

It is core, used by 7 claims, near our subject, and one counterexample decides. We never attacked it, only cited it (S-0001).

Left out, after reading their source records:

- clm-2apu5a6m (hiding costs irreversibility): I saw no gap in the proof; clm-wtw62skg already improves its bound.
- clm-8n689hc3 (balance): its conditions are well stated; too near S-0011.

## Statement and conditions

Full text, written before calculating: [criteria.md](criteria.md).

- **M:** for a unital *-algebra A, a channel F looks like the unitary V for all states and all a in A, if and only if F = P after V, with all Kraus operators of P in the commutant A'.
- **U:** full algebra: only internal unitaries.
- **S:** superselection: "only random inter-sector phases".
- **O:** "fails for operator systems (qutrit counterexample)".

Conditions: finite size, one interval, linear completely positive influence, all preparations.

## Criteria, set beforehand

BROKEN: M fails. NARROWER: only U, S or O fails inside the scope. HELD: all stand. Not blind: I had read the proof and suspected S from memory.

## Attack

**M and U stand.** My own proof: put all Kraus operators L of P into one isometry W. For a unitary u in A, the vectors (u x 1)Wf and Wuf both have length 1, and their inner product is 1. So they are equal: every L commutes with u. The unitaries span A. The other direction is direct. Their proof, read line by line, has no gap. A search in five algebras found no violation.

**S is false from four sectors on.** Noise in A' multiplies the coherence between sectors q and r by a number G(q,r). G is positive with ones on the diagonal. Chance phases give only averages of tables z z^dag with all |z_q| = 1.

Counterexample: a hidden two-state quantum part, in sector 1, 2, 3, 4, goes to the state 0, 1, +, +i. Nobody looks at it. G is the table of overlaps; it has rank 2. Both Kraus operators are sums of sector projectors, so M says: invisible.

Suppose it were an average of chance phases. Each phase list z then lies in the range of G. So there is a vector x = (x0, x1) with

- |x0| = |x1| = 1, from sectors 1 and 2;
- |x0 + x1|^2 = 2 and |x0 - i x1|^2 = 2, from 3 and 4.

The last two say that the real and the imaginary part of x0* x1 are zero. So x0 or x1 is zero. Contradiction.

The gap is clear: a fixed witness gives 1.945 for the example, at most 1.842 for every mixture (grid error included).

**With two or three sectors S is true.** If G has rank r and r^2 is larger than the number of sectors, G can be moved both ways, so it is not extreme. So extreme tables have rank 1 here. Any three sectors alone look like chance phases.

Search with invented noise: 0 of 40 cases outside the mixtures for 2 and 3 sectors, 49 of 60 for 4 to 6.

**This is known.** Buscemi, Chiribella and D'Ariano 2005 (arXiv quant-ph/0504195) have the border at three and a 4 x 4 example; they credit Li and Tam 1994. The founding record tested three sectors, where S is true.

A looser reading, "each coherence is multiplied by some number", is true. The record says "exactly random relative phases".

**O holds only as "can fail".** Their qutrit case is right. But span{1, X, Z} on a qubit is no algebra, and there the criterion holds: who keeps X and Z must keep Y.

**The written conditions are needed.** With V = Hadamard, two sectors and dephasing, one step is invisible, two steps are not (0.50 against 1.00). If preparations obey the sectors too, a chance flip imitates this V, and it is not in the commutant.

## Result

**NARROWER THAN STATED.** M and U held. S is broken for four or more sectors: certain, by a proof by hand. O must read "can fail". The only claim that directly depends on it, clm-4psf3hn7, assumes chance influences from the start and does not use S.

## Not checked

Infinite dimension; claims further down the chain. No reader of another kind has looked.

Web look-ups, 4 of 8: two searches (summary); quant-ph/0504195 and 0611070 (parts, through a reading program). Li and Tam not read.

My first program found "violations" for two sectors, where none can be. It was faulty and is replaced; output kept: `sectors_run1_faulty.out`.

Files: `sectors.py`, `main_and_conditions.py`, with `.out`.

## For the owner

The programme says in which ways an influence from outside can stay invisible. We attacked this. The main sentence stands. One side sentence is wrong.

It said: if the world is divided into compartments that can never be compared, the hidden influence is only a random shift between them, as if somebody threw dice. This is true for two or three compartments. From four on there are hidden influences that no dice can imitate. They need a hidden partner of the quantum kind.

Any three compartments alone still look like dice. Only four together differ. And from inside nobody can see it.

Experts have known this since 2005 at the latest. So it is a correction, not a discovery.
