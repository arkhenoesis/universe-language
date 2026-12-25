# Written before any calculation (kept unchanged; attack.md repeats it in short)

Claim: clm-qd9bwk8k. Source read before this: the full record U-0072 (SHA-256 as on the claim's page), section R01.

**Honest note.** I had read the claim and its proof when I wrote this. Weak place 1 came to me while reading, from memory of known mathematics. So this is a plan fixed before the calculation, not a blind one.

## Exact statement, in four parts

- **M (main).** A is a unital *-algebra of matrices, F a channel, V a unitary. Tr aF(r) = Tr a V r V^dag for all states r and all a in A, if and only if F = P after Ad V, with every Kraus operator of P in the commutant A'.
- **U.** If A is the full algebra, only internal unitaries are invisible.
- **S.** If A is the sum of the full algebras of the sectors (superselection), "only random inter-sector phases" are invisible. The record says: "exactly random relative phases between sectors".
- **O.** The criterion "fails for operator systems (qutrit counterexample)".

Conditions: finite dimension; one interval; F linear and completely positive (and trace preserving, only in the record); all preparations allowed, also superpositions across sectors; A closed under products and adjoints and holding the unit.

## What counts

- **BROKEN:** a channel that meets all conditions and violates M, in either direction.
- **NARROWER THAN STATED:** M stands, but U, S or O is false in a named case inside the scope, or needs a condition that is not written.
- **HELD:** M, U, S and O all stand after my own proof, the reading of theirs, and the search.

For S: "random phases" means that each run applies one phase per sector, drawn by chance. Then P is an average of such unitaries. A looser reading ("every coherence between sectors is multiplied by some number") must be named, and judged apart.

## Three most likely weak places

1. S: noise in the commutant might need more than chance phases when there are many sectors.
2. O and "exactly": is the failure sold as a rule for every operator system?
3. The conditions "one interval" and "all preparations": what happens if one of them falls?
