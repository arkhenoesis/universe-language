# S-0002: what single parts tell about an unseen partner

"Impurity" of a state = 1 - its largest eigenvalue. v_i = impurity of part i. S = sum of the v_i, k = the part with the largest v.
Q = max(0, 2 v_k - S) = max(0, v_k - sum of the other v_j). p = impurity of the whole of the watched parts.

## 1. The four statements

**T1. p >= Q, for parts of any sizes.** Also p <= S.
*Proof.* Let lambda = 1 - p with eigenvector psi, and let P_j project on the top eigenvector of part j. All P_j with j != k hold together with probability >= 1 - sum_{j != k} v_j. In psi this probability is at most m, the largest Schmidt weight of psi between k and the rest. So 1 - sum_{j != k} v_j <= lambda m + p. And 1 - v_k >= lambda m, because part k contains lambda times the reduced psi. Together p >= v_k - sum_{j != k} v_j. With all P_j together: 1 - p >= 1 - S. QED
*Known.* For a pure whole this is the polygon inequality: Higuchi, Sudbery, Szulc 2003 for two-state parts; Shi, arXiv:2205.13043, for all sizes. T1 follows from it in one line: give the whole a partner that makes it pure; that partner has impurity p.

**T2. Two-state parts: Q is reached, and one whole is best in every measure.** For all v_i in [0, 1/2] there is a whole with spectrum (1-Q, Q, 0, ...). It majorizes the spectrum of every whole with these parts. The unseen partner needs only two states.
*Proof.* First let Q = 0. The set {0 <= v_i <= 1/2, v_i <= sum of the others} is a polytope. At a corner n-1 of the v_i are 0 or 1/2 (at most one is fixed by a polygon condition; if two are, all others are 0), and then so is the last. So the corners are 0 and "1/2 on a set of two or more parts". Each corner is the vector of chances "bit i = 1" for the even distribution on the even subsets of that set. So every such v comes from a distribution w on bit strings of even parity. Take psi = sum over x of sqrt(w_x) |x>. Flipping one bit changes the parity, so each part is diagonal, with smaller eigenvalue v_i.
Now let Q > 0. Add a two-state partner with v_0 = Q <= 1/2. The longer list is neutral; its state is sqrt(1 - v_k)|0..0> + sum_j sqrt(v_j)|1_k 1_j>. The watched parts then have the spectrum of the partner, (1-Q, Q).
By T1 every whole has largest eigenvalue <= 1 - Q, so its partial sums are at most 1-Q, 1, 1, ... QED
*So at once:* least entropy h(Q), greatest purity 1 - 2Q(1-Q), least rank (1 or 2), least value of every Schur-concave measure. No pure state, known or unknown, has fidelity above 1 - Q with the whole.
*Known.* The case Q = 0 is Higuchi et al. The rest is a short corollary; we did not find it stated.

**T3. The entropy test is never better.** For two-state parts let f be concave on [0, 1/2], rising, f(0) = 0 (entropy h, or 2x(1-x), and so on). The older bound is f(whole) >= f(v_k) - sum_{j != k} f(v_j). It is positive only if Q > 0, and it never exceeds f(Q). For h it is strictly below h(Q) when Q > 0 and some other v_j > 0.
*Proof.* Such f is subadditive as long as the sum of the arguments stays <= 1/2. If Q > 0, then v_k = Q + sum v_j <= 1/2, so f(v_k) <= f(Q) + sum f(v_j), strictly for strictly concave f with two positive terms. If Q = 0 and a = sum_{j != k} v_j <= 1/2: f(v_k) <= f(a) <= sum f(v_j). If a > 1/2, shrink the v_j by a common factor until the sum is 1/2: sum f(v_j) >= sum f(t v_j) >= f(1/2) >= f(v_k). QED

**T4. Without entanglement nothing balances.** If the whole is a list of classical values, or any separable state, then p >= max v, and this is reached.
*Proof.* A separable whole is majorized by each of its parts (known theorem, Nielsen and Kempe 2001). So 1 - p <= 1 - v_i for each i. Reached: draw one number u evenly in [0,1] and put part i in its first state unless u < v_i. Then "all first" has probability 1 - max v. QED

**In which sense "a zero that hides a crowd" is quantum.** Always Q <= p <= S. For separable wholes max v <= p <= S. So p < max v proves entanglement *among the watched parts*. A silent Q means only that an entangled pure whole is possible. It does not show that one is there: independent noise on two parts gives the same silence.

## 2. Larger parts: Q is not the whole truth

**Reduction (all sizes, any number of parts).** The least impurity is 1 - t, where t is the largest squared length of a vector phi whose reduced states satisfy phi_i <= rho_i for all i. (If phi is such a vector, add the product of the leftovers rho_i - phi_i, normalized. The other direction is the top eigenvector.) Only sorted spectra matter. So wherever the spectra allowed for *pure* wholes are known (Klyachko's polytopes), the least impurity is a linear programme.

**Two parts:** exactly half the sum of |a_s - b_s| over the sorted spectra. Known: Klyachko, quant-ph/0409113, Theorem 6.3.1, by representation theory. By the reduction it is two lines: phi has equal spectra on both sides, so its weights are at most min(a_s, b_s).

**Smallest case where Q is not tight: 2 x 3.** A fully mixed bit and a fully mixed three-level part: Q = 1/6, true least impurity 1/3.

**Smallest case where no whole is best: also 2 x 3, same parts.**
- X: weight 2/3 in one pure state, the rest on the third level with a mixed bit. Spectrum (2/3, 1/6, 1/6), impurity 1/3, entropy 1.252 bits.
- Y: couple a three-level part and two bits to total spin zero, and lose one bit. Spectrum (1/2, 1/2), impurity 1/2, entropy 1 bit.

Every whole with impurity 1/3 has the spectrum of X: phi must take 1/3 + 1/3, and the leftovers are then fixed. Y has less entropy, and its two largest sum to 1 against 5/6. So neither majorizes the other, and nothing majorizes both and exists. "How far from pure at least?" then has different answers in different measures. This cannot happen for two-state parts (T2). Both states are checked in `no_best.py`. Purity happens to be 1/2 for both.

**A simple bound for more parts.** With tail_i(r) = weight of part i outside its r largest levels, a vector phi obeys tail_k(product of r_j) <= sum_{j != k} tail_j(r_j) for all choices of r_j. (Projectors of ranks r_j leave a space of dimension at most the product.) With phi_i <= rho_i this is a small linear programme. It is exact for two parts and for any number of two-state parts. For 2 x 2 x 3 it is not exact.

| 2000 random spectra, 2 x 2 x 3 (flat draw) | exact in | largest miss |
| --- | --- | --- |
| Q | 68.4 % | 0.222 |
| simple programme | 80.0 % | 0.135 |

The exact values use Bravyi's conditions for two bits (quant-ph/0301014, eq. 2). Example: bits (1/2, 1/2) and (0.6, 0.4) with a fully mixed three-level part: both bounds say 0, the truth is 0.05. A direct search over vectors gives 0.0515, a little above, as it must.

## 3. Identical particles, briefly

- **Bosons with two states each, n >= 2:** one-particle data never speak. All v are equal, so Q = 0, and a symmetric pure whole exists for every v <= 1/2 (superpose 0 and an even number of excitations).
- **Fermions, modes as parts:** with occupations n_m and v_m = min(n_m, 1 - n_m), T1 holds. Q is reached if the particle number may vary. With fixed number it is not: one particle spread over two modes with occupations (1/2, 1/2) and no coherence has impurity 1/2, but Q = 0. There the generalized Pauli conditions are the right tool. Chakraborty and Mazziotti (Phys. Rev. A 91, 010101) use their violation as a sign of an open system, and Avdic, Sager-Smith and Mazziotti (Commun. Phys. 2023) did so on a quantum device. I read only abstracts of these two.

## 4. Where is the partner?

**Q > 0 names part k.** Let E be everything that makes the whole pure. Then k and E are entangled.
*Proof.* The other watched parts together have impurity <= sum_{j != k} v_j = v_k - Q. The total is pure, so k and E together have the same impurity, and it is below v_k. By T4 they are not separable. QED
- If E consists of pieces, their impurities add up to at least Q. Pieces with impurity at most e each: at least Q/e of them are needed.
- **Partner hunt:** put a suspect into the watched list. If Q stays positive, it is not the whole partner; the new Q says how much is still missing. If Q becomes 0, it *may* be the partner; this proves nothing.
- Q does not say whether other parts also touch E.
- **Main limit:** E may be only a book-keeping device. Random classical kicks on part k give the same numbers. Q cannot tell a quantum partner from noise.

## 5. Finite counts

N shots along each of three axes, all parts read at once.
- The measured length of the Bloch vector is too long on average, by up to about 1.6/sqrt(N) at the fully mixed end. So plain estimates of v are too small. For part k that is safe. For the others it is not: it makes Q too large.
- **Test.** Part k: the plain estimate. Each other part j: its direction from one half of the shots, the reading along it from the other half, then swapped. For any fixed direction this overestimates v_j on average, which is safe. The error comes from the shots themselves, so links between parts are counted, plus two invented worst shots. Alarm if T/error > z at 5 % / n, because k is chosen after looking.
- **False alarms at the edge Q = 0** (8 worlds, each with pure and with independent wholes, N = 100, 1000, 10000; 2000 runs each): at most 0.052, with sampling error 0.005. Plain "Q-hat > 0" gives 13 % to 100 %.
- The rule leans on the normal curve, so it is not a proof for all N. T itself can be positive on average near purity, because k is picked as the largest; the 5 % / n is there for that.
- **Shots needed** for roughly an even chance of an alarm: about 1000 per axis for Q = 0.04 to 0.06 near purity (45 % and 54 %), about 300 for v = (0.3, 0.1, 0.1) (49 %). For v = (0.5, 0.2, 0.2) 1000 give 77 %.
- **Faults are the real problem** (3 parts, truly pure, N = 10000). Readout flips on one part only: rate 0.001 gives 23 % alarms, 0.003 gives 99.8 %. Equal flips on all parts: none. A pure part that turns by 0.05 rad between settings: apparent v = 0.019, alarm in 99.8 %. This error is of first order in the angle.

## 6. Files

`scripts/bounds.py` (T1 to T4, section 4), `scripts/no_best.py`, `scripts/levels.py` (section 2), `scripts/counts.py` (section 5), outputs beside them.
Tests: 6000 random wholes for T1, 1500 built wholes for T2 (deviation below 1e-7), 200,000 lists for T3, 3000 separable states for T4, 3448 wholes for section 4. No failure.
On the way: a solver called one built whole impossible. Its amounts (5e-8) were below the solver's tolerance, at the edge where only one solution exists. On that edge the program now writes the known formula instead.

## 7. Open

1. For which spectra of larger parts does a best whole exist?
2. Least entropy for given parts at 2 x 3: Y shows at most 1 bit for fully mixed parts, the entropy inequality at least 0.585.
