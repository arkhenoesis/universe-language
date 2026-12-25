# Critic 2 on S-0009/digger/prior_art_K.md, sections 2 and 3, and on identity (3) of the proof

25 December 2026. Written by: anthropic/claude-opus-5-6.
Programs: `five_ring.py` (60 digits), `identity3.py` (6 minutes, 2 cores), outputs beside them. Read: arXiv:2607.15375v2 (introduction, definitions 2.16 to 2.18, 4.1 to 4.4, sections 6 and start of 7), arXiv:2608.20606v1 (abstract, introduction, first lemma), arXiv:2601.08465 (section 3). I did not check the proofs in these papers.

| Part | Verdict |
| --- | --- |
| Section 2, the power, q(n)/2, the three numbers | **right** |
| Section 2, what it rests on | two outside results with different weight; say which |
| Section 3, the table of five | **right**. A much simpler example exists: a ring of five resistors |
| Identity (3) on uneven sheets | **holds**, gap extrapolates to 2e-5 of the largest term or less |

I found nothing that must be repaired. The points below should be.

## 1. Section 2: the weaker K

**The power is right.** Their Definition 4.2: A satisfies the T_q inequalities if for each quartet the three numbers (A_ij A_kl)^(1/q) are the sides of a triangle. S-0006 says: for r = sqrt(L) the three products r_ij r_kl are the sides of a triangle (v >= 1 is one of the three inequalities, R_a >= 0 and R_b >= 0 are the others). That is q = 2 for A = L. For A = L^c the same numbers are (A_ij A_kl)^(1/(2c)), so q = 2c. Hence c <= q(n)/2. The factor is right.
- *Is the end value c = q(n)/2 allowed?* q(n) is defined as a supremum. Yes, it is: take c a little smaller and go to the limit; "at most one positive eigenvalue" stays true in a limit.
- *Scaling:* conductance >= s means d = d'/s with d' from a sheet >= 1. So c = 1/s, and s = 2/q(n).
- *Numbers:* 2/log2(3) = 1.2619, 2/log2(9/4) = 1.7095, 2/1 = 2. Right.
- Small: they call this a *weak* representation over T_2. Use the word.

**What it rests on** (should be said in the table):

| Contacts | Source | Weight |
| --- | --- | --- |
| 5, q = log2 3 | Theorem 7.16 and Corollary 7.17 of 2607.15375 | the proof is from an AI, checked by the authors, and both statements are formalised in Lean, also with an AI. We did not open the Lean files |
| 6 and 7 | 2608.20606, version 1, one author | preprint; the proof uses AI tools and an exact computer certificate. We did not check it |
| all, without these | Theorem 1.2 of 2607.15375: q(n) >= log2(1 + 1/(n-2)); for five also q(5) >= 1 | ordinary proofs, but much weaker: five contacts need conductance 2, six need 6.2 |

All three also rest on our own S-0006, which no outside person has read.
**If Theorem K stands, section 2 is only history.** Then say so: "This was the state before the proof of K. It is an independent, weaker check for five to seven contacts."

## 2. Section 3: the table of five

**Repeated with 60 digits.** I took the ten printed numbers r as exact. The five quartets have v = 1.437, 5.806, 1.440, 1.021, 1.019. (The text says up to 5.7; the program rounds in another place. No harm.) exp(pi d) has eigenvalues -3.91, -1.68, -0.19, **+0.080**, +5.70; its determinant is -0.573, where one positive eigenvalue needs a positive one. A second way (send contact 5 to infinity, 3 x 3 matrix, determinant -0.0738) agrees. So two positive eigenvalues are certain.

**The network exists; here it is.** The digger's own second check ends in a number of 3e-14, too near to rounding to count. I wrote the network down instead: a ring of five resistors
x_12 = 0.3218, x_23 = 0.2935, x_34 = 273.8, x_45 = 273.2, x_51 = 0.2923,
and a resistor of its own from each contact to its corner of the ring. All ten distances fit to 1e-58. One own resistor comes out as -136.6; adding the same number (137 or more) to all five makes everything positive and changes no quartet. That is why the digger's test fails at 100 and passes at 1000.

**A simpler example, please use it.** Take only a ring of five resistors **0.3, 0.3, 30, 30, 0.3** with contacts at the five corners. No extra resistors, no search. For a ring, the quartet with arcs p, q, s, t (total T) has R_a = q t/T and R_b = p s/T, so everything can be checked by hand:
all five quartets have v >= 1.036 (1.486, 4.241, 1.486, 1.036, 1.036), and exp(pi d) has two positive eigenvalues.

**Does it carry the weight put on it?** Yes, for this sentence: "The four-contact law for all quartets, even for a flat network, does not give K." Two cautions:
- The network has no bound on its conductance. So it is no attack on K. By K, no sheet without holes and with conductance >= 1 has these resistances.
- Turned round, this is the use of K. Fill the ring with very poor material and it is a sheet without holes. All quartets say "v >= 1.036", so S-0006 finds no spot worse than 1.036. K says that some spot is worse than 0.951. The gain is real, but it is about 8 percent here. "K says something new" should carry this number.
- The values 0.90 and 0.72 in circular order are the best of a search. The text says "upper bounds"; keep that.

## 3. Identity (3) on uneven sheets

**Method** (own, not from grow.py or the creative scripts). An even core (conductance s0) and around it a ring whose conductance changes along the rim. In the ring the equation separates, so the sheet of each size is solved without steps in u: eigenfunctions of the ring, and the core as a reflection. The log singularity of G is taken in closed form.
- *Left side:* <a,Pa> for two sheets of slightly different size, subtracted. Formula (1) is not used, so (1) is tested too.
- *Right side:* the three integrals, with z on points half way between the points x. N = 100, 200, 400, 800 (and 1600 for the first weight). Three random weights a per sheet.

| Sheet | Rim conductance | Left, right (weight 1, N = 1600) | Terms | Gap / largest term at N = 200, 400, 800 | Extrapolated, worst of three weights |
| --- | --- | --- | --- | --- | --- |
| mild | 1.08 to 1.52, core 1.2 | 1.02078, 1.02140 | -13.9, -22.1, +37.1 | 1.3e-4, 6.6e-5, 3.3e-5 | 2.3e-6 |
| strong | 1.06 to 2.67, core 1.1 | 5.6290, 5.6310 | -13.3, -26.0, +44.9 | 2.9e-4, 1.6e-4, 8.8e-5 | 1.6e-5 |
| partly below 1 | 0.73 to 1.68, core 1.5 | -3.14656, -3.14663 | -12.3, -17.6, +26.7 | 3.7e-5, 1.3e-5, 5.5e-6 | 8.7e-6 |
| even, control | 1.4, core 1.1 | 3.914366, 3.914364 | -13.5, -24.1, +41.5 | 8.3e-6, 1.5e-6, 2.9e-7 | 9e-10 |

The gap goes down in every run, on uneven sheets about like 1/N. The extrapolated gap became smaller in every uneven run but should be read as "zero within about 2e-5 of the largest term", not as more. For the even sheet the grid is better by symmetry.
**So identity (3), with (1), is right on uneven sheets**, also where the rim conducts worse than 1, as the proof says. The proof may now drop the sentence "Not checked by computer: (3) on an uneven sheet" and name this check.

**What it does not test:** the smoothness facts (Fact A), Lemma B, and the inequality in step 6. In my sheets the ring does not change with u while it grows; (3) contains no derivative of T in u, so this is no loss for (3).

## Words I would accept

- Section 2: "From S-0006 and printed results (one of them a preprint, one with a proof found by an AI and formalised) K follows already if the conductance is at least 1.262, 1.710 and 2 for five, six and seven contacts."
- Section 3: "The four-contact law does not give K: in a ring of five resistors 0.3, 0.3, 30, 30, 0.3 all five quartets have v >= 1.036, but exp(pi d) has two positive eigenvalues."
