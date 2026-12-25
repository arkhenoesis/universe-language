# Critique of the attack on clm-qd9bwk8k

Critic, 25 December 2026, anthropic/claude-opus-5-6.

## Faults, by weight

1. **"With two or three sectors S is true" lacks its condition:** sectors without copies. `criteria.md` has it, `attack.md` does not; the claim says only "superselection". If the inside sees sectors with hidden copies (matrices a x 1), noise may act on the copies. My case: two sectors, two copies each, damping on the copies. It is invisible, its Kraus operators lie in A', yet it changes the unit table. Chance unitaries never do. So with copies S fails already at two sectors, and noise in A' is more than "a number G(q,r)".

2. **The result hides that it depends on a reading.** Pair by pair, S is true for any number of sectors without copies: each G(q,r) has size at most 1, so it is an average of phases. Only the joint reading is false: one throw for all sectors. The worker supports it with a phrase from the founding record. The claim's link gave me "404 not found", so I could not check that phrase.

3. **The objection to O is unfair.** "Fails (qutrit counterexample)" normally means "does not hold in general". It is no fault beside S.

4. **The test of span{1, X, Z} proves nothing.** The allowed set is one point; 200000 random maps can never hit it. The sentence itself is true (below).

5. **Weight.** The error touches one side sentence, and nothing seen from inside changes. Seven claims rest on this one, directly or not; by their statements and scopes none uses S. A bare "objects" could make the whole claim contested, though M stands. `WAY.md` holds back new mathematical findings.

## What held

- **The counterexample.** By hand: K_m = sum_q v_q[m] P_q. The sum of K*K is 1, so it is a channel on the system alone. The K_m lie in A', so it is invisible. If G were an average of tables z z*, almost every z would lie in the range of G. Then |x0| = |x1| = 1, but x0* x1 = 0. By number: a positive table N kills G, but z*Nz stayed above 0.069 in 300 searches.
- **Other readings do not save S.** A chance unitary from A' is again one phase per sector. Memory needs more than one interval. "Phases" that are operators on a hidden partner would cover it, but are not random phases.
- **Two or three sectors without copies:** the argument is right.
- **M and U.** The worker's proof is right; it skips the step P = F after V^-1. A second proof: with P* the Heisenberg map, the sum of [L,a]*[L,a] is P*(a*a) - a*P*(a) - P*(a*)a + a*a. If P* fixes A, this is zero. My search in five algebras found no violation, but it stopped at errors up to 0.02.
- **span{1, X, Z}.** X*X = Z*Z = 1 lies in the set. The same identity makes every L commute with X and Z, for every V.
- **The verdict fits the criteria:** S fails in a named case inside the scope.

## Verdict

**STANDS WITH CHANGES**

1. Write "sectors without copies", and say what happens with copies.
2. Name the joint reading in the result; say that pair by pair S is true.
3. Take O out of the faults.
4. Replace the 200000 trials by the short proof.
5. Call it a small correction; say how it enters the record.

Look-ups, 3 of 5: the record (404, two tries); quant-ph/0504195 (abstract; it fits the border at three). Files: `check.py`, `check.out`.
