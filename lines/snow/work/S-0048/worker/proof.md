# S-0048: the sign of the arrow with one common bath

**Verdict.** The conjecture is **true for one hidden part**, for every pair of increasing functions of the stays. It is **false for two or more parts**, for lengths and for logarithms. For any number of parts it is true **close to balance** (r near p). In this model with one bath the wrong signs found are small, at most 3.5e-4.

| Case (common bath r unless said) | Status |
| --- | --- |
| 1 part, any two increasing functions | **proved** |
| N parts, r close enough to p (depends on the rates), lengths and logs | **proved** |
| 2 parts, all r, lengths | **false**, exact fractions |
| 2 parts, all r, logs | **false**, 60 digits and a second way |
| N equal parts, N = 2 to 5, lengths and step functions | tested by directed search, no wrong sign |
| Different r_k, all below p, 2 parts | **false**, D = -0.0056 |
| Parts that also swap with each other | **false** (small swap rate) |
| One hidden ladder with 3 levels, free rates | **false**, D = +0.113 with r > p |
| 1 part, look at every fixed step | tested, 3,000 cases; no wrong sign above rounding |

## Smallest counterexamples (G = 1)

**Lengths.** g = (5, 1/5), R = (1/10000, 5), p = 1/200, r = 9/10. Since r > p, D < 0 was expected, but D = **+0.000179**. Two exact constructions and `arrow.py` agree.

**For pencil**, the edge p = 0, r = 1, g = (5, 1/10), R = (0, 5):

E(stay 1 · next stay 0) - E(stay 0 · next stay 1) = 12444400/41083184691 > 0, D = +0.000241.

All pieces are in `pencil.txt`. By continuity D stays positive just inside the edge.

**Logs.** g = (15, 1/50), R = (1/1000000, 10), p = 1/200, r = 1/2: D = +1.90e-6.

**Why random search missed it.** One part must have almost no bath, the other a fast one. With all rates between G/100 and 100 G, directed search found no wrong sign for two parts, but one for three (D = +2.0e-5, r > p).

**Different baths.** g = (1, 1), R = (10, 1), p = 1/2, r = (1/10, 2/5).

**Ladder.** Rungs g = (10, 1/10), R = (10, 1), p = 1/4, r = 3/4. Fractions for both: `last.txt`, `ladder_exact.txt`.

## Proof

**Step 1, one function K for all.** A_q is the generator inside q (with killing), J_q the jumps out of q, pi_q the stationary weights, 1 the column of ones.

K(t,u) = pi_1 e^{A_1 t} J_1 e^{A_0 u} 1 - pi_0 e^{A_0 u} J_0 e^{A_1 t} 1.

This is the jump rate Z times [P(stay 1 > t, next stay 0 > u) - P(stay 0 > u, next stay 1 > t)]. A stay has the same law in both orders, so means and variances cancel. For increasing phi, psi the difference of covariances is (1/Z) ∫∫ phi'(t) psi'(u) K(t,u) dt du. K = 0 if t = 0 or u = 0.

**Step 2, one part.** A_1 and A_0 are 2x2 with positive off-diagonal entries, so each has two different real eigenvalues. Hence e^{A t} = c(t) + b(t) A with b(t) = (e^{lt} - e^{mt})/(l - m) > 0. K is linear in each exponential and vanishes when one of them is the identity. So

K(t,u) = b_1(t) b_0(u) S, S = pi_1 A_1 J_1 A_0 1 - pi_0 A_0 J_0 A_1 1.

One number S decides the sign for all t, u.

**Step 3, S.** Put a = G(1-p), b = Gp, x = pi_0 J_0 = -pi_1 A_1, y = pi_1 J_1 = -pi_0 A_0. Multiplying out:

S = g[ g(x_0 - y_1) + (a - b)(x_1 - y_1) ].

Let m = E q, n = E f, Y = E qf. Then

S = g[ gb(1-m-n) + g²(n-m) + (a-b)(bn - gm) - (a-b) G Y ].

A swap changes q by f - q and does not change qf. So G(p-m) + g(n-m) = 0, R(r-n) + g(m-n) = 0, (G+R) Y = bn + R r m. With Δ = GR + Gg + Rg: m = p - gR(p-r)/Δ, n = r + gG(p-r)/Δ. Insert:

**S = G² g² R (p-r) [2G p(1-p) + R(p(1-r) + r(1-p))] / ((G+R) Δ).**

The bracket is positive. ∎

**Step 4, N parts near balance.** Let mu be the product law with P(f_k = 1) = r, <F,H> the sum of mu·F·H, c = r/(1-r), δ = G(p-r)/(1-r). (U_k F)(f) = F(f with f_k = 1) where f_k = 0, and 0 elsewhere. A_1 and A_0 are symmetric for <,>. J_1 = a + Σ g_k U_k, and the transpose of J_0 is cJ_1 + δ. Write pi_0 = mu·h_0 and pi_1 = c·mu·k_1. With E_1 = e^{A_1 t}, E_0 = e^{A_0 u}:

K = c<E_1 k_1, J_1 E_0 1> - c<E_1 1, J_1 E_0 h_0> - δ<E_1 1, E_0 h_0>.

To first order k_1 = 1 + δ·κ, h_0 = 1 + δ·η. By stationarity the full generator at balance sends the function (η on q=0, κ on q=1) to 1 on q=0 and -1/c on q=1, that is to (p-q)/p. The generator keeps linear functions of q, f_k linear (Step 3), so:

η = const + Σ B_k f_k, κ = η + A, B_k = β_k A, β_k = g_k/(g_k+R_k), A = 1/(p(G + Σ g_k R_k/(g_k+R_k))).

**Step 5, the sum splits.** Now everything is a product over parts. For part k let w, v be its factors of E_1 1 and E_0 1, M = <w,v>,
x_k = <w,U v>/M ≥ 0, d_k = (<E_1 f,v> - <w,E_0 f>)/M, e_k = (<E_1 f,U v> - <w,U E_0 f>)/M. Then K/δ is a positive factor times

Σ_k [ T_k + β_k d_k (a + Σ_{j≠k} g_j x_j) ], T_k = g_k x_k - (1-p) g_k R_k/(g_k+R_k) + β_k g_k e_k.

**Step 6, one part gives all.** For N = 1 the bracket is T_k + β_k d_k a. By Step 3 it is > 0 for every G > 0. T_k and d_k do not contain G, and a = G(1-p). G → 0 gives T_k ≥ 0; G → ∞ gives d_k ≥ 0. So every bracket for N parts is at least its N = 1 value, which is > 0. Hence K/(p-r) has a positive limit at r = p for all t, u > 0, and by Step 1 so has D/(p-r) for lengths and logs. ∎

With different r_k this fails: moving only r_1 gives a wrong slope in 5,947 of 20,000 random cases.

## Checks and gaps

- Step 5 agrees with finite differences to 2e-6 (300 cases, N = 1 to 3). Computer algebra confirms S by two routes.
- Not proved: how near to balance is near enough; equal parts for all r; time steps.
- Two web searches (summaries only) showed no such rule; "new" is not claimed.
