# Rebuild: real bound with a "failed" outcome at B

Source: LaTeX of arXiv:2405.03013, main text and Appendix A. **Verdict: HOLDS**, with P_acc read as the average over B's six settings.

## 1. Definitions from the paper

- Source P feeds A and B. Source Q feeds B and C. State: ρ = Σ_λ p_λ ρ_AP^λ ⊗ ρ_QC^λ. This includes shared randomness.
- A has settings x = 1,2,3. C has z = 1,2,3. Both give ±1.
- **B has six settings, not one**: the permutations η of {1,2,3}. Each has four outcomes b = 0..3.
- Score: F = Σ_{η,b,z} sgn η · (−1)^{δ_zb+δ_0b} ⟨A_{η(z)} B_{bη} C_z⟩.
- Paper: classical 12, real ≤ 6√6 ≈ 14.697 (first, weaker certificate 14.879), complex 18. Same scale as the statement.
- Added here: N_η = 1 − Σ_b B_bη ≥ 0 ("failed"), p_η = 1 − ⟨N_η⟩, and **P_acc = (1/6) Σ_η p_η**. The statement does not say this.

## 2. Derivation

**Step 1, letters.** For fixed b, η put [i] = (−1)^{δ_ib+δ_0b} sgn η · A_{η(i)} C_i. A² = C² = 1, and A commutes with C. So [i]² = 1. Let S = [1]+[2]+[3]. Then F = Σ_{bη} ⟨S B_bη⟩.

**Step 2, squares.** Take the paper's first certificate at t² = 1/2, x = 3 (O² means OᵀO):

G = (3 − S)² + ½ Σ_{ijk = 123, 231, 312} (1 + [j] − [i] − [jk])²
  = 18 − 7S + ½ Σ_{ijk∈S₃} [ijk].

By hand: (3−S)² = 12 − 6S + Σ_{i≠j}[ij]. The other three squares sum to 6 − S − Σ_{i≠j}[ij] + ½Σ[ijk]. The pair terms cancel. `certificate.py` confirms this exactly, also for the paper's whole t, x family and second certificate. (The paper prints the cyclic set as 123, 231, 321. It must be 312.)

**Step 3, sum.** G ≥ 0 commutes with B_bη ≥ 0. So 0 ≤ Σ_{bη}⟨G B_bη⟩ = 108 P_acc − 7F + ½T, with T = Σ_{η,b,ijk} ⟨[ijk] B_bη⟩.

**Step 4, split T.** For every b the sign of [ijk] is −sgn η. So [ijk] = −sgn η · W, with W = A_{η(i)}A_{η(j)}A_{η(k)} ⊗ C_iC_jC_k free of b. Sum over b, with Σ_b B_bη = 1 − N_η:

T = −Σ sgn η ⟨W⟩ + Σ sgn η ⟨W N_η⟩.

**Step 5, first part is zero.** *Independent sources*: given λ, A and C are in a product state, so ⟨W⟩ = Σ_λ p_λ tr(ρ_A A_{η(i)}A_{η(j)}A_{η(k)}) · tr(ρ_C C_iC_jC_k). *Real*: tr(ρ_A M) = tr(ρ_A Mᵀ), so A₁A₂A₃ and A₃A₂A₁ have the same mean. For fixed C word, reversal of the A word flips sgn η. All terms cancel in pairs. In complex theory the two means are conjugates, and the imaginary parts survive.

**Step 6, failed part.** W is orthogonal and commutes with N_η. So |⟨W N_η⟩| ≤ ⟨N_η⟩ = 1 − p_η. There are 6 words for each η. So |T| ≤ 6 Σ_η(1 − p_η) = 36(1 − P_acc).

**Step 7.** 7F ≤ 108 P_acc + 18(1 − P_acc) = 90 P_acc + 18. ∎

Covered:
- *Any dimension*: only algebra and traces are used.
- *Shared randomness*: F and P_acc are linear in the mixture. Operators may depend on λ.
- *Failure*: N_η is any positive operator. It may depend on setting, outcome and λ.
- *Perfect A, C*: not needed for the bound. F is linear in each A_x, C_z, and real operators between −1 and 1 are mixtures of ±1 ones. A lost event at A or C must count as 0 or ±1 and must not be dropped.

## 3. Edge cases

- P_acc = 1: F ≤ 108/7 ≈ 15.429. Weaker than the paper's 14.697.
- P_acc = 1/2: F ≤ 9. **Tight**: a classical model reaches it. Fixed signs satisfy all three terms for the three even (or the three odd) permutations; B fails on the others. A shared coin makes every p_η = 1/2.
- P_acc < 1/2: the trivial bound F ≤ 18 P_acc is stronger, and classical models reach it. P_acc = 0: F = 0.
- Side result: the same steps with the second certificate give F ≤ 6√6 P_acc + 5(1 − P_acc). Better for P_acc above about 0.77.

## 4. Complex values

`numeric.py` uses singlets, Pauli settings and the paper's rotations, with loss as a third level. F = 18η², P_acc = η² at all six tested η. The gap is 7F − 90P_acc − 18 = 36η² − 18, positive exactly for η² > 1/2 (η > 0.7071).

By the classical model, no other bound on F and P_acc alone can do better than 1/2.

## 5. Loss

P_acc = η² is right for independent, equal losses and no dark counts. In general it is η_P η_Q; source losses count too. If failure depends on the outcome, the bound still holds. Ideal accepted events still give F = 18 P_acc, so the condition is P_acc > 1/2. **An analyser that names only two of four Bell states has P_acc ≤ 1/2 and can never break the bound.** Loss at A or C lowers F but not P_acc.

## 6. Tests

`search.py`: see-saw over real models, local dimension 2, 3, 4. Largest F − (90/7)P_acc found: 2.57143 = 18/7. At P_acc = 1 it finds 14.485. The complex control finds 18. Real operators with a flag shared by both sources reach 18, so independence is needed.
