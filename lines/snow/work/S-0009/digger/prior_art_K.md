# S-0009, digger: Conjecture K in print?

Marks: [full] read in full, [part] read the parts named, [extract] only what a search showed, [memory] not looked up, [mine] own derivation, not attacked, [program] script in `scripts/`.

K: flat sheet without holes, conductance >= 1. d_ij = resistance between rim contacts. Then L_ij = exp(pi d_ij), L_ii = 0, has exactly one positive eigenvalue.

## Answer

1. **I found K nowhere, neither proved nor disproved.** About 25 queries; no source joins a bound on the conductance to such a matrix.
2. **The right language exists and is new.** A matrix with zero diagonal, positive entries and one positive eigenvalue is a *Lorentzian polynomial* of degree 2. Our four-contact theorem is a *point over the triangular hyperfield T_2*. So S-0006 and K are the two sides of a comparison studied in 2025 and 2026 by Baker, Huh, Kummer and Lorscheid.
3. **A weaker K now follows from S-0006 and printed theorems**, see 2.
4. **K itself does not follow from the four-contact law**, even in circular order. A table with five contacts shows it, see 3.
5. I found no general theorem that gives K at once. There are printed tools for the hard step, see 5.

## 1. The dictionary

Baker, Huh, Kummer, Lorscheid, "Lorentzian polynomials and matroids over triangular hyperfields 2", arXiv:2607.15375 [part: introduction, section on q(5), start of the appendix]. Part 1 is arXiv:2508.02907 [not read].

| Ours | Theirs |
| --- | --- |
| K for n contacts | L is Lorentzian (uniform matroid U_2,n) |
| v >= 1 for every quartet (S-0006) | L satisfies the T_2 inequalities: for each quartet the three products of the square roots of L form a triangle |
| four contacts: K is S-0006 | q(4) = 2 |
| a contact's own resistance does not matter | scaling of rows and columns |
| send one contact to infinity | the rest is a "Ptolemaic" metric space, r = sqrt(L) |

This leads back to the subject: the triangle sums of S-0008 are the same hyperfield family.

The same thing in geometry: Foertsch and Schroeder, arXiv:math/0605418 [part]. Four points with the Ptolemy inequality always fit on the edge of some CAT(-1) space. An example with six points does not. K asks for more: the edge of a *real* hyperbolic space. The exact condition for that is in arXiv:2607.14873, "kernels of Moebius type" [part]: send one point to infinity; the rest must be of negative type. That is our second form of K.

## 2. What S-0006 already gives [mine, from printed theorems]

Let q(n) be the largest q so that every T_q table with n points is Lorentzian. They prove q(n) >= log2(1 + 1/(n-2)), q(5) = log2 3, and an upper bound of order 1/n. Ercan, arXiv:2608.20606 [part: abstract, main theorem], proves q(6) = log2(9/4), q(7) = 1.

Put r = sqrt(L). S-0006 says r is Ptolemaic (after sending one contact to infinity). So r^q has one positive eigenvalue for q up to q(n). Hence:

**For conductance >= 1, the matrix exp(pi c d_ij) with zero diagonal has exactly one positive eigenvalue for all c <= q(n)/2.** By scaling: K holds if the conductance is at least 2/q(n) everywhere.

| Contacts | c | K is proved for conductance at least |
| --- | --- | --- |
| 4 | 1 | 1 |
| 5 | 0.792 | 1.262 |
| 6 | 0.585 | 1.710 |
| 7 | 0.5 | 2 |

For many contacts c falls like 1/n, so this road dies out. A caution: the authors say the proof for q(5) came from an AI and was checked in Lean. The paper for q(6) and q(7) is a preprint by one author.

## 3. Where the four-contact law stops

- [program] `circular_quartets`: tables with the four-contact law *and* the circular order of a real rim. The search looks for the smallest c that fails. Five contacts: about 0.90 (without the order 0.79, as printed). Six: about 0.72 (without the order 0.60; the printed value is 0.585, so the search is not perfect). These are upper bounds for the true limits.
- [program] `five_table`: five contacts, all five quartets have v between 1.02 and 5.7, but exp(pi d) has **two** positive eigenvalues (scaled: 1 and 0.018). A planar network with these resistances exists, if each contact gets a large resistance of its own. This uses the test of Gorbounov and Kazakov, arXiv:2601.08465 [part]: a table belongs to a planar network exactly if its circular order holds and its dual table is a response matrix.
- So K says something new for five contacts. **A good attack on K:** can a sheet with conductance >= 1 come near this table? K says no.

## 4. The places you named

| Place | Finding |
| --- | --- |
| Ingerman and Morrow, SIAM J. Math. Anal. 29 (1998) 106 [part, authors' copy: most of 7 pages] | Signs of the determinants of the Dirichlet-to-Neumann kernel for x's on one arc and y's on the other. True for **every** positive conductance. So it cannot give K, which needs the bound 1. |
| Gorbounov and Kazakov, arXiv:2601.08465 [part] | Resistances of planar networks: circular order ("Kalmanson") and a full description. No exponentials, no bound on the conductance. |
| Burger, Iozzi, Monod, arXiv:math/0404530 [part: theorem] | For a tree and any lambda > 1: lambda^d = cosh of a distance in hyperbolic space. |
| Same paper as in 1, appendix [part] | exp(d) with zero diagonal has one positive eigenvalue for **trees**; six proofs. Also: the resistance itself is of negative type on every graph. Nothing on exp(resistance) for graphs with loops. |
| Monod and Py, arXiv:1805.12479 [part: section on kernels] | If beta is of hyperbolic type, so is beta^t for 0 <= t <= 1. Same direction as Schoenberg: if K holds for c, it holds for all smaller c. It never raises the power. |
| Monod, "Notes on functions of hyperbolic type" (2020) [extract; the server could not be reached] | Has a section on trees. |
| Bapat's theorem [extract] | One positive eigenvalue and positive entries: then all powers of 1/L_ij give a positive matrix. A consequence of K, not a way to it. |
| Inhomogeneous free field, Kahane comparison [extract] | Nothing on this question. Kahane compares two covariances that are ordered point by point; here the order is of another kind. |
| Many-contact van der Pauw (Szymanski and others, arXiv:1504.05763) [extract] | Even sheets with a hole. No matrix law, no uneven sheets. |

## 5. Tools for the proof

- **"Cannot break first":** the plan (at the first break the null vector has a rate <= 0) is Hamilton's null-eigenvector condition from his maximum principle for tensors [extract]. I found no version for kernels or Riccati flows.
- **The hard step, a power that changes along the rim:** operators of variable order have a Garding inequality. Evans and Jacob, arXiv:math/0608056 [part: theorem 1.5 and the introduction], prove one for symbols bounded below by a growing function; they name Unterberger-Bokobza, Leopold, Hoh, Kikuchi-Negoro for variable order. Their exact conditions must be checked against our kernel.
- **How it could close the gap [mine, sketch].** Let the conductance on the rim be smooth and strictly above 1. Then near the diagonal P is like |x-y|^(2/sigma), power below 2. On weights with sum zero, -P is an elliptic form of positive sign at high frequency. Garding: -a.P.a >= (constant)(strong norm)^2 - C (weak norm)^2. The strong norm controls the weak one compactly. So a first break has a true null vector, at finite scale, and the rate argument may be used on it. Still open: a rate of exactly zero (then the break is not excluded; a small push is needed), and that the null vector is a distribution, so the rate formula must make sense for it.
- **First check for a critic:** the constants C must stay bounded while the sheet grows.

## 6. The law near the even sheet

- The linear problem in the disc is an integral transform along geodesics of the hyperbolic plane: Berenstein and Casadio Tarabusi, SIAM J. Appl. Math. 56 (1996) 755 [extract]. So "a cloud in the hyperbolic plane" has a known home. I saw no positivity law there.
- **The moment problem has a known name [mine].** Use the straight-line (Klein) picture of the hyperbolic plane: the point (1, x, q) with q >= x^2 lies in a round disc. Then "moments of degree n-4" are the ordinary moments up to degree n-4 of a positive cloud in a closed disc in the plane. Count: (n-3)(n-2)/2 on both sides.
- This is the *truncated moment problem for the disc*. Curto and Fialkow say degree 2 is solved explicitly [extract]; that is our six contacts. For higher degrees I found no explicit list.
- K near the even sheet uses only the tests |sum a_i z^i|^2, a part of all tests. This fits "exact for five, not complete for six".

## 7. Limits

- Not read: part 1 of the Lorentzian papers, Hamilton, Kahane, Bapat, Schoenberg, Curto-Fialkow, Berenstein-Casadio Tarabusi in the original.
- "Not found" means: not in these queries. The closest groups to ask or watch: Baker-Huh-Kummer-Lorscheid, Gorbounov-Kazakov, Monod-Py.
- Section 2 rests on reading their definitions correctly: a critic should check q against q/2.
