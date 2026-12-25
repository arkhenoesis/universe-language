# Cold reading of `package/note.md`

Read: the note and the source of arXiv:2405.03013. None of the linked files. Program: `check.py`.

| Place | Problem | Weight | Proposed words |
| --- | --- | --- | --- |
| §3, "1/√2 for each of two photons" | True only if A and C lose nothing. If all four photons arrive with chance η and losses at A, C count 0, then F=18η⁴, P=η²: the hand bound needs η>0.937, the exact line η>0.921. | serious | "for each of B's two photons, if A and C lose nothing; if all four can be lost, η>0.921" |
| §2, B's bases | Labels missing. With "outcome b = vector b", F is 4.90. | serious | "Outcome b is vector π(b), with π(0)=0." |
| Step 4; §3, cancellation | The key idea, transposing A's part only, is in the paper's Appendix A. No credit. | serious | "This is the partial transposition of the paper's Appendix A, used on Zⁿ." |
| Result 3 in the list | Only §3 says that it is proved by computer. | serious | "(upper bound: exact computer proof)" |
| §3, exact line | Not said that X is the same for all b, nor how result 3 follows. | serious | "X does not depend on b. Multiply the first by B_b, the second by N, and sum." |
| §1, renaming | Renaming A and B brings only 3 of 9 pairs to this form. With C, all 9. | small, an error | "After renaming A's and C's observables and B's outcomes together" |
| §1, bars | \|X\| is a norm in step 3, an absolute value in steps 1 and 2. I stopped here. | small | ‖X‖ for the norm |
| §1, "real matrices" | ⟨X,X⟩ can be negative if X is not symmetric. | small | "an inner product on symmetric matrices" |
| Step 4, series | No reason given. | small | "u=f(ZW), f(e^{iθ})=\|sin θ/2\|−\|cos θ/2\|, with an absolutely convergent Fourier series" |
| §3, "first certificate" | The paper has a family in x, t and uses x≈2.480, t²≈0.370. | small | "The paper's first family, at x=3, t²=½ (our choice)" |
| §3, model at P=½ | It always fails on even settings: easy to notice. | small | "Mixed with its twin (C says −1, B fails for odd), each setting has P=½, F=3/2." |
| Links | They point outside the package. | small | Attach the files. |

## Answers

**1.** The result is right. I checked each line by hand, and the inequalities on 1500 random real cases. Once C is renamed the reduction is complete: mixed sources, B's shares and shared randomness are covered, since only ρ_A⊗ρ_C and σ_b≤ρ enter. Add "finite dimension".

**2.** Yes, 6√6, and √6 per setting, but only with labels I had to guess.

**3.** The identity, the cancellation, the penalty 18(1−P) and F=9 at P=½ hold. "Exact threshold" is shown for ideal data, lossless A and C, and tests using only F and P; say so in that sentence. "Exact limit": the lower side holds by mixing, the upper side rests on files I did not open. The open two-setting bound would indeed give result 3.

**4.** Score, signs and scale agree with the paper. "Not necessarily tight" is its own wording. Its conclusion also leaves open whether the bound is optimal; result 2 settles this, and the note should say so. Unfair: the missing credit. "First certificate" is loose, not wrong.

**5.** Yes, I would read on: "2√6 for two settings" and "reached" are strong. Annoying: my own trick without credit, the 0.707, links I cannot open. The title is fair.

**Three changes that help most**
1. Give the 0.707 its condition, and add the four-photon number.
2. Credit Appendix A, and say that result 2 answers the paper's open question on the bound.
3. Give the labels in §2; mark result 3 as computer-proved, with the short deduction.

**Not checked:** the 78-word operator and its checkers, the searches, novelty, the three other arXiv papers.
