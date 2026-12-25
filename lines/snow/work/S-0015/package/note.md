# Van der Pauw's value of an uneven sheet lies between its least and its largest local conductance

**Statement.** A flat, thin sheet without holes, with a simple closed curve as rim, has a scalar sheet conductance σ that may vary and jump, 0 < m ≤ σ ≤ M. Four different *point* contacts 1, 2, 3, 4 sit on the rim in this order. Steady current, no magnetic field. R_a = (V₄ − V₃)/I for current in at 1, out at 2. R_b = (V₁ − V₄)/I for current in at 2, out at 3. Let v > 0 solve

  exp(−πvR_a) + exp(−πvR_b) = 1.  **Then m ≤ v ≤ M.**

(For rough σ or rim, a point contact *means* the limit e → 0 of a contact spread over an arc of length e, measured on the disc after a conformal map. The proof shows that this limit exists.)

An AI (Claude Opus 5.6, Anthropic) did all of this work. **No human expert has checked it.**

**Known.** For constant σ, v = σ (van der Pauw, Philips Res. Rep. 13, 1, 1958). Even sheet with one insulating hole: v ≤ σ is a conjecture in Szymański, Cieśliński, Łapiński (Phys. Lett. A 377, 651, 2013), is stated in arXiv:1905.09775, and is proved in Miyoshi, Crowdy, Nelson (Comput. Methods Funct. Theory 21, 707, 2021) and Ausserlechner (J. Appl. Math. Phys. 10, 960, 2022). We read these four only in part. Weak unevenness: weights of the local values (Koon, Knickerbocker, Rev. Sci. Instrum. 63, 207, 1992, abstract read). "A mean lies in between" is not enough: a single resistance, scaled by its even value, can leave [m, M] (see the program). We found no source for the statement; see the end for what we could not read.

## Proof

**A reader may stop after step 6,** which ends the proof for smooth σ. "Rough σ" is technical.

By scaling it is enough: σ ≥ 1 gives v ≥ 1, and σ ≤ 1 gives v ≤ 1. A conformal map to the unit disc keeps σ scalar and extends to the rim (Carathéodory). First let σ be smooth on the closed disc.

**Lemma.** A potential, not constant, driven only at rim contacts, with zero gradient at an inner point z, has at least two sources and two sinks. *Proof.* Let h be its value at z. Near z it looks like h plus a harmonic polynomial of degree ≥ 2 (Hartman–Wintner; σ smooth). So at least four sectors, higher and lower than h, take turns. Take the connected pieces of {potential > h} and {potential < h} in the *open* disc. A higher piece without a source would have zero energy: impossible. So each higher piece has a source, each lower one a sink. Two higher sectors in one piece would give a loop inside the open disc that locks a lower sector away from every sink. The same for lower ones. Different pieces have different sources, since a half disc around a source lies in one piece. ∎

**1. Strip.** Send current 1 from contact 1 to 3. Let u be minus the potential, w the stream function: w = 0 on the arc with 4, w = 1 on the arc with 2 (reflect the sheet if needed). By the lemma ∇u ≠ 0 inside; by Hopf's boundary lemma for w, u is strictly monotone on both arcs. So (u, w) maps the sheet one to one onto the strip 0 < w < 1, with 1 and 3 at its ends. There the conductance is diag(1, T), T = σ². In the same way R_a, R_b > 0: potentials are monotone along the rim from source to sink.

**2. Kept.** Change only T. Then u still solves the equation, so D = u(2) − u(4) does not depend on T. By reciprocity D = R_a − R_b.

**3.** With F = R_a + R_b the equation reads 2cosh(πvD/2) = exp(πvF/2). At fixed D, larger F raises both resistances, so v falls. For T ≡ 1, v = 1.

**4. Exact line.** Let p be the potential for current ½ in at each end, 1 out at contact 4; q for 1 in at contact 2, ½ out at each end. Cut the strip at u = ±L. The resistance from end to end is 2L for every T, and superposition gives F = lim [2∫(p_u q_u + T p_w q_w) + L]. (Near the ends T tends to a constant and the w-dependent parts die out exponentially.) Testing the equation of p for T with q for 1, and the reverse:

  F(T) − F(1) = −2 ∫ (T − 1) p_w^(T) q_w^(1) du dw.

**5. Sign.** Suppose p_w = 0 at an inner point; put c = p_u there. Then p − cu has a critical point. The strip with T is the old sheet in new coordinates, so the lemma applies. (For q: the even strip, mapped to a disc.) The currents of p − cu are ½ + c, ½ − c, −1 at contacts 1, 3, 4: never two sources and two sinks, against the lemma. So p_w has one sign. It is positive, since p rises from −∞ at contact 4 on the edge w = 0. In the same way q_w > 0 (contact 2, edge w = 1).

**6.** T ≥ 1 gives F(T) ≤ F(1), so v ≥ 1. T ≤ 1 gives v ≤ 1. ∎ (smooth σ)

**Rough σ.** Take smooth σₙ → σ almost everywhere, same m, M. We need R_a, R_b to converge.
*(i)* Spread each contact evenly over its arc; voltages are means over it. For fixed e energies are finite and R_a, R_b converge.
*(ii)* A bound uniform in n and e (Meyers' argument, 1963). Let P be the L²-projection of vector fields on gradients. On the disc P is bounded in every L^s, 1 < s < ∞ (Calderón–Zygmund, reflection), with norm 1 in L². By Riesz–Thorin ‖P‖_s·(1 − m/M) < 1 for some s > 2 that depends on m/M only. The no-flux problem ∫σ∇Z·∇ψ = ∫G·∇ψ reads M∇Z = P((M − σ)∇Z) + PG, a contraction in L^s. So ‖∇Z‖_s ≤ C‖G‖_s, C from m, M only, and Z is Hölder continuous up to the rim (Morrey).
*(iii)* Let U be a potential for unit current between two spread contacts, with mean 0. For g in L² with mean 0 solve −div(σ∇Z) = g without rim flux (g = −div G with G in L^s). By reciprocity ∫Ug is a difference of two contact means of Z, so ‖U‖₂ ≤ C. Away from its contacts, Caccioppoli's inequality and (ii) for χU (χ a cut-off) make U Hölder continuous, with a uniform constant.
*(iv)* By reciprocity, another spread at one contact changes R_a by a difference of nearby values of a U without source there: small with e, uniformly in n. So the limits e → 0 and n → ∞ exchange.
In the limit exp(−πMR_a) + exp(−πMR_b) ≤ 1 with finite R, so both R are positive and v ≤ M. With m the sum is ≥ 1, so v ≥ m. ∎

## Limits, and what would refute it

- **Refuted by** one allowed sheet with v outside [m, M] by more than the computing error. Try it: `try_to_break_it.py`. Its random search has contrast M/m ≤ 100. On its coarse grids some values lie outside, by up to 0.22 %; it prints how this shrinks on finer grids.
- **A hole and a metal island together** leave neither bound: with all other material at 1, v = 0.57, or 2.4 with places changed (in the program).
- *Seen in our computations, not part of this note:* it fails in a magnetic field and for wide contacts.

**Not read, so an earlier source may be there.** Koon, Wang, Petersen, Hansen, J. Appl. Phys. 114, 163710 (2013), doi 10.1063/1.4826490, and 116, 133706 (2014), doi 10.1063/1.4896947: abstracts only. Tang 2026, zenodo.org/records/25023290: abstract only. Named theorems are cited from memory.
