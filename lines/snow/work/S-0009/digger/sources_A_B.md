# S-0009, digger: sources for Fact A and Lemma B

Marks: [part] the named statements were read in the source itself, [extract] only in a search result, [memory] not checked, [mine] own argument, not attacked, [program] script in `scripts/`. No source was read from cover to cover.

## Answer

1. **Lemma B (ii) is in print, openly, for exactly our case:** Krainer and Mendoza, arXiv:1301.5820, Theorems 6.8, 7.2 and 7.5. Any closed manifold, so also the circle. **Any real order that varies smoothly; no limit between 0 and 1, negative orders allowed.** The Garding inequality (i) is **not stated there**; it follows from the same theorems with the few lines in part B.
2. **Fact A is in print as a sketch:** Uhlmann's lecture notes, Theorem 2.3 and formula (2.22). The step "the second factor is smoothing" is only cited there, not proved, and the citation number leads to an unrelated paper.
3. **Three conditions we must not overlook:**
   - **The bounds do *not* depend only on bounds of sigma.** Already the second symbol term contains the derivatives of sigma on the rim. They depend on finitely many derivatives of T near the rim. For the proof this is enough: sigma is smooth and fixed there, and the rough case comes later through S-0006.
   - **Do not cite the version for metrics** (Lee and Uhlmann 1989; Polterovich and Sher). In two dimensions the Laplace operator of a metric does not see the conductivity: diag(1,T) comes from a metric only if T = 1. Cite the version with a potential, or the form (2.9) with E = 0 and Q = D_w T D_w.
   - **Uniform in u: I found it printed nowhere.** It must be said in our text.

## A. The rim response

**Uhlmann, "Complex Geometrical Optics and Calderon's Problem"** (lecture notes, 61 pages, archive of the IMS Singapore, 2018, file tutn2.pdf) [part: section 2].
- Setting: bounded region in R^n, **n >= 2**, smooth rim, conductivity smooth on the closed region with a positive lower bound.
- (2.9): near the rim the operator is D_n^2 + i E D_n + Q + q, Q of order 2 along the rim, symbol g2 + g1, g2 > 0, smooth in the depth.
- **Theorem 2.3:** there is a pseudodifferential operator B of order 1, smooth in the depth, so that the operator is a product of two first-order factors, "modulo a smoothing operator".
- (2.14)-(2.17): b_1 = root of g2, then b_0, b_-1, ... by recursion. So the symbol is classical.
- **(2.22):** the Dirichlet-to-Neumann map is B on the rim, modulo smoothing. For a conductivity: gamma^(-1/2) Lambda_gamma gamma^(-1/2) plus a function equals the map for q. So the leading symbol of Lambda_gamma is gamma |xi|. The text says so after Theorem 2.5.
- *Fit to us:* F_uu + d_w(T F_w) = 0 is (2.9) with E = 0, q = 0, g2 = T xi^2, g1 = -i T_w xi. Hence b_1 = sigma |xi| and, with u outward, b_0 = -(sigma_u + i sign(xi) sigma sigma_w)/(2 sigma).
- *Then* R = inverse on mean 0 has order -1 and leading symbol 1/(sigma |xi|), by the usual parametrix for elliptic operators.
- *Gap in print:* that the remaining factor is smoothing is left to "[42]". In the bibliography of this file, [42] is Tolmasky, on another subject; the numbers seem to have shifted. The textbook meant may be Treves [memory].

**Others**
| Source | What it gives | Mark |
| --- | --- | --- |
| Polterovich and Sher, arXiv:1304.7233, section on the symbol | repeats the recursion of Lee and Uhlmann, (1.7)-(1.9) there; equal modulo smoothing. Metrics only | [part] |
| Feldman, Salo, Uhlmann, book draft, chapter 3 | says that the map is a classical operator of order one; calls this a heuristic remark and does not use it | [part] |
| Salo, arXiv:1908.03041 | says it, for a general audience | [extract] |
| Lee and Uhlmann, Comm. Pure Appl. Math. 42 (1989) 1097; Sylvester and Uhlmann (1988) | the originals. I found no open copy | not read |

**Check [program]** `riccati_symbol`: an uneven smooth T, equation solved with 97 waves. Lam - b_1 stays at 0.16 (order 0). Lam - b_1 - b_0 falls like 1/m: times m it is 0.137, 0.129, 0.126, 0.124, 0.123, 0.122 for m = 4 to 30. So both terms and signs are right.

**A short proof that fills the gap, with uniform bounds [mine].** Growth gives the exact equation Lam' + Lam^2 = A, A = -d_w T d_w. Let B(u) be the operator from the recursion, made symmetric modulo smoothing. Then B' + B^2 = A + S, with S smoothing, smooth in u. For E = Lam - B:

    E' = -(B E + E Lam) - S.

At u0 the sheet is even, so Lam = s|D| and E(u0) is smoothing. Solve it with the evolution of -B on the left and of -Lam on the right. The left one is bounded on every Sobolev space (B is a known operator with positive leading symbol). The right one is a contraction on L2, since Lam >= 0. So E maps L2 to every H^m, uniformly in u. By symmetry it maps H^-m to L2, modulo smoothing. Interpolation gives H^-m to H^m. So E is smoothing, uniformly in u. From the equation, E' too.
This uses only the start (even core) and textbook facts for operators of fixed order 1. *To check:* that the right evolution exists for the unbounded Lam(u) (it is a physical evolution: potential on one circle from another).

## B. Varying order |xi|^{m(x)}

**Krainer and Mendoza, "Elliptic systems of variable order", arXiv:1301.5820v2** [part: sections 1, 3 to 7, most statements and the short proofs]. Numbers from the arXiv PDF.

- **Definition 3.1:** symbols p(y,eta) with <eta>^{a2(y)} (D_y^alpha d_eta^beta p) <eta>^{-a1(y)} bounded by C <eta>^{mu - |beta| + delta |alpha|}. a1, a2 smooth, delta in (0,1) free, mu real. No sign condition on a1, a2.
- **Definition 4.7:** elliptic: the inverse obeys the matching bound for large eta.
- **Theorem 6.5** products, **6.6** adjoints, **6.8** parametrix modulo smoothing operators (if and only if elliptic).
- **Definition 7.1, Theorem 7.2:** Sobolev spaces of varying order; continuity; compact embedding.
- **Theorem 7.5:** if P u = f in the space of order s + a2, **for a distribution u**, then u is in the space of order s + mu + a1.
- *Condition:* a closed manifold without rim; a1, a2 smooth. We have both on every circle.

*Fit to N.* Take scalars, mu = 0, a1 = 0, a2 = 1 + 2k(x). Formula (2) of the proof says that N lies in this class for every delta > 0, and that it is elliptic exactly because sin(pi k) >= c0. **What (2) must contain:** the bounds for *all* derivatives in x and xi, not only the size of the symbol. The kernel bounds in Step 3 give this, but the proof should say it.

*(ii)* is Theorem 6.8 with 7.2, and 7.5 for distributions.

*(i), the lines not in print there.* Let a = 1/2 + k. B0 with symbol root of the leading symbol lies in Psi^0 from order 0 to order a. By 6.6 and 6.5, B0* B0 lies in Psi^0 from 0 to 2a, with the same leading symbol as N. So N - B0* B0 has order mu = -1 + delta there. By 6.8 it equals B0* Q B0 modulo smoothing, with Q of order -1 + delta on ordinary spaces. The rest is as critic 1 wrote. Since a < 3/2, ||B0 f|| controls ||f||_{-3/2}.
(For scalars only a2 - a1 matters, so the classes in the product fit together.)

**Second open source, for the parametrix alone:** Ruzhansky, Turunen and Wirth, arXiv:1004.4396, **Theorem 5.1** [part]. Compact Lie groups, so the circle, m >= m0, 1 >= rho > delta >= 0. Conditions: |p^{-1}| <= C<xi>^{-m0} and |p^{-1} (differences^alpha d_x^beta p)| <= C<xi>^{-rho|alpha| + delta|beta|}. Result: a parametrix of order -m0 modulo smoothing. For N: m = -1 - 2 min k, m0 = -1 - 2 max k, rho = 1, any delta > 0. No limit on the orders. They call it the analogue of Hoermander's theorem.

**Hoermander, vol. III.** I could not open the book. The table of contents confirms: section 22.1 is "Operators with pseudo-differential parametrix" [extract]. **The theorem number 22.1.3 is still from memory. Do not print it as checked.**

**Evans and Jacob, arXiv:math/0608056: do not use it.** [part] It *does* carry conditions we do not have.
- Its Garding inequality (section 1) is for a fixed order m > 0 relative to one growth function, on R^n, with real symbols of Hoh's class.
- Its theorem for varying order (section 3, from Hoh) needs powers in (0,1] of an elliptic negative definite symbol, and **a spread of the exponent below 1/2**. Our k may spread by almost 1. It is about semigroups, not about a Garding inequality.
- My hint to it in item M was too hopeful.

**Older sources for the scalar case**, named as classical by Krainer and Mendoza: Beals 1975, Unterberger, Leopold 1991. Not read.

**Uniform in u [mine].** Krainer and Mendoza state no uniform constants. A small-change argument cannot replace them: if k changes a little, |xi|^{2k} changes by an unbounded factor. One must say: all operators are built by fixed formulas from the symbol, so each constant depends on finitely many symbol bounds, c0 and the bounds of k. This is how the calculus is made, but it is our sentence, not theirs.

## What to write in the proof

- *Fact A:* "For smooth T, uniformly for u0 <= u <= u1 with bounds that depend on finitely many derivatives of T: Uhlmann, lecture notes, Theorem 2.3 and (2.22), for the form (2.9) with E = 0, Q = D_w T D_w. Remainder and uniformity: lines below."
- *Lemma B:* "Krainer and Mendoza, arXiv:1301.5820, Theorems 6.5, 6.6, 6.8, 7.2, 7.5, with a1 = 0, a2 = 1 + 2k. (i) follows by one root." Drop Hoermander's number or mark it as unchecked.
