# Reading of sections 8 to 10, and of the quoted theorems

25 December 2026, anthropic/claude-opus-5-6. Sections 1 to 7 taken as given.

**Verdict: sections 8, 9 and 10 stand. No gap, nothing wrong; five steps need a sentence** (S1 to S6, all mine). No theorem is used outside its conditions; rows 2 and 3 of table 2 rest on my own argument.

## 1. Steps

| Step | Verdict | Why |
| --- | --- | --- |
| 8 common partner is an equivalence relation | STANDS | p kills v and both its partners, so u and t; also if a rest is the O plane |
| 8 families closed, their space Hausdorff | STANDS | closed relation, compact space |
| 8 Lemma 6 | STANDS | both lines lie in the plane G |
| 8.1, 8.2 lines, planes | STANDS | also for n = 4 |
| 8.3 projective space | NEEDS A SENTENCE: S1 | dimension n − 1 ≥ 3, so Desargues is a theorem; no strange plane, no O |
| 8.4 polarity | NEEDS A SENTENCE: S2, S3 | |
| 8.5 Gleason | NEEDS A SENTENCE: S4 | |
| 8.5 size of W_c | STANDS | recomputed for n = 3, 4, 5 |
| 8 families cut V/ℝ1; bundle | STANDS | limits lie inside, dimensions are equal |
| 8 Gysin | STANDS | multiplying by ε has kernel and cokernel of total size 2, so one chain 1, ε, …; also for r = N − 2 |
| 8 Thom space, squares | STANDS | any base, coefficients 0/1; no manifold needed |
| 8 power of two | STANDS | own program to n = 200,000: for n ≥ 3 and d = 1, 2, 4 only n = 3, d = 2 |
| 8, 9 induction | STANDS | uses smaller n, and Lemma 3, which does not use the list |
| 9a class sums depend on x only | NEEDS A SENTENCE: S5 | |
| 9b, 9c, 9d | STANDS | sphere simply connected (N ≥ 4), fibres connected (D ≥ 3); the cut shrinks E to a point |
| 9 points, eggs, corollary, converse | STANDS | in an egg only opposite pairs add up to 1 |
| 10 limits, bounded size, (A) and (B) in the limit | STANDS | at most N answers; the inner ball bounds them; ω(t) → 0 |
| 10 all states, all lists | NEEDS A SENTENCE: S6 | |
| 10 connected, n kept | STANDS | each answer keeps a value ≥ 1 − e |

**S1.** Take the coordinates of P_c from a hyperplane L_w. It is of kind 3, so its field is F with the usual topology; wild isomorphisms of C are avoided. Joins are continuous: a limit of lines through u_j → u and v_j → v ≠ u is the only line through u and v.

**S2, it is a polarity.** *One to one:* if L_u = L_w, both have the same partner on the line uw, so X_u = X_w. *Onto:* n − 1 points spanning a hyperplane H have a common partner w, so H = L_w. A partner of two points of a line is a partner of the whole line.

**S3, it is definite.** An alternating form makes every point its own partner. R: only the identity is possible; a symmetric form without zeros is definite. C: continuity leaves identity or conjugation; a symmetric complex form has zeros. H: continuity is free, since every automorphism is inner; scaling gives a Hermitian or a skew form. A skew form is a sum of terms x̄ i x after a change of basis, with the zero (1, j). So the form is Hermitian and definite.

**S4.** Gleason is stated for functions ≥ 0. φ(X_v) is bounded: add a constant, take it off after.

**S5.** Let q and q′ read x. Top answers of q are partners of all non-top answers of q′, and the reverse. So the top blocks have the same rest and the same sum. Go down block by block.

**S6.** Call answers partners if they stand in one *limit* question. Then 2(b), 2(c), 3 and 4 hold as before, since they only read quantities. Every answer is in a limit question: read X_w itself.

*Cross-check, from memory:* by Adams, U² ≠ 0 with nothing between needs r = 1, 2, 4 or 8. For n ≥ 4, r ≥ 9.

## 2. Quoted theorems

Hatcher = *Algebraic Topology*, pi.math.cornell.edu/~hatcher/AT/AT.pdf. WP = Wikipedia. (s) = seen only in a search extract.

| # | Theorem, section | Source | Conditions met |
| --- | --- | --- | --- |
| 1 | Homology with closed chains, 3 | WP *Borel–Moore homology*: locally compact, closed in a manifold | yes |
| 2 | Duality for closed, not compact F, 3 | Hatcher 3.44 is for compact sets only | yes, my argument: 3.35 for Q and Q∖F, five lemma |
| 3 | No compact cohomology above N, 4, 5 | not found as stated | yes, my argument: the set is closed in an open U; long sequence of U and the rest |
| 4 | V∖T connected, 5 | same sequence, Hatcher 3.35 | yes |
| 5 | Alexander duality, 6 | Hatcher 3.45: compact, locally contractible, proper | yes, P is a retract of an open set |
| 6 | Mayer–Vietoris, 6 | not looked up (standard) | yes, open sets |
| 7 | Leray–Hirsch, 6 | Hatcher 4D.1: any base | yes |
| 8 | Invariance of domain, 7 | Hatcher 2B.3 | yes |
| 9 | Frobenius, Zorn, 7 | arXiv:1010.2156 (s) | yes, finite dimension |
| 10 | Bruck–Kleinfeld, 7 | not found | not needed, Zorn is enough |
| 11 | Moufang plane, alternative ring, 7 (no diamond) | WP *Moufang plane* | yes, shifts for every line |
| 12 | Symmetries of the cone, 7 | WP *Symmetric cone*, O included | yes |
| 13 | Veblen–Young, 8 | WP: three points a line, dimension ≥ 3 | yes |
| 14 | Polarity from a form, 8 | Encyclopedia of Mathematics, *Correlation* | yes with S2, S3 |
| 15 | Gleason, 8 | arXiv:1803.06882, Thm 3.3: R, C, H, dimension > 2, real part of the trace | yes with S4 |
| 16 | Gysin, Thom class, 8 | Hatcher 4D.9, 4D.10: any base | yes |
| 17 | Sq^r splits, 8 | Hatcher 4L.8 | yes; checked for r < 600 |
| 18 | Bundle over contractible base, 9 (no diamond) | topospaces.subwiki.org (s): paracompact | yes, E is compact |
| 19 | John, 10 | WP *John ellipsoid* | yes, N − 1 ≤ N |
| 20 | Blaschke, 10 | WP, also for compact sets not convex | yes; the answers need the second form |

Row 15: that paper calls an older statement for H wrong, because of the trace. The proof uses the corrected form.

## 3. Test from outside

- **arXiv:1110.0400, Remark 2.5: the sharpest test.** A spectral body that does not split and is not Jordan: t⁴ ≤ (x² − y²)((1 − x)² − z²), y and z of any dimension. With closed answers it would refute the claim. Its answers are not closed: the top state of x + εt runs to (1, 0, 0) (`quartic.py`, one y, no z). That is the middle of an edge, so not pure; by section 2, (A) and (B) make the pure states closed. The same argument serves more y or z. With none it is a disc.
- **arXiv:2312.13213** (Niestegge): two-answer worlds are eggs, as here. Its triangular pillow would have to fail "closed"; I found no formula and did not compute it.
- **arXiv:1904.03753** (Barnum, Hilgert): spectral and strongly symmetric bodies are simplices or simple Jordan state spaces. Fits; it assumes much symmetry, so it does not contain the claim.
- **WP *Topological geometry*** (s): compact connected projective spaces of dimension ≥ 3 are over R, C or H. Supports 8.3.

I found nothing that contradicts or contains the claim, in a few searches only. "Closed" carries much weight.

## 4. Not checked

- Sections 1 to 7 (only their quoted theorems), 11 to 13.
- Books of Alfsen and Shultz, Iversen, Bredon, Varadarajan: not opened.
- Facial homogeneity, facially symmetric spaces: not looked up. Polarities of strange compact planes: one search, nothing useful; section 8 does not need them.
- 28 look-ups. Web pages came through a summarizing tool; Hatcher was read directly.

Programs: `check.py`, `quartic.py`, outputs `.out` beside them.
