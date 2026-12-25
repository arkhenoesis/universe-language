# Hand proofs for S-0007

*Note by the orchestrator: attacked by [critic 1](../critic/critique.md). A and B are right, each with one gap that is closed there (B: the flow at the far end, compared in the last unit piece; A: the matrix is an identity, and the discs are chosen before t). In B the limit is exact. B holds if resistances are averaged first, not if values are averaged. D is a sketch.*

Main worker, 25 December 2026. Not attacked yet. Computer checks here are second order in rho_xy only; I solved no uneven sheet in full.

## Set-up

A conformal map keeps rho_xx and rho_xy. It takes a sheet with four rim contacts to a rectangle, side a times 1, contacts in the corners. w_i = stream function with 1 on side i, 0 on the other three (1 bottom, 2 right, 3 top, 4 left). R_a = -Z(w1, w3), R_b = -Z(w2, w4), Z = power form averaged over the lead swap.

**Second order.** rho_xx = 1, rho_xy = t h(x), {h, w} = h_x w_y - h_y w_x, G = inverse of minus Laplace, 0 on the rim. The first order in t drops out. With L = exp(-pi R_a) of the even sheet:

    1/v = 1 + k t^2 + ...,   k = pi N(h) / S,   S = -L ln L - (1-L) ln(1-L),
    N(h) = -[ L <{h,w1}, G{h,w3}> + (1-L) <{h,w2}, G{h,w4}> ].

H needs 0 <= k <= 1 whenever |h| <= 1.

## A. Left side: false for every quartet

Half plane, contacts x1 < x2 < x3 < x4, d_ij = x_i - x_j. rho_xy = t_i in a small half disc of radius e_i around contact i, 0 elsewhere. T_i = t_i e_i. Expand on each half circle in sin(n angle). Two sums are needed: over odd n, 1/(n(n^2-4)) gives -1/4; over even n, n/(n^2-1)^2 gives 1/4. To leading order N = (2/pi^3) * sum M_ij T_i T_j with

    M_11 = d43 d32 / (d21 d31^2 d41),  M_13 = -1/d31^2,  M_12 = (1-L)/d21^2,  M_14 = L/d41^2,  and so on.

After scaling the T_i this is the same matrix for every quartet:

     1  1 -1  1
     1  1  1 -1
    -1  1  1  1
     1 -1  1  1

Its square is 4 times the unit matrix, its trace is 4: eigenvalues 2, 2, 2, -2. The bad direction is + - + -. Three contacts with + - + are enough (-3). One or two contacts do no harm at this order. The series converges for t < 1, because rho_xy is constant at each contact. So v > 1 for small discs and small t.

Checks: matrix exact for 2000 quartets (four_spots.out). Grid -0.0271, hand -0.0270 (spots_grid.out).

## B. Right side: false for long rectangles, 0 < t < 1

rho_xx = 1, rho_xy = +t above the middle line, -t below. Contacts 1 and 4 lie on both sides of one end of this line, 2 and 3 at the other end.

1. In the middle of the strip the stream function 1 - y solves the equation for both field directions; the ends change it only by terms that die out. So R_a >= a - C.
2. w = exp(-q x) sin(q y) on the lower half, mirrored above, solves the equation if the jump at the middle line fits: cot(q/2) = t for one field direction, -t for the other. So q = pi - 2 arctan t or q' = pi + 2 arctan t. Both profiles f, f' are positive inside.
3. For the slow direction take exp(-q x) f(y) - m exp(-q a) exp(-q'(a-x)) f'(y), m so large that it is <= 0 at x = a. It solves the equation and lies below a multiple of the true solution (greatest-value principle). So R_b of this direction is at least C exp(-q a), C > 0. The other direction has R_b > 0. So the average is at least (C/2) exp(-q a).
4. For any fixed v0 > q/pi: exp(-pi v0 R_a) is far smaller than exp(-q a), so exp(-pi v0 R_a) + exp(-pi v0 R_b) < 1 for large a, and v < v0. Hence in the limit

    1/v >= 1 / (1 - (2/pi) arctan t).

H allows 1 + t^2 (c = 0 is best). t = 0.1: 1.068 against 1.010. t = 0.5: 1.419 against 1.250. At t = 1 both are 2; above 1 this sheet does not break H.

Checks: k grows by about 0.71 (16 cells) and 0.66 (32 cells) per unit of a; expected 2/pi = 0.637. k > 1 from about a = 1.5 (strip_second.out). In the square the highest k found is 0.78, so squares do not show it at this order (second_range.out).

## C. The digger's proof about powers: right, with one repair

Let j+ and j- be half the sum and half the difference of the currents for field up and down. j- has no flow through the rim. J = quarter turn.

    F = integral of rho_xx |j+|^2 - rho_xx |j-|^2 - 2 rho_xy j- . J j+

- Change of j-: rho_xx j- + rho_xy J j+ is curl free. Change of j+: rho_xx j+ + rho_xy J j- is curl free. These are the two field equations, half difference and half sum. Correct.
- F is convex in j+ and concave in j-, so min and max may change places. At the solution F = integral of rho_xx (|j+|^2 + |j-|^2), the averaged power. Correct.
- j- = 0 gives the left side. The best free j- at each place gives rho_xx + rho_xy^2/rho_xx. Correct.
- c drops out, since j+ . J j- integrates to a rim term with the stream function of j-, which is 0 there. Correct.

**Repair.** With point contacts every two-contact power is infinite, and the difference between the two sides is infinite too unless rho_xy = c at the contacts used. So state it for currents spread over the rim with a given density. For point contacts only the left side survives, as a statement about differences.

## D. Is v bounded at given t? Yes

rho_xx = 1, |rho_xy| <= t. **There is a finite V(t) with 1/V(t) <= v <= V(t) for all such sheets and all quartets.** (The same with m <= rho_xx <= M; V then depends on M/m and t/m.)

*It does not follow from C.* v needs R_a = (1/4) [Z(w1-w3) - Z(w1+w3)], a difference, and the upper limit for Z(w1+w3) is infinite for point contacts.

*Proof sketch.* Take a >= 1, else swap the names. For each field direction the stream function solves an equation div(B grad w) = 0 with |B| bounded and B >= 1 as a form. For such equations, also with an antisymmetric part, Harnack's inequality and the greatest-value principle hold, with constants from t only.
1. w with 1 on the bottom and 0 on the other sides is >= c in the middle of each unit piece of the strip. So its flow through the top is >= c per unit piece: R_a >= c a.
2. The same steps along the strip, from one unit piece to the next: R_b >= c exp(-C a).
3. For v0 larger than some number made of c and C only, exp(-pi v0 R_a) + exp(-pi v0 R_b) < 1 for all a >= 1. So v < v0.
4. From above, by the same tools, R_a <= C a and R_b <= C exp(-c a). So v is not near 0 either.

Averages of two such numbers obey the same limits. The step "flow through the top >= c" for rough rho_xy needs care at the rim. That is the place to attack. The proof gives no useful size for V(t).
