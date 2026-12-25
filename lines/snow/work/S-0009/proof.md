# Proof of K: a sheet with conductance at least 1 gives one positive eigenvalue

25 December 2026, creative researcher. Fourth version. **Proved by hand, read by one critic, not by an outside expert.** Critic 1 found no error and named places to close ([critic/critique_proof.md](critic/critique_proof.md), [critic/critique_sources.md](critic/critique_sources.md)); they are closed here, and each line was derived again first. Sources of the outside facts: [digger/sources_A_B.md](digger/sources_A_B.md). Marks: **[P]** proved here, **[C]** cited, standard. [P] after a [C] is only as good as the [C]. The computer checks are at the end; the proof does not rest on them.

**Wider form:** the same law holds for contacts anywhere, also inside the sheet: [creative/inner_uneven.md](creative/inner_uneven.md), section 2. It builds on the steps below.

## Statement

A sheet is a disc (or a flat sheet mapped to a disc) with conductance sigma between two positive bounds. For small contacts x_1, ..., x_n on the rim let d_ij be the resistance between two of them. Put L_ij = exp(pi d_ij) for i not equal to j, and L_ii = 0.

**Theorem K.** If sigma >= 1 everywhere, L has exactly one positive eigenvalue, in the limit of point contacts.

*Meaning of the limit.* d_ij = e_i + e_j - 2 G(x_i,x_j), where e_i belongs to contact i alone and grows without bound as the contact shrinks. The factors exp(pi e_i) multiply row i and column i. By Sylvester's law they never change the signs of the eigenvalues. So L stands for the finite matrix P_ij = exp(-2 pi G(x_i,x_j)), P_ii = 0. For the same reason G may be changed by f(x) + f(y).

*Notation.* k(x) = 1/sigma(x) on the rim. N = -P. |D| multiplies the wave e^{imx} by |m|. "Mean 0" means integral a = 0. ||a||_s is the norm of | |D|^s a | in L2, for a with mean 0. <a,Pa> is the double integral of a(x) P(x,y) a(y).

## The idea in five lines

Grow the sheet outwards from a small even core. Let Lam be the least value of <a,Na> over all weights a with mean 0 and size 1 in a very weak norm. At the core Lam >= 0. An exact identity gives dLam/du >= -C |Lam| whenever Lam < 0. So Lam can never become negative. No "first touching" is needed, and no strict sign. sigma > 1 is used to know that the least value exists and has a smooth minimiser.

## Step 0. Reductions [P, using S-0006]

(a) n <= 3: with positive entries off the diagonal, row and column factors turn L into "all 1, diagonal 0", with eigenvalues n-1, -1, ..., -1. Let n >= 4.

(b) *Only quartet combinations count.* Up to f_i + f_j the numbers G_ij are fixed by the combinations G_ij + G_kl - G_ik - G_jl: choose f so that G_12 = G_13 = G_23 = 0 and G_1j = 0; then the combinations give G_2j, G_3j, and then all G_jk. So if all quartet combinations converge, the normalised matrices converge.

(c) *"At most one positive eigenvalue" is a closed condition* on n x n matrices. "At least one" is free: the trace is 0 and L is not 0.

(d) *Approximation.* Take smooth sigma_j >= 1 with sigma_j -> sigma almost everywhere. In a disc of radius 1/j around an inner point o, blend sigma_j smoothly into a constant c >= 1; then sigma_j is constant near o and still >= 1 **everywhere**, also in the blended disc. Multiply by 1 + delta. The contacts stay fixed while j grows. By S-0006, "Rough sigma", the quartet combinations converge for j to infinity. Then delta -> 0 only divides all d_ij by 1 + delta.

**So it is enough to treat: sigma smooth on the closed disc, constant near o, and sigma >= 1 + delta.** (For a matrix A replace sigma by the root of det A; it is concave in A, so blending keeps the bound. The smoothed matrices change the map to the disc a little; S-0006, "For a matrix A", covers this limit.)

## Step 1. Growth coordinates [P]

Let u be the potential with source at o and the whole rim at one level, w its stream function, scaled so that w runs once through 2 pi. This Green function has no critical point inside (simply connected region, one pole), and none on the rim (Hopf). So (u,w) are smooth coordinates on the sheet without o, a half-infinite cylinder u <= u1. The rim is u = u1. The equation becomes

    F_uu + d_w ( T F_w ) = 0,   T = sigma^2 >= (1 + delta)^2.

(The energy is the integral of F_u^2 + T F_w^2.) Near o the sheet is even, so there u is a constant times ln|phi| with phi conformal. So for some u0 < u1 the part u <= u0 is an even cylinder: T = s^2 constant, s >= 1 + delta. From now on x, y, z are values of w.

## Step 2. The rim response [P; smoothness in u is C]

Let R_u be the map "current through the circle u -> potential there" of the part inside, on functions with mean 0. Its kernel G_u is symmetric (reciprocity); normalise by integral G_u(x,y) dx = 0. Put F = R_u F_u + m(u) and differentiate: F_u = R' F_u - R d_w T d_w F + m'. Hence on functions with mean 0

    R' = 1 + R d_w T d_w R,

and for x not equal to y, with g_x(z) = d/dz G(x,z),

    d/du G(x,y) = -1/(2 pi) - PV integral T(z) g_x(z) g_y(z) dz.            (1)

Even part: R = 1/(s|m|), so G_{u0}(x,y) = -(1/(pi s)) ln|2 sin((x-y)/2)|.

## Step 3. What G and P look like near x = y

**Fact A.** For smooth T the rim response R_u is a classical pseudodifferential operator of order -1 with leading symbol 1/(sigma |xi|), uniformly for u0 <= u <= u1. The bounds depend on **finitely many derivatives of T near the rim**, not only on bounds of sigma. (Here sigma is smooth and fixed. Rough sheets come only through Step 0.)

*Proved here from two textbook facts [C]: regularity up to a smooth rim, and the calculus of operators of fixed order on the circle. The factorisation is the known one:* G. Uhlmann, "Complex Geometrical Optics and Calderon's Problem" (lecture notes, IMS Singapore 2018), section 2: form (2.9) with E = 0, q = 0, Q = D_w T D_w; Theorem 2.3; (2.22). It is a reference, not a support, since its key step is only cited there. (Do not take the version for metrics: in two dimensions a metric does not see the conductivity.)

Let W_u be the inverse map, potential -> current, on the circle u, and A = -d_w T d_w, so F_ss = A F for a solution F.

1. *Factorisation.* On the closed ring u0 <= s <= u1 look for B(s) of order 1 with B' + B^2 = A + S, S smoothing. The leading symbol is sigma |xi|, and each further term follows from the ones before, from T and its derivatives. So B is smooth in s with uniform symbol bounds. B* solves the same recursion with the same first term, so B* = B modulo smoothing. At u0 all s-derivatives of T vanish, so there B = s0 |D| = W modulo smoothing (s0 = conductance of the core).
2. *The rest is smoothing.* Let phi be smooth, F the solution inside u with F = phi on the circle u. Put y(s) = F_s - B F. It is smooth up to the rim, and

       y' = A F - B' F - B (y + B F) = -B y - S F.

   The symbol of B is positive up to order 0. So d/ds ||y||_m <= C ||y||_m + ||S F||_m, for every m. Also ||F(s)|| <= ||phi||, because d/ds ||F||^2 = 2 <F, W F> >= 0. At u0, y = (W - B) F is a smoothing operator applied to F. Hence ||(W_u - B(u)) phi||_m <= C_m ||phi||, uniformly in u. By symmetry W - B maps H^{-m} into L2, and by interpolation H^{-m/2} into H^{m/2}; m is free. So W - B is smoothing, uniformly.
3. *From W to R.* T >= 1 gives <phi, W phi> >= <phi, |D| phi> (compare the energies). So R = W^{-1} has norm at most 1 on L2 with mean 0, for every u. Let Q, Q' be parametrices: W Q = 1 + S1, Q' W = 1 + S2. Then R = Q - R S1, and R S1 = Q' S1 - S2 R S1. Both terms are smoothing, uniformly.

*C^1 in u [P from Fact A].* R_v is differentiable in v on smooth functions, because T_v depends smoothly on v. By Step 2, R' = 1 + R d_w T d_w R. The right side is made of uniform operators and has the leading symbol 1 - T xi^2/(sigma^2 xi^2) = 0. So R' is again of order -1, uniformly. The same formula shows that <a,R'b> is continuous in v for smooth a, b. This is all that is used.

Consequences [P], uniform in u, with r = x - y:
- G(x,y) = -(k(x)/pi) ln|r| + E(x,r), where |d_r^a d_x^b (E(x,r) - E(x,0))| <= C |r|^{1-a} (1 + |ln|r||).
- g_x(z) = (k(x)/pi)/(x - z) + O(1 + |ln|x-z||). dG/du is at most of size C(1 + |ln|r||).
- P(x,y) = |r|^{2k(x)} ( e^{-2 pi E(x,0)} + rho ), where rho obeys the same bounds as E - E(x,0). P is continuous and P(x,x) = 0.

**Symbol of N [P].** If a kernel obeys |d_r^a d_x^b K(x,r)| <= C |r|^{t(x)-a} (1+|ln|r||)^{b+1}, then its symbol is at most C |xi|^{-1-t(x)} times powers of ln|xi|. (Cut into rings |r| ~ 2^{-j}. Each ring gives at most 2^{-j(1+t)} (1 + 2^{-j}|xi|)^{-q}. Sum over j.) And -|r|^{2k} has the transform 2 Gamma(1+2k) sin(pi k) |xi|^{-1-2k}. The cutting argument bounds every derivative: each one in xi gains |xi|^{-1}, each one in x costs a factor ln|xi|, because the bounds on K hold for all derivatives. So N has the symbol

    n(x,xi) = c(x) sin(pi k(x)) |xi|^{-1-2k(x)} (1 + O(|xi|^{-1+eps})),   c(x) > 0, any eps > 0,      (2)

**with the matching bounds for all derivatives in x and xi**: |d_x^a d_xi^b n| <= C |xi|^{-1-2k(x)-b} (ln|xi|)^a for large |xi|, and the same with one power |xi|^{-1+eps} more for the difference from the leading term.

**HERE sigma > 1 ENTERS.** 0 < k(x) <= 1/(1+delta) < 1 gives sin(pi k) >= c0 > 0. The leading symbol is positive and elliptic, of varying order between -1 and -3.

**Lemma B.** *Follows from the standard calculus of type (1,eps), eps < 1 [C]. For varying order see T. Krainer and G. Mendoza, "Elliptic systems of variable order", arXiv:1301.5820, Theorems 6.5, 6.6, 6.8, 7.2, 7.5. The inequality (i) and the uniformity in u are our own short additions.* With constants that do not depend on u, for smooth a with mean 0:
- (i) <a,Na> >= c ||a||^2_{-3/2} - C ||a||^2_{-4};
- (ii) ||a||_s <= C_s ( ||Pi N a||_{s+3} + ||a||_{-4} ), Pi = remove the mean; true also for distributions a.

*How the paper fits.* In its Definition 3.1 take scalars, mu = 0, a1 = 0, a2 = 1 + 2k(x), any delta in (0,1). By (2) N lies in this class, and it is elliptic (Definition 4.7) exactly because sin(pi k) >= c0. Products are 6.5, adjoints 6.6, the parametrix 6.8, continuity 7.2, regularity for distributions 7.5. Critic 1 and the digger read these statements.

*Uniform in u [P from the calculus of constant order].* The paper states no uniform constants, and its class changes with u. So use ordinary classes S^M_{1,eps} of **constant** order M, the same for all u. For example N lies in S^{-1}, B in S^{-1/2}, the parametrix of B in S^{3/2}, all with uniform bounds by (2).
- A product is a finite sum of J explicit terms and a rest of order M1 + M2 - J(1 - eps). Finitely many bounds of the factors control the rest. The same for adjoints.
- In the explicit terms the powers |xi|^{k(x)} and |xi|^{-k(x)} cancel by hand; each further term gains |xi|^{-1} and costs a logarithm, uniformly in u. For J large the rest is as low as we like.
- The parametrix needs only finitely many steps: if P0 N = 1 - q with q of order -1 + eps, take (1 + q + ... + q^L) P0.

So every constant depends on finitely many bounds in (2), on 1/c0 and on the bounds of k. All these are uniform in u.

*(i), one root [P from 6.5, 6.6, 6.8; not stated in the paper].* Let B have the root of the leading symbol of N as its symbol. Its order lies between -1/2 - max k and -1/2 - min k. Then N = B*B + B*QB + smoothing, with Q of order -1 + 3 eps < 0 (use the parametrix of B on both sides). A negative order gives ||QBa|| <= (1/4)||Ba|| + C||Ba||_{-7/2}, and the last norm is at most C||a||_{-4}, since B has order below -1/2. So |<Ba,QBa>| <= (1/2)||Ba||^2 + C||a||^2_{-4}, and <a,Na> >= (1/2)||Ba||^2 - C||a||^2_{-4}. The parametrix of B has order 1/2 + max k < 3/2, so ||a||_{-3/2} <= C||Ba|| + C||a||_{-4}.

*(ii), from 6.8 with 7.2, and 7.5 for distributions.* N has a parametrix of order 1 + 2 max k < 3, and a = (parametrix) N a + (smoothing) a. Pi does no harm: the removed mean is <N1,a>/(2 pi), and N1 is smooth, so it is at most C||a||_{-4}.

## Step 4. The exact identity [P]

Let a be smooth with mean 0. For a cut eta > 0 put g_x^eta(z) = g_x(z) if |x - z| > eta, else 0, and

    c_eta(z) = integral a(x) g_x^eta(z) dx,     b_z = a(.) g_.^eta(z) - c_eta(z) delta_z.

b_z is a bounded function plus a point weight at z, **with total 0**. By (1), P' = P (1 + 2 pi PV integral T g_x g_y). So

    d/du <a,Pa> = <a,Pa> + 2 pi lim_{eta->0} integral T(z) I_eta(z) dz,   I_eta(z) = double integral a(x) a(y) P(x,y) g_x^eta(z) g_y^eta(z).

*The limit is allowed.* The cut integral over z is at most C (1 + |ln|r||)/|r| for all eta, r = x - y:
- *eta >= |r|/4:* Cauchy-Schwarz gives at most C/eta <= 4C/|r|.
- *eta < |r|/4, z closer than |r|/2 to x* (or to y, the same): there |T g_y| <= C/|r| and its slope in z is at most C/|r|^2, since |d_z g_y| <= C/|y-z|^2 by Fact A. The simple pole of g_x is odd, so only the difference from the value at z = x counts: at most |r| times C/|r|^2 = C/|r|. The rest of g_x, of size 1 + |ln|x-z||, gives C(1 + |ln|r||).
- *eta < |r|/4, z farther than |r|/2 from both:* the integral of 1/z^2 from |r|/2 on gives C/|r|, up to the same logarithm.

And |P| <= C |r|^{2 kmin} with kmin > 0. So the product is dominated by an integrable function.

*The algebra.* Multiply out <b_z, P b_z> and use P(z,z) = 0:

    I_eta(z) = <b_z,P b_z> + 2 c_eta(z) integral a(x) g_x^eta(z) P(x,z) dx.

By the chain rule g_x(z) P(x,z) = -(1/(2 pi)) d/dz P(x,z). This is of size |x-z|^{2 kmin - 1}, so integrable. So the last integral tends, evenly in z, to -(1/(2 pi)) (Pa)'(z); the missing piece is at most C eta^{2 kmin}. And c_eta tends evenly to c = (Ga)'; the missing piece is at most C ||a||_{C^1} eta (1 + |ln eta|). All other terms have limits, so the integral of T <b_z,P b_z> has one too. Together:

    d/du <a,Pa> = <a,Pa> + lim 2 pi integral T <b_z,P b_z> dz - 2 integral T c (Pa)' dz.             (3)

This holds for **every** smooth a with mean 0, not only at touching. **The diagonal does no harm:** x = y weighs nothing because P(x,x) = 0, and x = z is cut out and comes back only through integrable terms. No length of the rough curve X is used. (For a null weight Pa is constant, the last term is 0, and (3) is the formula found before: minus an integral of squares.)

## Step 5. The least value and its minimiser [P from Lemma B]

    Lam(u) = inf { <a,N_u a> : a smooth, mean 0, ||a||_{-4} = 1 }.

Write a = |D|^4 f. Then ||f|| = 1 and <a,Na> = <f,Af> with A = |D|^4 Pi N Pi |D|^4. A is symmetric on smooth functions. By (i), <f,Af> >= c ||f||^2_{5/2} - C ||f||^2. So the Friedrichs extension of A has a discrete spectrum, and Lam(u) is its least eigenvalue, with an eigenfunction f. For a = |D|^4 f this says

    Pi N a = Lam |D|^{-8} a,   so   (Pa)' = -Lam ( |D|^{-8} a )'.                                      (4)

A test with one fixed a bounds Lam from above, (i) from below. Put (4) into (ii): first a lies in H^1, then in H^6. **So the minimiser is smooth and its C^1 norm is at most C, for all u.**

*Weights b_z may be used too:* <b,Nb> >= Lam ||b||^2_{-4} holds for bounded functions plus point weights with total 0: smear them out. The norm converges, since a point weight lies in H^-4, and the form converges, since P is continuous. The infimum over smooth a is the least eigenvalue, since the Friedrichs form is the closure from smooth functions.

*Size of b_z:* the total is 0, so for a test function phi we get <b_z,phi> = integral a g^eta (phi - phi(z)). Here |phi(x) - phi(z)| <= |x-z| max|phi'| removes the pole. And H^4 lies in C^1. So ||b_z||_{-4} <= C max|a|, for all z, eta, u.

## Step 6. Lam cannot become negative [P]

*Lipschitz.* <a,N'a> is bounded for ||a||_{C^1} <= C. Use the minimiser of one level as test weight at another: |Lam(u) - Lam(v)| <= C |u - v|. So Lam has a derivative almost everywhere. For fixed a = a_u the function v -> <a,N_v a> lies above Lam(v) and touches it at v = u. So where Lam' exists, Lam'(u) = <a,N'_u a>. The minimiser need not be unique. Take any one at each level; where Lam' exists, each gives the same number. No careful choice along u is needed.

*Rate.* Let Lam(u) < 0. By (3), with N = -P, and by (4):

    Lam' = Lam + lim 2 pi integral T <b_z,N b_z> dz - 2 Lam integral T c ( |D|^{-8} a )' dz
        >= Lam + 2 pi Lam max T . 2 pi C - C |Lam|   >=   -C |Lam|.      (C bounds the square of the norm of b_z)

So h = max(0, -Lam) obeys h' <= C h almost everywhere, and h is Lipschitz.

*Start.* At u0, P = |2 sin(r/2)|^{2k} with k = 1/s < 1. Its Fourier coefficients obey p_1 = -p_0 k/(1+k) and p_{m+1} = p_m (m-k)/(m+1+k), so p_m < 0 for all m >= 1. So Lam(u0) >= 0 and h(u0) = 0.

By Gronwall h = 0 for all u up to u1: **<a,P a> <= 0 for all smooth a with mean 0.**

## Step 7. Point contacts [P]

P is continuous with P(x,x) = 0. Smear point weights a_i at x_i and let the width go to 0: sum a_i a_j P_ij <= 0 whenever sum a_i = 0. So the form is <= 0 on a space of dimension n - 1, and P has at most one positive eigenvalue. With Step 0 the theorem is proved, given Fact A and the calculus in Lemma B. QED

*What is really shown is more:* for every inner point o, with the G normalised along the stream function of o, P(x,y) = |X_x - X_y|^2 for points X in a Hilbert space (Schoenberg).

## Where conductance >= 1 is used, and where the proof stops for less

| Step | sigma > 1 | sigma < 1 at a rim point |
| --- | --- | --- |
| 1, 2, 4 | true | **still true**: the identity (3) does not ask for the size of sigma |
| 3, Lemma B | sin(pi k) > 0 | **stops here**: 1 < k < 2 gives sin(pi k) < 0. The leading symbol of N is negative, so Lam = -infinity. There is no least value and nothing to follow |
| 6, start | p_m < 0 | for 1 < k < 2 already p_2 > 0 |

- "Rim" means every circle u = const on the way out, since each is a rim at its own stage. So a poor ring deep inside stops the **proof** when the growth passes it, also if the real rim is good.
- **It does not always break K.** Critic 1, repeated in [creative/scripts/right_condition.py](creative/scripts/right_condition.py): round sheet of conductance 2 with a middle spot of 0.5. Spot radius 0.1 or 0.3: K holds (waves 2 to 40). Radius 0.6: K fails. The border is at about 0.53. **So conductance >= 1 is sufficient, not necessary. K does not prove that a sheet is good everywhere.**
- K does fail if sigma < 1 **at the real rim** (sigma smooth): four close, equally spaced contacts give |i-j|^{2k} up to factors, and 4^k > 1 + 3^k for k > 1. This is the old quartet case v < 1.
- sigma = 1 itself is the border: k = 1, sin(pi k) = 0. That is why delta > 0 is needed first and removed last.

## What the proof still rests on

1. **Textbook facts [C]:** regularity of solutions up to a smooth rim, smooth dependence on a parameter, and the calculus of pseudodifferential operators of fixed order on the circle, type (1,eps). No special theorem.
2. **S-0006, "Rough sigma"**, for sheets that are not smooth. For smooth sheets, constant near one inner point, it is not needed.

Proved by hand, read by one critic, not by an outside expert.

## Computer checks

- [creative/scripts/rate_identity.py](creative/scripts/rate_identity.py), [rate_convergence.py](creative/scripts/rate_convergence.py): identity (3) on even sheets, random a, k = 0.2 to 1.4. A first run was 20 % off at k = 0.2. Cause: the wave cut-off. The gap shrinks exactly like N^(-2k), as it must (ratio 0.7579, expected 0.7579). Extrapolated gaps: 1e-4 (k = 0.2) down to 2e-13 (k = 1.4). It holds for k > 1 too, as the table says. 
- [critic/identity3.py](critic/identity3.py), by critic 2, own method: identity (3) on **uneven** sheets, rim conductance 0.73 to 2.67. The gap falls about like 1/N; extrapolated it is at most about 2e-5 of the largest term. It holds on the sheet partly below 1 too, as it must. This check does **not** test Fact A, Lemma B or the inequality in Step 6.
- Critic 1 checked the bound for the cut integrals with k and T that vary.
- [creative/scripts/where_it_stops.py](creative/scripts/where_it_stops.py): four close contacts have one positive eigenvalue for sigma = 5 to 1, two for 0.95, 0.8 and 0.6.
