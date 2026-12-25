# Critic 1 on S-0006, "The van der Pauw value lies between the worst and the best spot"

*Note added by the orchestrator: the condition on islands in point 2 and in the accepted words is not enough. Critic 1 corrected it in [critique_v2.md](critique_v2.md): islands must keep off the rim.*

25 December 2026. Own programs, not built on the `breakB` ones: `attack6.py`, output `attack6.out`.

**Verdict. I could not break it.** The statement is true as worded for smooth sigma, and the proof is right in every step, with one term written as a divergent integral. For rough sigma, also with jumps AT the contacts, the statement still holds; the text has only a sketch, and the way I give in 5 closes it with two known theorems. Holes and islands need two extra conditions. I found no earlier proof and no two-line proof that uses nothing new.

## Must repair

**1. <p,q> is infinite as written (step 4).**
Sentence: "<p,q> is the energy product, the integral of p_u q_u + T p_w q_w."
Near the end at contact 1, p carries current 1/2 to the right and q carries 1/2 to the left. So p_u q_u tends to -1/4 there, and also at the other end. The integral over the endless strip is minus infinity. It is balanced by the term with the resistance 1-3, which is plus infinity.
Correct form: cut the strip at u = -L and u = L and feed the ends evenly. Then R_13 = 2L exactly, for every T, and
F = limit of [ 2 <p,q>_L + L ].
This converges, since the parts of p and q that depend on w die out like exp(-pi m |u|) or faster (T >= m^2). T need not be 1 near the ends. The extra term L is the same for every T, so differences of F are finite integrals. The statement is not touched.

**2. Holes and islands: conditions are missing (statement and last paragraph).**
Sentence: "with holes only, in an even sheet, v <= sigma; with islands only, v >= sigma."
Needed:
- Holes and islands keep a distance from the four contacts.
- The holes do not cut the sheet between the contacts. If only one point joins {1,2} to {3,4}, then R_a = 0 and the equation for v has no solution. In the same way an island may not join two contacts.
With these it holds, and it is easier than "a sketch". Energy at fixed current is a largest value over potentials: E = sup of 2 I(phi) - integral of sigma |grad phi|^2. For sigma = eps in the holes and eps falling to 0, two "sup" can change places, so E tends to the value with real holes, whatever their shape and number. Islands: the same with the least value over currents. Near the rim contacts nothing changes with eps, so the voltages there follow.

**3. The first bullet of "What it does not say" had no evidence for sheets. It is true.**
Sentence: "Making some spot better always raises v is false between two uneven sheets".
The evidence in S-0006 is from small networks with free links; such links are not a scalar sheet. My search over scalar sheets of 4 x 4 blocks found a clear case (`attack6.out`, part 4): one block with d ln v / d ln sigma = -0.39, -0.39, -0.38, -0.38, -0.37 on grids from 16 to 256. The effect is large and stays on finer grids. Cite this in place of the networks.

## Should repair

**4. Steps 4 and 6 can be one exact line. This removes the first variation and all questions of differentiability.**
Let p belong to T and q to the even strip. Test each equation with the other solution:

    F(T) - F(1) = -2 * integral of (T - 1) p_w^(T) q_w^(1) du dw.

No path T_h, no derivative. Checked on 300 rough strips, contrast up to a million: error 7e-7 (rounding), field of the wrong sign at most 4e-8 (rounding), wrong order of F in no case. Near contact 4 p_w grows like 1/distance and q_w is bounded, near contact 2 the other way round, so the integral exists, also if T varies or jumps there.

**5. Rough sigma: what is proved and what is sketch.** The text approximates sigma and then moves the half discs near the contacts. This is only a sketch, and it is not the best way. A direct way:
- u + i w is a map of bounded stretching (constant max(M, 1/m)). By Stoilow and the argument principle it is one-to-one onto the strip for every measurable sigma between m and M. So T = sigma^2 exists almost everywhere, and energies are kept.
- The line in 4 holds for measurable T. p is the solution with a point source on the rim (Littman, Stampacchia, Weinberger); its gradient is in L^s for every s < 2, and q^(1) is smooth near contact 4.
- p_w >= 0 passes to the limit from smooth T_n -> T, because a sign survives weak limits.
Named condition: none beyond 0 < m <= sigma <= M, measurable. I know the cited theorems from memory and have not looked them up; do that before the word "theorem" is used for rough sheets.

**6. Jumps at a contact do no harm.** The strength of the point-contact resistance does change there. But R_a and R_b never ask for the voltage at a contact that carries the current. The voltage is continuous away from the current contacts, for every measurable sigma. Test: 120 square sheets, all four contacts exactly at corners of blocks where sigma jumps, contrast up to 10,000: none outside the bounds.

**7. Step 5: "the adjoint ... obeys the maximum principle, so y has one sign" skips the argument.** The adjoint equation itself has no maximum principle (the even value is not kept). What is true: for any f >= 0 solve z_uu + T z_ww = -f with z = 0 on both edges. The maximum principle gives z >= 0. Integrating by parts, the integral of y f equals z_w at contact 4, which is >= 0 (for q: minus z_w at contact 2, also >= 0). f is free, so y >= 0. Corners do not occur, the strip has none. At the ends y dies out and z is bounded. Write these three lines.

**8. Matrix version: a condition is missing.** Bounds on sqrt(det A) alone do not keep the directions bounded. Add: A is symmetric and between two positive constants in every direction. Then step 1 holds with T = det A.

## Checked, correct

**9. Step 1.** With J = sigma grad u and grad w = J turned by a quarter: density of the map = sigma |grad u|^2. Along: sigma |grad u|^2 / that = 1. Mixed: grad u . grad w = 0. Across: sigma |grad w|^2 / that = sigma^2. With a matrix A: 1, det A times (grad u . turned grad u) = 0, det A.
No critical point: w is 0 on one arc and 1 on the other. At a critical point inside, at least four level lines of w start; they can end only at contacts 1 and 3, so two of them enclose a region where w is constant. Contradiction. On the arcs the normal derivative of w is not 0 (Hopf), so u is strictly monotone there. A rim with corners: first map the sheet to a disc; a scalar sigma stays scalar.

**10. Signs.** R_a > 0: for the current 1 -> 2 the potential rises strictly along the arc 2, 3, 4, 1. R_b > 0 the same way. With d for two-point resistances: R_a = (d13 + d24 - d14 - d23)/2, R_b = (d13 + d24 - d12 - d34)/2. So u2 - u4 = R_a - R_b, with sign plus; "up to sign" can go. u solves the strip for every T, so D is fixed.

**11. The identity.** With p = (1/2, 0, 1/2, -1) and q = (-1/2, 1, -1/2, 0) as currents at 1, 2, 3, 4: 2 <p,q> = d24 + d13/2 - (d12 + d23 + d14 + d34)/2. F minus this is d13/2. So **c = 2 and the extra term is d13/2.** Checked on 1000 random symmetric responses, error 8e-15.

**12. Sign of p_w and q_w.** Both are >= 0 with the potential as in the text; both currents run from the edge of contact 2 to the edge of contact 4.

**13. Uniqueness.** exp(-pi v R_a) + exp(-pi v R_b) falls strictly from 2 to 0, so v is unique. At fixed D a larger F raises R_a and R_b by the same amount, so v falls strictly.

**14. Free extra, if wanted.** For smooth sigma y > 0 inside, so v = m only if sigma = m everywhere, and the same for M. With a matrix: only if sqrt(det A) is constant.

## Attempts at a counterexample

- 300 strips with T jumping at contact 2 or along the whole strip (so at contacts 1 and 3): none.
- 120 squares with jumps at every contact: none.
- Holes that nearly cut the sheet (by hand): with a neck of width delta, R_b grows like (2/pi) ln(1/delta) and R_a falls like delta^2 up to a constant; the equation gives v near 1, inside the bound.
- Outside the statement it fails at once: wide contacts or contacts inside the sheet give v different from sigma already in an even sheet. The text says these are not covered.

## Trivial or known?

**15.** I found no classical theorem that contains it.
- *More conductor, less resistance* gives an order for d_ij, not for R_a, R_b or v; with contacts that differ, D moves (point 3).
- *Extremal length, bounded stretching:* gives cross-ratio bounds with powers and constants, not the sharp m and M.
- *Duality (Keller, Dykhne):* explains why only det A counts. That is step 1, not the inequality.
- *Alessandrini and Nesi:* give one-to-one maps, step 1 only.
The coordinates (potential, stream function) are old. The new step, as far as I can see, is that D stands still in them and that F is a product of two fields with the same sign. With points 4 and 7 the proof fits on half a page. It is short, but not trivial: the case of one hole was a printed conjecture (2013) with a proof of its own (2021), and islands and several holes were asked in print in 2022 (our digger's reading). One search of mine for such a bound found none. The 2013 paper by Koon and others and the thesis named by Ausserlechner are still unread; read them before "new" is said.

## Words I would accept

> A flat sheet without holes has a scalar sheet conductance that varies from place to place between two positive bounds m and M. For four point contacts on its rim, the value v from van der Pauw's equation obeys m <= v <= M. Insulating holes, any number, can only lower v below that of the even sheet, and metal islands can only raise it, as long as they keep away from the contacts and do not cut the sheet or join contacts. It does not hold for wide contacts, and improving a spot of an already uneven sheet can lower v. We found no earlier proof in about ten searches; one hole was known.
