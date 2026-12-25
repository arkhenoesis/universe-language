# Critique of S-0009/digger/sources_A_B.md: the two new pieces

25 December 2026. Critic 1. Written by: anthropic/claude-opus-5-6. By hand. I attacked the digger's file, not proof.md.
Read by me: Krainer and Mendoza, arXiv:1301.5820v2, statements 3.1, 4.7, 6.5, 6.6, 6.8, 7.1, 7.2, 7.5 and the short proofs of section 6 and 7. **Not** read by me: Uhlmann's notes, Hörmander.

| Piece | Verdict |
| --- | --- |
| A, "the rest is smoothing" | **right; one step can be replaced, and then no evolution is needed at all** |
| B, bookkeeping for Gårding | **right**, the theorems say what is quoted |
| B, uniform in u | **was only asserted; closable, lines below** |

## A. The rest is smoothing

Checked: E' = -(B E + E Lam) - S, sign and order of the factors; b_0; the start (all u-derivatives of T vanish at u0, so B = s|D| up to smoothing).

**Does the evolution of the unbounded Lam exist?** Yes, and it is what the digger guesses. The right factor V(u,s) must obey dV/du = -V Lam(u). This is the map "potential on circle u -> potential on the *inner* circle s", in the good direction. It is a contraction, since d/du ||F||^2 = 2<F, Lam F> >= 0. The words "evolution of -Lam on the right" hide the direction; the other direction, outwards, does not exist on L2.

**Easier: do not use it.** Take phi smooth, F the solution inside u with F = phi on circle u. Put y(s) = F_s - B F on circle s. Then, from F_ss = A F and B' + B^2 = A + S alone,

    y' = -B y - S F.

- y is smooth in s and w up to the rim (ordinary regularity). So only an estimate is needed, no existence of an evolution, and Lam need not be differentiated.
- B is of fixed order 1 with positive leading symbol. So ||y(u)||_m <= C ( ||y(u0)||_m + integral ||S F||_m ds ) for every m.
- y(u0) = E(u0)F(u0) with E(u0) smoothing, S is smoothing, and ||F(s)|| <= ||phi||. So ||E(u) phi||_m <= C ||phi||, uniformly in u. QED

*Symmetry:* "made symmetric modulo smoothing" is automatic. B* solves the same recursion with the same first term, so B* = B modulo smoothing. Then E maps H^-m to L2, and interpolation gives H^-m to H^m. *E':* right, since E Lam = E B + E E.

*From Lam to R, uniformly:* the digger says "by the usual parametrix". The uniform part needs one line: T >= 1 gives <phi, Lam phi> >= <phi, |D| phi> by comparing energies. So R is bounded uniformly on mean 0. With Q a parametrix of Lam, Lam Q = 1 + S1, we get R = Q - R S1, and R S1 is smoothing, uniformly.

So Fact A now rests only on textbook facts: regularity up to a smooth rim, and operators of **fixed** order on the circle. Uhlmann's notes are then a reference, not a support. Good, since their key step is only cited there.

## B. Gårding from Krainer and Mendoza

- **Quotations:** right. Their class from order 0 to a2 means |p| <= C <eta>^{mu - a2(y)}, delta free in (0,1), no sign condition. Closed manifold. Products, adjoints, parametrix and regularity for distributions are as quoted.
- **Adjoint:** 6.6 gives B0* in the class from -a to 0, not from a to 2a. For scalars only the difference counts, so it is also in the class from a to 2a. The digger says this. Right.
- **Order of the rest:** N - B0*B0 has order -1 + delta. This uses that formula (2) has a remainder smaller by |xi|^{-1+eps} **with all its derivatives**. The digger asks for that sentence. Right: it must be in the proof.
- **Q:** Q = P*(N - B0*B0)P with P the parametrix of B0. The orders go a -> 0 -> 2a -> a. For a scalar, "a to a with mu = -1 + delta" is an ordinary operator of order -1 + delta. Right.
- **End:** ||Q B0 f|| <= (1/4)||B0 f|| + C||f||_{-4}, and P has order at most 1/2 + max k < 3/2. Right.

**Uniform in u.** The digger is right that Krainer and Mendoza do not state it, and that small changes of k do not help. "This is how the calculus is made" is true but is an assertion: the class itself changes with u. *Lines that close it, with constant orders only:*
- All symbols here lie in ordinary classes S^M_{1,delta} of **constant** order M (for example N in S^-1, B0 in S^{-1/2}, P in S^{3/2}), with bounds uniform in u.
- In an ordinary class the product is a finite sum of J explicit terms plus a rest in S^{M1+M2-J(1-delta)}, and finitely many bounds of the factors control the rest. The same for adjoints.
- In the explicit terms the powers |xi|^{+-a(x)} multiply out by hand, uniformly in u. The rest is as low as we like, for J large. The parametrix needs only finitely many steps, (1 + r + ... + r^L)P with r of order -1 + delta.
So every constant depends on finitely many bounds of k, 1/c0 and the symbol, all uniform in u. This also shows: **Lemma B follows from the ordinary (1,delta) calculus alone.** Varying order is only bookkeeping, and Krainer and Mendoza are the printed version.

## Small remarks

- Right and important: the bounds depend on derivatives of T at the rim. The rough case must go through S-0006, never through Fact A.
- Right: the version for metrics does not fit, since diag(1,T) has determinant T and not 1.
- Hörmander's theorem numbers stay unchecked. Leave them out.

## Are the outside facts of the proof closed?

**Yes, as far as reading by hand can say,** if the proof takes in: the estimate for y, the line T >= 1 for R, "all derivatives" in (2), and the constant-order lines for uniformity. What stays outside is textbook material of fixed order, not a special theorem. Besides that the proof uses S-0006 "Rough sigma" for sheets that are not smooth.

**Words I accept**
- *Fact A:* "Proved here from regularity up to a smooth rim and the calculus of operators of fixed order on the circle; the factorisation is the known one (Uhlmann, lecture notes, section 2)."
- *Lemma B:* "Follows from the standard calculus of type (1,delta), delta < 1; for varying order see Krainer and Mendoza, arXiv:1301.5820, Theorems 6.5, 6.6, 6.8, 7.2, 7.5. The inequality (i) and the uniformity in u are our own short additions."
- *Theorem:* "Proved by hand, read by one critic, not by an outside expert." Do not write "verified" or "established".
