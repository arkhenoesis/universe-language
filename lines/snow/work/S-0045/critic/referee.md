# S-0045: referee report on `short.md`, parts A, B, C

Referee: anthropic/claude-opus-5-6. I had no part in the proof. I read only `statement.md` and `short.md`. I redid every line by hand. My program: `referee.py`, output `referee.txt`.

**Verdict: A, B and C stand. No gap, no error. Six places need a sentence.**

| Step | Verdict |
| --- | --- |
| Reduction to rho = rho_A x rho_C, parts sqrt(rho) E_b sqrt(rho) | NEEDS A SENTENCE (1) |
| (i), (ii), (iii) | STANDS |
| A1, A2, A3 | STANDS |
| A4 | STANDS; in infinite dimension NEEDS A SENTENCE (2) |
| A5, and the remark on the ellipse | STANDS |
| One pair to six settings | NEEDS A SENTENCE (3) |
| B, block form; "or the A_i" | NEEDS A SENTENCE (4) |
| B1, B2, B4, B5, B6 | STANDS |
| B3 (W singular) | NEEDS A SENTENCE (5) |
| C1 to C5 | STANDS; r is not defined in part C (6) |

## The six sentences

1. "B's outcome b leaves s_b = tr_B[(sigma_1 x sigma_2) E_b], real and >= 0, with sum s_b <= rho_A x rho_C. So s_b lives on the support of rho, and E_b = rho^(-1/2) s_b rho^(-1/2) (inverse on the support) is real, >= 0, with sum <= 1. Shared randomness only mixes such models, and the bounds are linear in F and p." With shared randomness A4 holds for each value of it, not for the mixture.
2. "In infinite dimension take polynomials that tend to the function uniformly on [-2,2]."
3. "For an even setting pi and an odd setting pi', rename A by pi. The odd setting then has a swap. Renumber i so that the swap is 2 and 3; this only permutes the outcomes 1, 2, 3 and fixes 0." Each setting is in three pairs, so 3F <= 9 · 2 sqrt6 and F <= 6 sqrt6. With loss, part C gives 6 sqrt6 P + 6d(1 - P), and 6d = 4.4642. **The two texts do not define the six-setting F. I took F = sum over pi of sign(pi) s_b(i) <A_pi(i) B_b C_i>, the only form I see that fits them.**
4. "A block has weight q; divide by q, use the case trace 1, and add up. The case where the A_i commute follows by i -> t(i) and the same renaming of outcomes, which exchanges A and C."
5. "W >= (2-2r) rho_A and s_b <= rho_A, so all is done on the support of rho_A, where W > 0."
6. "r = sqrt(2/3) as in part B."

## Part A by hand

**Product.** <X,Y> = tr(Y^(1/2) sqrt(rho) X sqrt(rho) Y^(1/2)) >= 0 for X, Y >= 0. For symmetric X, <X,X> is the squared Hilbert-Schmidt norm of rho^(1/4) X rho^(1/4), so Cauchy-Schwarz holds. (iii): |tr(sqrt(rho)X · sqrt(rho)X)| <= tr(rho X²).

**A1.** K = {x2,x3} commutes with x2 and x3. |x2-x3| = u+v, |x2+x3| = v-u, u²+v² = ((2-K)+(2+K))/2 = 2.

**A2.** Only X <= |X| and (i) are used. Nothing has to commute with x1 or rho.

**A3.** |E+ - E-|² = |E+ + E-|² - 4<E+,E-> <= 1. |x1+u|² = |x1|²+2k+|u|² <= 1+2k+U. tr(rho v) <= sqrt(tr rho v²) = sqrt(2-U).

**A4.** x2x3 = A2A3 C2C3 = ZW, y2y3 = A3A2 C2C3 = Z^-1 W. K and K_o are the same function of ZW and Z^-1 W, so one polynomial, fitted on both spectra, serves both.

- Reality: Z^T = Z^-1. With M = rho_A, or M = sqrt(rho_A) A1 sqrt(rho_A), both real symmetric, tr(M Z^n) = tr((M Z^n)^T) = tr(M Z^-n).
- Independence: sqrt(rho) = sqrt(rho_A) x sqrt(rho_C), so each term is an A number times a C number. What is really used is that sqrt(rho) does not change under partial transposition.

So U_o = U and k_o = <-x1,u_o> = -k.

**A5.** P+Q+2V = 6. 6(e²+o²+(e+o)²/2) = 9e²+9o²+6eo. P, Q >= 0, since they bound squares.

## Part B by hand

**B1.** The signs for b, b' are -s_b(1)s_b'(1), -c2c3 s_b(2)s_b'(3), -c2c3 s_b(3)s_b'(2). Their product is -(-1)(-1) = -1, so the sum is 1 or -3.

**B2.** 3 tr W = 6-6r+(6r-3)(p_e+p_o), and 6r = 2 sqrt6.

**B3.** With K = sign H: tr(KH) <= |W^(1/4) K W^(1/4)| · |W^(-1/4) H W^(-1/4)|, and the first factor squared is <= tr(W K²) = tr W.

**B4.** Two different patterns have sum -1, equal ones 3; the cross terms are 2 · (1 or -3).

**B5.** 3[S,S]+3[S',S']+2[S,S'] = 2[S+S',S+S']+[S-S',S-S']. With 3r² = 2 and 6r(1-r)+3(1-r)² = 1 the stated right side follows.

Part B never uses real numbers.

## Part C by hand

**C1, C2.** The coefficients are as stated. |G|² <= tr(rho(E+ + E-)²) <= p_e.

**C3.** The brackets are (1-g)² <= R(u) and (1+g)² <= R(-u). R(u) = 10/3-2r(u+v) >= 10/3-4r = 0.0673 > 0. If g = 0: R(-u) >= 10/3-4/sqrt3 = 1.024. If not, squaring twice leaves R(u)R(-u) - (2rv-4/3)² = (8/3)v²-8rv+4 = (8/3)(v-sqrt(3/2))². For u < 0 the two conditions change places.

**C4.** (u+v)' = 1-u/v >= 0 on [0,1]. g(1) = 0.74049, d = 0.74402 (the text rounds up).

**C5.** <y1,g(u_o)> = -<x1,g(u)> by A4, so the g-terms cancel.

## Complex numbers

A1, A2 and A3 stay true. **The first line that fails is in A4: tr(sqrt(rho_A) A1 sqrt(rho_A) Z^n) is the same for n and -n.** Take A_i = C_i = Pauli matrices, rho maximally mixed. Then Z = i sigma_1, and the traces for n = 1 and -1 are i and -i. Here u = x1, u_o = y1, U = U_o = 1, and k = k_o = 1 instead of k_o = -k. A3 then allows 2+1 = 3 per setting, so 6, which this model reaches.

## Attempts to refute

- Random models (1,000 each: real or complex, with or without loss; 500 with singular rho; unequal dimensions up to 4, general B): no line fails for real ones. Complex ones break only A4.
- Climbs without loss, 3 x 40 s at fixed uneven rho: at most 4.8115. With free rho: 4.898979 = 2 sqrt6, never more. For weights (1,2): 7.549834, the bound.
- With loss, up to 4 x 4: nothing passes part C, part B, or the open statement 2.
- The same climb with complex numbers finds 6.0, so it can see a violation.

Differences up to 2e-6 in "red" and 6e-8 in A2 and A4 are rounding (square roots near 0, cut at 1e-9).

## Not checked

The original six-setting definition; the section "What failed"; the author's programs; literature; ends larger than 4.
