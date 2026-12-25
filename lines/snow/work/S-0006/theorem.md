# The van der Pauw value lies between the worst and the best spot

25 December 2026, third version. Conjecture and first proof idea: creative researcher ([breakB.md](creative/breakB.md)). Repairs: critic 1 ([first](critic/critique.md) and [second critique](critic/critique_v2.md)). The hint that led to the lemma: digger ([tools](digger/prior_art_tools.md)). This text: orchestrator. The [first version](orchestrator/theorem_v1_attacked.md) is kept.

## Statement

A flat sheet without holes has a scalar sheet conductance sigma that may vary from place to place, also with jumps, with 0 < m <= sigma <= M. Four point contacts 1, 2, 3, 4 sit in this order on its rim. R_a = (potential at 4 minus potential at 3) / (current in at 1, out at 2). R_b = (potential at 1 minus potential at 4) / (current in at 2, out at 3). Both are positive. The van der Pauw value v is the one solution v > 0 of

    exp(-pi v R_a) + exp(-pi v R_b) = 1.

**Then m <= v <= M.** For an even sheet v = sigma (van der Pauw 1958).

*Direction.* If the conductance is a symmetric matrix A, between two positive constants in every direction, the same holds with the square root of det A in place of sigma.

*Holes and islands.* With insulating holes, any number and shape, v <= M still holds, with M taken over the material. With perfectly conducting islands v >= m still holds, with m taken over the rest. With both kinds together neither bound is left. Conditions: both keep a distance from the four contacts, the holes do not cut the sheet between contacts, and the islands keep off the rim. (A metal bar from rim to rim between contacts 1, 2 and contacts 3, 4 makes R_a = 0, and then v does not exist. As long as its conductance is finite, v >= m still holds.)

## One lemma

**A critical point needs two sources and two sinks.** Let sigma be smooth up to the rim. Let a potential, not constant, be driven by currents at point contacts on the rim only. If its gradient is zero at an inner point, then at least two contacts bring current in and at least two take it out.

*Proof.* Let the potential be h there. Near such a point it looks like a harmonic polynomial of degree two or more (after a linear change), so at least four sectors meet, higher and lower than h in turn. Take the connected piece of {potential > h} that holds a higher sector. If no source lay on its rim, its energy would be zero and the potential constant in it, which is impossible. So each higher piece has a source, and each lower piece a sink. Two higher sectors cannot belong to one piece: a loop through both inside the sheet would enclose a lower sector, and that lower piece would have no way to the rim. The same for two lower ones. At a source the potential goes to plus infinity, so a whole half disc around it belongs to one higher piece; different higher pieces have different sources. The same for sinks. So there are two sources and two sinks. Done.

So with two or three contacts there is no critical point inside. (Such statements are known; see Alessandrini 1987 in the digger's file.)

## Proof for sigma that is smooth on the closed disc

First map the sheet to a disc by a conformal map; a scalar sigma stays scalar, and for a rim without self-crossings the map goes over to the rim (Carathéodory). Contacts and arc lengths are meant on the disc. Here sigma is smooth on the disc and its rim; all other sheets belong to "Rough sigma". By scaling it is enough: sigma >= 1 everywhere gives v >= 1, and sigma <= 1 gives v <= 1.

**1. New coordinates.** Send current 1 in at contact 1 and out at contact 3. Let u be minus the potential and w the stream function, w = 0 on the arc with contact 4 and w = 1 on the arc with contact 2. By the lemma there is no critical point. On the arcs u is strictly monotone (Hopf). So (u, w) maps the sheet one to one onto the strip 0 < w < 1; contacts 1 and 3 go to the two ends, contact 2 to (u2, 1), contact 4 to (u4, 0). There the conductance is the matrix diag(1, T) with T = sigma^2 (for a matrix A: T = det A).

**2. What is kept.** Keep the strip and the two points and change T alone. The function u still solves the equation. So D = u2 - u4 does not depend on T. By reciprocity and superposition D = R_a - R_b. (With d for the resistance between two contacts, R_a = (d13 + d24 - d14 - d23)/2 and R_b = (d13 + d24 - d12 - d34)/2.)

**3. Two numbers fix v.** Put F = R_a + R_b. Multiply the equation for v by exp(pi v F / 2):

    2 cosh(pi v D / 2) = exp(pi v F / 2).

At fixed D a larger F makes R_a and R_b larger by the same amount, so v is smaller. For T = 1 the strip is even and v = 1.

**4. One exact line.** Let p be the potential when current 1/2 enters evenly at each end and 1 leaves at contact 4. Let q be the potential when 1 enters at contact 2 and 1/2 leaves evenly at each end. Cut the strip at u = -L and u = L. There the resistance from end to end is 2L for every T, and

    F = limit for L to infinity of [ 2 <p,q>_L + L ],

where <p,q>_L is the integral of p_u q_u + T p_w q_w over the cut strip. (The integral alone goes to minus infinity; the term L repairs it. The parts that depend on w die out exponentially.) Now take p for T and q for the even strip, and test each equation with the other solution:

    F(T) - F(1) = -2 * integral of (T - 1) p_w^(T) q_w^(1) du dw.

**5. The sign.** p_w is nowhere zero inside. For if p_w = 0 at a point, take c = p_u there. Then p - c u has a critical point at this point. But it is driven at the contacts 1, 3 and 4 only: 1/2 + c enters at 1, 1/2 - c enters at 3, 1 leaves at 4. Back on the disc, 1 and 3 are ordinary rim contacts, and the map keeps critical points. This is against the lemma. So p_w has one sign. Just above contact 4 the potential p rises from minus infinity, so p_w > 0. In the same way q_w > 0, with contact 2 in place of contact 4 and the even strip in place of the sheet.

**6. End.** If T >= 1, the line in 4 gives F(T) <= F(1), D is the same, so v >= 1. If T <= 1, then v <= 1. Done.

*Free extra:* for sigma smooth on the closed disc, v = m only if sigma = m everywhere, and v = M only if sigma = M everywhere.

## Rough sigma

Take smooth sigma_n with the same bounds m and M that converge to sigma almost everywhere. Each has m <= v_n <= M. It remains to see that R_a and R_b converge, and to positive values.

**Spread contacts.** Spread each contact over an arc of length e around it. The voltage at a spread contact is the mean over its arc, with the same weights as the current. Then all energies are finite and reciprocity holds. The solutions for sigma_n converge in energy to the one for sigma, so the spread R_a converges for each fixed e.

**A bound that is the same for all n and e.** Let U be the potential with current 1 in at one spread contact and out at another, with mean 0 over the disc. For any g with mean 0 let Z solve -div(sigma_n grad Z) = g with no current through the rim. Then |Z| <= C ||g||, with the norm of square integrable functions and C from m and M only. (Hölder bound up to a no-flux rim for bounded measurable coefficients: Nittka, J. Differential Equations 251, 860 (2011), Proposition 3.6 in arXiv:0906.5285, with two dimensions and p = 4. The proof reflects at the rim and uses Theorem 8.24 of Gilbarg and Trudinger, which goes back to De Giorgi, Nash and Moser. That the constant depends on sigma only through m and M is read from the proof, not from the statement; the book was not opened.) By reciprocity the integral of U g is a mean of Z over one contact minus a mean over the other, so at most 2 C ||g||. So ||U|| <= 2 C. Away from its own contacts U is then Hölder continuous up to the rim, with constants from m, M and the distances between the contacts (De Giorgi, Nash, Moser; at the rim after a reflection).

**Shrinking.** By reciprocity a change in how the current is spread at one contact changes R_a by a difference of values, near that contact, of a potential that has no source there. This goes to 0 with e, equally fast for all n. So the two limits can change places, and R_a and R_b converge. This also shows that point contacts make sense for rough sigma, and that a jump of sigma at a contact does no harm.

**Positive.** v_n <= M means exp(-pi M R_a) + exp(-pi M R_b) <= 1 for every n, so also in the limit. R_b is finite, so R_a > 0, and the same for R_b. So v exists, and this line says v <= M. In the same way v >= m.

**For a matrix A.** Smooth it. The root s of the determinant is a concave function of the matrix, so smoothing keeps the lower bound m. Then multiply by k(s)/s, with k smooth and rising, k(s) = s up to M and k <= M + 1/n. The bounds are now m and M + 1/n, and n goes to infinity.

## Holes and islands

**Holes.** Give them the conductance e. For holes with polygon edges: the energy at fixed current is the largest value of 2 I(potential) minus the integral of sigma |grad|^2 over all potentials. For e falling to 0 the two "largest values" can change places, so the energies tend to those with real holes. The point voltages follow as for rough sigma, but the constants must not come from e. So take g only in half discs G around the contacts, where the conductance lies between two positive bounds (0 is far away). The energy of its Z is at most the one with real holes. This is finite, because the holes do not cut the sheet between contacts. So U is bounded in G for all e, and the Hölder bounds in G do not see e. Each e gives v <= M. For a hole of any closed shape take larger polygon holes that shrink to it; their energies fall to the one of the hole.

**Islands.** The same with 1/e in the island and with the least value over all currents; the sheet without islands (conductance m there) gives the largest energy, so the bounds are easier. R_a stays above 0: if the potentials at 3 and 4 were equal, the potential would be constant on the arc between them, no current crosses this arc, so it would be constant in the whole band along the rim (unique continuation, known in the plane for every bounded sigma), against the current that enters at contact 1. This is where "off the rim" is needed.

## What was checked by computer

- [orchestrator/exact_line.py](orchestrator/exact_line.py): 450 rough strips. R_a and R_b come straight from their definition. The line in step 4 holds to 2e-11, D does not move (1e-11), D = R_a - R_b (4e-15), no field of the wrong sign beyond 5e-8 of its largest value, no value v outside.
- [critic/attack6.py](critic/attack6.py): 300 rough strips, and 120 squares with jumps at all four contacts, contrast up to 10,000: none outside. [critic/attack6_v2.py](critic/attack6_v2.py): with three contacts no inner critical point in 150 rough sheets; with in, out, in, out one in all 150.
- Creative researcher: 10 million quartets on sheets with exact solutions, 360 sheets, 80 climbs: none outside.
- [rebuilder/rebuild.md](rebuilder/rebuild.md): a blind rebuild with an own solver. It raised one false alarm, settled in [orchestrator/flagged_sheet.py](orchestrator/flagged_sheet.py); see the [record](record.md).
- [critic/lab_check.py](critic/lab_check.py): what holes, islands, wide contacts and a wrong order do.

These runs test the reading of the formulas. The proof does not rest on them.

## What it does not say

- "Making some spot better always raises v" is **false** between two uneven sheets, because then D changes too. Critic 1 found a scalar sheet of 4 x 4 blocks with one block for which d ln v / d ln sigma is about -0.38, on grids from 16 to 256.
- Wide contacts and contacts inside the sheet are not covered. For them v differs from sigma already in an even sheet. Magnetic fields, layers and thick samples are not covered either.
- With real holes the bound has only one side.
- v is not the mean of sigma. The statement says only where v cannot be.

## Where it comes from in this line

Four things pair in three ways. Weigh each pairing by exp(pi v S / 2), S = the sum of its two resistances. The equation for v says that the largest weight is just balanced by the other two: the pleccative border, Q = 0. So v is the scale at which three pairings cancel. This led to the question. The arithmetic of signs does no work in the proof.
