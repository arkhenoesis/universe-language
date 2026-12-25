# F <= 6 sqrt6 P + (18 - 6 sqrt6)(1 - P): proof

**Verdict: PROVED**, for all real models with independent sources, in every dimension, with shared randomness. The proof is a sum-of-squares certificate with exact numbers r + s sqrt6 (r, s rational). A program checks it exactly in 10 seconds. The certificate is too large to check by hand (one 185 x 185 matrix, one 48 x 48, one 46 x 46). The argument around it can be checked by hand.

| Step | What | Status |
| --- | --- | --- |
| 1 | Reduction to two operator inequalities for one element X | proved, by hand |
| 2 | The mean of X over the six settings is zero for real independent sources | proved, by hand |
| 3 | sqrt6 + X - S >= 0 and 3 - sqrt6 + X >= 0 | proved by exact certificate (`verify.py`) |
| 4 | Both ends of the line are reached | proved, by hand (models in section 5) |
| 5 | Search for a violation, d = 2, 3, 4 | numerical, none found |

## 1. Notation

G is the algebra of words in three letters 1, 2, 3 with 11 = 22 = 33 = 1. The star reverses a word. (The files write 0, 1, 2 for the letters.) S = 1 + 2 + 3 means the sum of the three letters. Permutations p of {1,2,3} act on words: p(w).

For a setting h and an outcome b = 0..3 put, as in the paper,

[i] = (-1)^(d_ib + d_0b) sgn(h) A_h(i) C_i.

We may take A² = C² = 1. Reason: a real symmetric A with -1 <= A <= 1 is the mean of sgn(A - t) over t in [-1, 1], with sgn(0) = 1; these are real with square 1, and F is linear in each A_x and each C_z, while P does not depend on them. So [i]² = 1, and i -> [i] is a representation of G. Let S_bh be the image of S. Then F = sum_bh <S_bh B_bh>.

Let N_h = 1 - sum_b B_bh >= 0 ("failed"). Then sum_h <N_h> = 6(1 - P).

## 2. The element X

X = sum over 13 words w, and over all six permutations p, of x_w p(w), with

| w | x_w | w | x_w |
| --- | --- | --- | --- |
| 123 | 4589/9000 - sqrt6/6 | 123231312 | -6/10000 |
| 12131 | -36727/90000 + sqrt6/6 | 12121232323 | 5/10000 |
| 1213212 | 911/2250 - sqrt6/6 | 12121321212 | 7/10000 |
| 121321323 | -6/10000 | 12123123131 | -9/10000 |
| 123123123 | -26/10000 | 12132132131 | 8/10000 |
| 123132312 | -51/10000 | 12312131231 | 23/10000 |
| 123213231 | -12/10000 | | |

The numerical values of the first three are 0.101641, 0.000171, -0.003359.

Every word v = p(w) in X has two properties:

- **(a)** Each letter occurs an odd number of times.
- **(b)** v read backwards equals t(v), where t is a swap of two letters. Example: 12131 backwards is 13121, the swap of 2 and 3.

**X does not depend on b.** Put the letters [i] into v. By (a) the sign is the product over i of (-1)^(d_ib + d_0b) sgn(h), which is -sgn(h) for every b. So the image of X is

X_h = -sgn(h) sum_v x_v v(A_h(1), A_h(2), A_h(3)) (x) v(C_1, C_2, C_3).

**The sum over h of <X_h> is zero.** Fix the shared randomness. Then A and C are in a product state, so <X_h> = -sgn(h) sum_v x_v a(h(v)) c(v), where a(u) is the mean of the word u in the A's, and c(v) is the mean of v in the C's. Real operators and a real state give a(u) = a(u backwards), because a trace does not change under transposition. With (b): a(h(v)) = a(h(t(v))). The map h -> h t changes sgn(h). So for each v the sum over h of sgn(h) a(h(v)) equals its own negative. It is 0.

(Only the A side must be real here. By symmetry the C side alone would also do.)

## 3. The two inequalities

**Lemma.** In G, as sums of squares:

- (acc) sqrt6 + X - S >= 0
- (fail) 3 - sqrt6 + X >= 0

**Form of the certificate.** Write Avg for the mean over the six relabellings p. Then

- sqrt6 + X - S = Avg sum_uv Y_uv p_u* p_v. Here u, v run over the 185 words of length <= 6 other than the five pivot words: the empty word, 1, 2, 3, 12, and p_u = u - sum_j C_uj j with j a pivot word.
- 3 - sqrt6 + X = Avg (the same with two blocks). Block one: words of length <= 6 where the three counts have equal parity; p_u = u - (-1)^|u| (empty word). Block two: words where the counts of the first two letters have equal parity, and the third the other parity; p_u = u + (-1)^|u| (third letter).

All Y are symmetric and positive definite, so the right sides are sums of squares. They are >= 0 in every representation, of any dimension.

**What `verify.py` checks**, with integers and fractions only:

1. Both identities, coefficient by coefficient, after sorting words into classes under relabelling and reversal. This is enough, because both sides are self-adjoint and symmetric under relabelling.
2. Y > 0: it takes a rational matrix L and shows that Y - L L^T is strictly diagonally dominant with positive diagonal. sqrt6 enters through rational bounds with 60 digits. The least eigenvalues are about 3.4e-6, 4.7e-5 and 4.4e-5; the proved margins are half of these. Floating point only proposes L.
3. Properties (a) and (b) of the words of X, and that both parts use the same X.

Control: one number changed by one unit makes the check fail.

## 4. End of the proof

B_bh and N_h are positive and commute with all A and C. So

0 <= sum_bh <(sqrt6 + X_h - S_bh) B_bh> + sum_h <(3 - sqrt6 + X_h) N_h>.

The terms with X_h add up to sum_h <X_h (sum_b B_bh + N_h)> = sum_h <X_h> = 0. The rest is

0 <= 6 sqrt6 P + 6 (3 - sqrt6)(1 - P) - F. **QED**

F and P are linear in the shared randomness, so averages over it are covered.

## 5. Both ends are reached

- (1/2, 9): the classical model in the earlier note.
- (1, 6 sqrt6): C has the fixed values -1. A has dimension 4 and the maximally mixed state. Let O = (1/sqrt3) times the antisymmetric 4 x 4 conference matrix, D_i the projection on basis vectors 0 and i, and A_i = (sqrt6/2)(D_i - O^T D_i O). Then A_i² = 1. For outcome b, S_bh has the eigenvector e_b (h even) or O^T e_b (h odd), with value sqrt6. B measures in this basis, so F = 6 sqrt6. The see-saw search finds the same value.

So the line is the exact limit for 1/2 <= P <= 1.

## 6. How it was found

These two models fix which vectors every square must kill. They also fix three linear conditions on X. This gives the three odd-looking coefficients. The other ten are rounded numbers from the solver.

Best constant from the solver, by the longest word allowed in X (goal 3.30306):

| longest word | 5 | 7 | 9 | 11 |
| --- | --- | --- | --- | --- |
| constant | 3.998 | 3.910 | 3.317 | 3.30305 |

The solver's accuracy here is only about 1e-5. The paper's own X (words 123 and 12131) gave 5.

## 7. Other checks

`directtest.py` builds X_h from the paper's definitions with random real matrices, local dimensions 1 to 5. The least eigenvalues of both inequalities are zero up to 1e-15, and the sum of <X_h> is zero up to 1e-15. Control: in the complex Pauli model the sum of <X_h> is 3.3031 = 18 - 6 sqrt6. This is the gap to the complex value 18, as it must be.

`seesaw.py`: the largest F - (12 sqrt6 - 18) P is 3.303061543 in dimensions 2, 3 and 4, never above 18 - 6 sqrt6. Dimensions 5 and 6 were not searched.

## 8. Not checked, weak points

- Nobody else has checked `verify.py`. A second checker, written from section 3 alone, would be the best next test.
- P is the plain mean over the six settings. Lost events at A or C must count as 0 or +-1 and must not be dropped.

## Files

Proof: `verify.py`, `cert_acc.json`, `cert_fail.json`. Making of it, in order: `red.py`, `face.py`, `xcond.py`, `fixx.py`, `exact.py`. First searches: `sdp.py`, `aonly.py`, `diag.py`, `seesaw.py`; results in `numbers.out`.
