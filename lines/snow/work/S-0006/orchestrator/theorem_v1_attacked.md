# The van der Pauw value lies between the worst and the best spot

*First version, kept as critic 1 attacked it ([critique](../critic/critique.md)). The current text is [theorem.md](../theorem.md).*

25 December 2026. Conjecture and proof idea: creative researcher ([breakB.md](../creative/breakB.md)). This text: orchestrator, who derived every step again. Not yet attacked.

## Statement

A flat sheet without holes has a scalar sheet conductance sigma that may vary from place to place, with 0 < m <= sigma <= M. Four point contacts 1, 2, 3, 4 sit in this order on its rim. R_a = (voltage between 4 and 3) / (current from 1 to 2) and R_b = (voltage between 1 and 4) / (current from 2 to 3), signs chosen so that both are positive. The van der Pauw value v is the one solution v > 0 of

    exp(-pi v R_a) + exp(-pi v R_b) = 1.

**Then m <= v <= M.** For an even sheet v = sigma (van der Pauw 1958). For a sheet whose conductance also depends on direction (a symmetric matrix A) the same holds with the square root of det A in place of sigma.

*Extreme cases.* Insulating holes count as sigma = 0, perfectly conducting islands as sigma = infinity: with holes only, in an even sheet, v <= sigma; with islands only, v >= sigma.

## Proof for smooth sigma

By scaling it is enough: sigma >= 1 everywhere gives v >= 1, and sigma <= 1 everywhere gives v <= 1.

**1. New coordinates.** Send current 1 in at contact 1 and out at contact 3. Let u be minus the potential and w the stream function, w = 0 on the rim arc with contact 4 and w = 1 on the arc with contact 2. In a sheet without holes the potential has no critical point, so (u, w) maps the sheet one to one onto the strip 0 < w < 1; contacts 1 and 3 go to its two ends, contact 2 to (u2, 1), contact 4 to (u4, 0). In these coordinates the conductance is again a symmetric matrix with the old determinant sigma^2. Since u is a potential whose current runs along the strip with density 1, the matrix is diag(1, T), T = sigma^2.

**2. What is kept.** Now keep the strip and the two contacts and change T alone. The function u still solves the equation. So D = u2 - u4, the voltage between 2 and 4 for the current from 1 to 3, does not depend on T, and neither does the (regularized) resistance from 1 to 3.

**3. Two numbers fix v.** D = R_a - R_b up to sign, by reciprocity and superposition. Put F = R_a + R_b. Multiplying the equation for v by exp(pi v F / 2):

    2 cosh(pi v D / 2) = exp(pi v F / 2).

Here F > |D|. For fixed D a larger F gives a smaller v. For T = 1 the strip is even, so v = 1.

**4. F falls when T rises.** Let p be the potential when current 1/2 enters at each end and 1 leaves at contact 4, and q the potential when 1 enters at contact 2 and 1/2 leaves at each end. Expanding all resistances in the symmetric response of the sheet,

    F = c <p,q> + (a term with the resistance from 1 to 3, which does not depend on T),   c > 0,

where <p,q> is the energy product, the integral of p_u q_u + T p_w q_w. The standard first variation at fixed currents is d<p,q> = - integral of p_w q_w dT.

**5. The sign.** Both currents run from the upper to the lower edge everywhere. For p: let y = p_w. From p_uu + (T p_w)_w = 0 one gets y_uu + (T y)_ww = 0. T y is 0 on the upper edge, has one sign on the lower edge (the current leaving at contact 4), and dies out at the ends. The equation for y is the adjoint of y_uu + T y_ww, which obeys the maximum principle. So y has this one sign everywhere. For q the same with the upper edge. The two signs agree. So p_w q_w >= 0 everywhere, for every T.

**6. End.** Go from 1 to T along T_h = 1 + h (T - 1). If T >= 1, F falls along the way, D stays, so v rises from 1. If T <= 1, v falls from 1. Done.

**General sigma.** Approximate by smooth functions inside the same bounds; the voltages between rim points converge (sigma near the contacts is made even in a small half disc and the disc then shrinks). Holes and islands are limits m -> 0 or M -> infinity. *This paragraph is a sketch.*

## What it does not say

- "Making some spot better always raises v" is false between two uneven sheets, because then D changes too.
- Contacts of finite size, contacts inside the sheet, magnetic fields, layers, and thick samples are not covered. With real holes the bound has only one side.
- The value v is not the mean of sigma. It says only where v cannot be.

## Where it comes from in this line

Four things pair in three ways. Let d be the resistance between contacts and weigh each pairing by exp(pi v S / 2), S = the sum of its two resistances. The equation for v says that the largest weight is just balanced by the other two: the pleccative border, Q = 0. So v is the scale at which three pairings cancel. The arithmetic of signs does no work in the proof.
