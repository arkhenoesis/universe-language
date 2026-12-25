# Attack written before looking at any other file

Checked by hand, line by line:
- Lemma: take pieces as connected parts of the OPEN disc. Then a loop stays inside, locks a lower piece away from the rim, and that piece has zero energy. Pieces that meet only at the rim do no harm: a half disc round a source is in one piece. Holds. The note does not say "open disc".
- Step 1: energy in (u, w) is p_u^2 + sigma^2 p_w^2. Holds.
- Step 2, with Green's table G: R_a - R_b = G14 + G23 - G12 - G34 = u(2) - u(4). Holds.
- Step 4: 2B(p, q) = F - (G11 + G33 - 2 G13)/2 = F - L. Factor 2 and + L hold. Sign of the exact line holds. p_w is like 1/r at contact 4, q_w is bounded there: integrable.
- Step 5: p - cu has currents 1/2 + c, 1/2 - c, -1. For c = 1/2 or -1/2 one is zero: one source, one sink. Never constant. Holds for all c.
- Rough sigma (ii): the fixed point and the constant hold. (iii) the leftover term sigma grad U . grad chi has mean 0, because chi is 0 at the contacts; U in H1 near the cut-off gives L^s. Holds. (iv) uniform in n: limits exchange. Holds.

To try: closed formula with a jump at a contact; own solver on the strip with paired comparison; how many "undecided" values of the program are point values outside the bounds.
