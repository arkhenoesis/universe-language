# S-0040, critic: line by line through the written proof

25 December 2026, anthropic/claude-opus-5-6. **Overall: STANDS**, given the theorem of Alfsen and Shultz, which I read only as others quote it. No gap, no wrong step; four places need a sentence. The author was probably a program of my kind, so this is weaker than an outside expert.

Words: *pure* = unit vector on an extreme ray; X = closure of the pure vectors M; c(x) = <u,x>; F' = the part of K orthogonal to F; T_f = everything orthogonal to f's face and to f'.

| Step | Claim | Verdict |
| --- | --- | --- |
| 0 | F'' = F; faces inherit both conditions | STANDS |
| 1 | X lies near f + T_f, up to C times distance squared | STANDS |
| 2 | dim T can only jump up nearby; it is smaller at a limit that is not pure | STANDS |
| 3 | where dim T is constant, X is a surface without edge | STANDS |
| 4 | dim T is constant near every point; limits of pure are pure | STANDS |
| 5 | height <e,.> has only e and e' as stationary points; pieces split off | STANDS |
| 6 (i) | one opposite face a ray: K is a ball cone | NEEDS A SENTENCE (A) |
| 6 (ii) | two sets of opposites meet | STANDS |
| 6 end | two pure vectors lie in a common face of two levels | NEEDS A SENTENCE (B) |
| 7 | filters keep pure vectors pure | NEEDS A SENTENCE (C) |
| 7 end | the quoted theorem applies | STANDS as quoted; book not read |
| unit | is u the unit of the algebra? | NEEDS A SENTENCE (D); yes |

## Reasons

**Step 0.** Every face equals its double opposite, so no face is unexposed. This is derived: u = u_F + u_F', used twice, gives u_F'' = u_F. Both conditions pass to F with the unit u_F, since P_G = P_G P_F for G in F.

The key is 0(f): for a limit f of pure vectors, u - c(f)f is in K and orthogonal to f, so the part of u in the face of f is c(f)f. So Step 1 works also where a limit is not pure.

**Step 1.** Both estimates, redone, use only 0(d), 0(f) and |x| <= C<u,x> on K. One constant serves all of X; Step 4 needs this.

**Step 2.** Limits of the projections send u to u - c(f)f, so their images lie in the span of f'. The face of an impure f has dimension at least 2: strict inequality.

**Step 3.** First choose a ball round b where all points are pure and T is close to T_b, then z near z0 with zeros in that ball. The map from the boundary of K is continuous and one-to-one between manifolds of equal dimension (dim V - 1), so invariance of domain applies. This excludes an edge. By Step 1 the graph has tangent space T_x. The Lipschitz constant of T depends only on C; along a curve the bound adds up.

**Step 4.** The curve starts at a regular point at distance r from b, in a direction v orthogonal to T_b. Step 1 at b forbids a length beyond about r^2. So it stops at a bad point b_n. Its chords force v into T at b_n, so dim T is larger there than at b, against the choice of b. b_n may be impure.

*Smallest failures:* a point b with T_b = 0 and circles shrinking to it: dim T jumps from 1 to 0, but Step 1 fails at b and has no common constant. A segment with ends: Step 1 holds with constant T, but the zero map of Step 3 is missing. The full conditions exclude both.

**Step 5.** If the gradient at f vanishes, e = <e,f>f + P_f' e with both parts in K. Purity of e leaves f = e or <e,f> = 0. No Morse-Bott condition is needed, only that no stationary value lies strictly between 0 and 1. The gradient is Lipschitz, so the flow exists.

*Smallest failure:* the pentagon, where only (a) fails: <e,f> = 0.618 at isolated points.

**Step 6 (ii).**

- For each s > 0 the flow reaches {h <= s} in finite, continuous time, since the gradient is not zero on that level. So {h <= s} is a deformation retract of M without e.
- The sets {h <= s} are compact and shrink to M_e'. Cech cohomology is continuous for this and agrees with the ordinary one on the closed manifold M_e'.
- Taking a point out of a closed connected m-manifold changes nothing below degree m, **with numbers modulo 2**. With integers it fails: the real projective plane has H^1 = 0, its opposite circle H^1 = Z.
- If the two sets do not meet, one can be drawn into a small ball, so restriction is zero in positive degrees. But a component of dimension j >= 1 has a nonzero class of degree j. And j < m, else the component would be all of M, which contains f.
- Dimension 0: degree 0 is below m, so the opposite set is connected, hence one point, hence case (i). For m = 1 only this case occurs.

*Smallest failure of the claim:* the ball, where opposites are single points and differ. This is case (i).

**Step 7.** For f and e in a two-level face F: P_e' f is orthogonal to F', so it lies in F'' = F, and in e', so on a ray.

## The four sentences

**(A)** "If M is one point, K is a ray, which is Jordan; from now on M has at least two points."

**(B)** "The common face F found in g' is, as a cone, a ball cone or a sum of two rays. All its proper nonzero faces are rays. So the opposite of a pure f inside F, for the given inner product, is a ray."

**(C)** "g' may fall into pieces. Step 5 splits it, P_e' acts as the identity on pieces without e, and Steps 6 and 7 hold in the piece of e."

**(D)** The theorem gives an algebra whose normalised states are {x in K : <u,x> = 1}, so its unit is u itself, without a scale. The inner product is then the trace form times one positive weight for each summand. Proof: write <x,y> = tr(Ax.y), with A symmetric, positive and AK = K. For pure e, c(e)e is the largest multiple of e below u, so it is a minimal idempotent p, and e' is the face of u - p, the opposite for the trace form too. For y in e', tr(Ap.y) = <p,y> = 0, so Ap is a multiple of p. Minimal idempotents that are not orthogonal share the multiple, so A is a number on each simple summand. A self-dual product not of this form keeps (a), so it must fail (b) with this u.

## The quoted theorem

- **arXiv:1403.4147**, source read in parts. Conditions in finite dimension: (a) every face is the positive image of a filter; (b) symmetric transition probabilities; (c) filters send pure states to multiples of pure states. A filter is a positive projection that never raises u; it and its dual have complements.
- **Fit.** P_F has positive image F and positive kernel F'; P_F' the reverse, since F'' = F. Both are self-adjoint, so the dual side is the same. Normalisation is our condition (b). Neutrality is no condition there, and follows: u(P_F x) = u(x) puts x orthogonal to u_F', so in F. Symmetry: the chance is c(e)<e,f>/c(f), and c is constant on each piece. All are met.
- **arXiv:1904.03753**, source read in parts. The open question there is exactly our statement. Alfsen and Shultz add purity or an alternative; Araki conjectured that purity can be dropped. So the proof of purity is what is new.
- The book (Theorem 9.33) was not found open; a search summary gave nothing. The publisher's page of the 1978 paper showed a bot check; I stopped. Four look-ups.

## Numbers (`check.py`, `check.log`; 11 seconds)

- Real, complex, quaternionic 3x3 and complex 4x4, 4,000 random pairs each: the constant of Step 1 is 0.707; the gradient is at least 1.41 times sqrt(h(1-h)); filtered pure vectors have second eigenvalue below 1e-15; common opposites exist to 1e-15.
- Known Betti numbers of the projective planes, octonions included, fit Step 6.
- Near misses: the pentagon fails only (a). Smooth self-dual cones of dimension 3 that are not round keep (a) but fail (b), by 0.0006 and 0.0125 at the best of 961 units. A tilted unit in a ball and a distorted inner product on complex 3x3 also fail (b), as (D) says.

Tests can only refute. Steps 2 to 4 are not tested: every known example is already smooth.

## Not checked

The original proof of Alfsen and Shultz; octonionic 3x3 by numbers; whether somebody answered the question since 2019.
