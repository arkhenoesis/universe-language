# With odds, three kinds cannot all cancel

25 December 2026. Found by the main worker (cases with places, lines), the orchestrator (one closing step, order 3, the way without a list of curves) and critic 1 (plane cubic, frame). Written by the orchestrator (anthropic/claude-opus-5-6). Attacked by [critic 1](critic/critique_N10.md), and in this form by [critic 2](critic/critique_odds_conclusion.md), who had not seen a step before: stands. Each step was repeated by the orchestrator. Not read by an outside expert. Longer version with the history: [worker/hand_proofs.md](worker/hand_proofs.md), N10 to N12, and [orchestrator/own_check.md](orchestrator/own_check.md).

## Statement

Values are 0 or (kind, whole size), with exactly three kinds A, B, C. A sum x + y is a finite list of values with chances >= 0 that add up to 1. 0 + x = x surely. Equal kinds add surely. Order and grouping are free, and grouping keeps the chances. No answer is larger than the total.

**Theorem.** Then some kind can never cancel: no value of this kind has 0 among the answers of any of its sums.

## Frame

1. Take all finite sums of values with real weights. With x + y as product this is a commutative algebra; its unit is the value 0, written 1. The value (K, n) is K^n, since equal kinds add. The values are a basis.
2. *Points.* A real point t gives a number to A, B, C and so to every value; products go to products. If A, B, C >= 0 at t, we call t a **good place**. t0 is the place where all kinds are 1. It exists because the chances add up to 1, and it is good.
3. *The curve.* There are 3n+1 values up to size n. No answer is larger than the total, so these span exactly the polynomials of degree <= n in A, B, C. So A, B, C are coordinates in space on a curve Z with Hilbert function 3n+1 for all n: degree 3, arithmetic genus 0, not in a plane. Multiplying by the unit loses nothing, so nothing of Z lies at infinity alone.
4. *Which curves.* The degrees of the pieces, counted with multiplicity, add up to 3, an odd number, and complex conjugation maps Z to itself (single extra points do not count here). So one of these holds:
   - (L) Z holds a real line (conic and line, or lines only, also with double structure);
   - (T) a piece of degree 3 spans space. It is the twisted cubic, it has the same Hilbert function, so it is all of Z. With t0 on it, it is a real line of a parameter t, closed by infinity, and 1, A, B, C are a basis of the functions of degree <= 3 with three fixed places (poles), counted with multiplicity;
   - (P) a piece of degree 3 lies in a plane.

w_M is the weight of M^2 and l_M the weight of M in the product that is meant; both are >= 0.

## Lemmas. Assume from now on that every kind can cancel

**S.** *At a good place all kinds are > 0.* If 0 is in K^n + y with chance g > 0, then K(t)^n y(t) >= g. **So a connected part of the real places (without poles) is either all good or holds no good place.** The part with t0 is all good. Cancelling is used only here.

**C.** *At a real simple pole the residues r_K that are not 0 have one sign.* The double pole of KL gives r_K r_L = sum of w_M r_M^2 >= 0.

**L.** *Z holds no real line.* On a line K = a_K + b_K s, since A, B, C are coordinates. The s^2 parts give b_K b_L = sum of w_M b_M^2 >= 0, so all b_K that are not 0 have one sign, say +. If b_K = 0 and b_L > 0, then w_M = 0 wherever b_M > 0, and the s part gives a_K b_L = sum of l_M b_M >= 0, so a_K >= 0. So far out all kinds are >= 0: a good place. By S the whole line is good. But a kind with b_K > 0 is negative far out on the other side. So all b_K = 0, and the line is one point. No.

This settles (L).

## (P) A plane piece of degree 3

A plane cubic has Hilbert function 3n for n >= 1. So the functions of degree <= n on Z that are 0 on it form a space of dimension 1 for each n >= 1. It is spanned by the plane equation e = uA + vB + wC - k. It is mapped into itself by each kind, so K e = (number) e. Compare the weights of squares.
- A e: u + v w_A(AB) + w w_A(AC) = 0 and v w_B(AB) + w w_B(AC) = 0. The same for the others.
- (u, v, w) is not 0, since else e is a number and the piece would lie at infinity alone. If one alone is not 0, its own equation reads u = 0. If those that are not 0 have one sign, the first equation is a sum of one sign, not 0. No.
- Else, up to names and a common sign, u < 0 < v, w >= 0. The second equation gives w_B(AB) = 0. B e gives v + u w_B(AB) + w w_B(BC) = 0, so v <= 0. No.

## (T) The twisted cubic

**One real place and a complex pair.** The real line without the one place is one part and holds t0. A kind with residue r at this place that is not 0 is negative on one side of it. So all these residues are 0, and 1, A, B, C lie in a space of dimension 3. No.

**One place of order 3,** at infinity. The whole real line is one good part. So no kind has odd degree, so all have degree <= 2, and 1, A, B, C lie in a space of dimension 3. No.

**A double place (infinity) and a simple one (0).** K = a_K + b_K t + c_K t^2 + d_K/t, t0 > 0. The part t > 0 is good, so all c_K, d_K >= 0. Some d_K > 0 and some c_K > 0, else the dimension is 3. Near 0 from the left some kind is negative, so the part t < 0 holds no good place.
- Let c_K > 0, c_M = 0. In KM the t^4 part gives w_N = 0 where c_N > 0; the t^3 part b_M = 0; the t^2 part a_M >= 0. So M = a_M + d_M/t.
- Far out to the left the kinds with c > 0 are large, and the others tend to a_M. There is no good place, so some kind has a = 0: C = t0/t.
- Take A with c_A > 0. AC has the t part t0 c_A > 0 and no t^2 part. On the right the t^2 part gives l_N = 0 where c_N > 0, and w_N = 0 there as before. What is left has no t part. No.

**Three real places** p1 < p2 < p3, with t0 at infinity.
1. The part from p3 through infinity to p1 is good. So residues at p3 are >= 0, at p1 <= 0. Each place carries a pole of some kind, else the dimension is 3. So near p1 from the right and near p3 from the left some kind goes to minus infinity: **the two inner parts hold no good place.**
2. At p2 not all three residues are different from 0: by C they would have one sign, and on one side all kinds would be large.
3. *Two are not 0, r_C = 0.* The double poles at p2 in AC and BC give weight 0 to A^2 and B^2 there. At p1 and p3: r_C (r_A - w_C(AC) r_C) = 0. If C has a pole at both, then A - w_C(AC) C, and in the same way B - w_C(BC) C, have a pole at p2 only; with 1 they are dependent. No. If C has no pole, C = 1. No. If C has a pole at one place only, say at p3 (p1 is the same in the mirror): C = 1 + r/(t - p3), r > 0. A and B have residues (a, b) at p2, both not 0 and of one sign, and (a', b') at p1, not both 0, since p1 carries a pole. A^2 and B^2 have weight 0 in AC and BC. Let M be the 2 x 2 table of the weights of A and B in AC and BC; no entry is negative. The simple poles at p2 and p1 say M(a, b) = C(p2)(a, b) and M(a', b') = C(p1)(a', b'). A table without negative entries that has an eigenvector with all entries positive has no eigenvalue larger in size than the one of this vector (Perron). But C(p1) > C(p2) >= 0. No.
4. *Only A has a pole at p2,* residue a. The double pole removes A^2 from all products. The simple poles give: A is not in BC; B(p2) = l_A(AB) >= 0; C(p2) = l_A(AC) >= 0.
   - Take the side of p2 where A is large. There is no good place, so B or C, say B, is negative there. So B(p2) = 0. If the zero is simple, a B'(p2) = AB at p2 = (sum of terms >= 0) >= 0, so B is positive on that side. No. So the zero is double: B = (t-p2)^2/((t-p1)(t-p3)), and B = b s^2 + ... with s = t - p2 and b < 0.
   - Then AB is 0 at p2. All terms on the right are >= 0 there, and l_A(AB) = B(p2) = 0. If C(p2) > 0, C and C^2 have weight 0 in AB, so A is a linear function of B and has no pole at p2. No. So C(p2) = 0.
   - So l_A(AC) = 0, and AC at p2 gives a C'(p2) >= 0.
   - The first order of AB at p2 is a b = l_C(AB) C'(p2). The left side is not 0 and has the sign of -a; the right side is 0 or has the sign of a. No. **QED**

## Outside facts used

(i) A graded ring in which the unit element of degree 1 is no zero divisor belongs to a curve without parts at infinity alone, and its Hilbert function gives degree and genus. (ii) A curve of degree 3 in one piece that spans space is a twisted cubic. (iii) A plane cubic has Hilbert function 3n for n >= 1. (iv) A real twisted cubic with a real point is a real line closed by infinity. All are textbook; not looked up again. Cross-check: the curves with this Hilbert function are twisted cubics with their limits, and plane cubics with one more point (Piene and Schlessinger, Amer. J. Math. 107, 1985; seen in summaries only).

## Remarks

- Without "every kind can cancel" three kinds exist: AB = (1 + A + B)/3, AC = C, BC = C.
- Cancelling is used only in Lemma S, "no answer larger than the total" only in the frame.
- Test: 2100 starts (25 failed) of a search that finds planted tables gave no counterexample ([test_N10_summary.out](worker/test_N10_summary.out)). The proof does not rest on it.
- Open: four or more kinds, answers larger than the total, sizes that are not whole.

# Two short cases that need no curve

By critic 2; repeated by the orchestrator: right.

**1. A third sign beside the ordinary two swallows them and never cancels.** Let A and B be plus and minus as we know them (A3 + B2 = A1, surely), and let C be the only other kind, with whole sizes. Equal kinds add, order and grouping are free.
- A1 + (B1 + C1) = (A1 + B1) + C1 = C1, surely. So A1 + v = C1 for each answer v of B1 + C1. For v = 0, A n or B n the sum is never of kind C. So all v are of kind C. In the same way all answers of A1 + C1 are of kind C.
- Let v = C k and let C m be an answer of A1 + C1. Then A1 + C k = (A1 + C1) + C(k-1) has the answer C(m + k - 1), so m + k - 1 = 1 and m = k = 1. So A1 + C1 = C1 = B1 + C1.
- Let 0 be an answer of C n + y. Adding A1 does not change this sum. So with 0 also A1, then A2, A3, ... are answers. No finite list has endlessly many. So C never cancels.

Chances are not used, so this holds for plain finite lists too. "No answer larger than the total" is not used either.

**2. The simplest rule fails with any chances.** Let different kinds of size 1 give 0 or one of the two partners: AB = g1 + p1 A + q1 B, AC = g2 + p2 A + r2 C, BC = g3 + q3 B + r3 C. Group A, B, C in two ways and compare the weights of A and of B: p1 p2 = g3 + q3 p1 + r3 p2 and q1 q3 = g2 + p2 q1 + r2 q3. If g3 > 0, then q3 < p2. If g2 > 0, then p2 < q3. So at most one of the three pairs can give 0 at size 1. As a plain list the same rule works for all three pairs.
