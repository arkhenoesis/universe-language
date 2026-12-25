# Is the theorem in print? (searched 2026-12-25, about 36 look-ups)

**Verdict: the full theorem was NOT FOUND. A large PART is in a day-old preprint. No counterexample with closed answers was found.**

| Work | Assumes | Concludes | Lacks, against our theorem | Read | Label |
|---|---|---|---|---|---|
| MacGregor, *On Hurwitz's theorem and the faces of a convex body*, hexagon:2612.02236v2, 24 Dec 2026, [pdf](https://hexagonmath.org/pdf/2612.02236) | compact convex body; **face lattice modular** | Thm B / Cor. 5.4: exactly free joins of points, strictly convex bodies, Hermitian bodies n≥3 over R, C, H, and 3×3 over O. No symmetry or smoothness | no answers, no (A),(B); modularity is assumed; eggs not shown smooth or two-answer | statements and intro, not proofs | PART |
| Labardini-Fragoso, Neumann-Coto, Takane, PAMS 140 (2012), [arXiv:0903.0643](https://arxiv.org/abs/0903.0643) | face lattice modular, irreducible, body not strictly convex | face-preserving homeomorphism to Hermitian sections over R, C, H, **or** dim 8, 14, 26 | not affine; planes over 8, 14, 26 open | Theorem 1 | PART |
| Alfsen, Shultz, Acta Math. 140 (1978), [link](https://doi.org/10.1007/BF02392307) | strongly spectral; Hilbert ball property (finite dim.: exposed faces projective) | Jordan state spaces | the ball property excludes non-round eggs and is assumed | only as quoted by others | PART |
| Ayupov, Yadgorov, [arXiv:1110.0400](https://arxiv.org/abs/1110.0400) | strongly spectral and **symmetric** | JB state spaces | symmetry | theorem statements | RELATED |
| Barnum, Hilgert, [arXiv:1904.03753](https://arxiv.org/abs/1904.03753) | spectral and **strongly symmetric** | simplex or simple Jordan | much symmetry; no sums, no eggs | introduction, extracts | RELATED |
| Niestegge, [arXiv:2312.13213](https://arxiv.org/abs/2312.13213) | spectral order unit spaces, finite capacity | two-answer models are the strictly convex smooth bodies; symmetric transition probability gives self-dual cone | no classification of higher rank | extracts | RELATED |
| Jenčová, Pulmannová, [arXiv:2102.01628](https://arxiv.org/abs/2102.01628) | centrally symmetric state space | Alfsen-Shultz spectral iff strictly convex and smooth | only the egg case | theorem statement | PART (eggs) |
| Zhou, [arXiv:2612.32878](https://arxiv.org/abs/2612.32878) | decomposition, symmetry, composites | complex matrix sums | symmetry, composites | extract | RELATED |
| Niestegge, [arXiv:2601.01936](https://arxiv.org/abs/2601.01936) | two-point homogeneity | Jordan atom spaces | homogeneity | extract | RELATED |

## What this means

1. MacGregor's Cor. 5.4 is the decomposition in our conclusion. If (A),(B) give a modular face lattice quickly, what is left is: eggs are smooth and two-answer, and no strictly convex factor has three or more answers. A face lattice cannot see this last point: every strictly convex body has a modular one.
2. Care with that source: it says all content but one sentence was written by AI and "has not been understood without AI interpretation". It reports a Lean formalization ([repository](https://github.com/macgregor-sudo/projective-face-lattices), not opened, not run). It is not refereed.
3. It names a second, older route for the Hermitian factors: Veronesean caps (Krauss, Schillewaert, Van Maldeghem; De Schepper et al.). Not opened. A specialist should check whether this gives a refereed proof of the step.
4. It also has an example where the lattice of **exposed** faces is modular but the full face lattice is not. Check which lattice our proof uses.

## Looking for a counterexample

Arxiv:1110.0400, Remark 2.5, lists spectral non-Jordan sets from Alfsen-Shultz:
- L^p balls: eggs, consistent.
- The quartic family t⁴ ≤ (…): an earlier note in this project finds its answers not closed. Not rechecked here.
- The "compressed ball with triangular equator" (triangular pillow, three answers, smooth except three points). **This is the one to check.** If it is strictly convex, our theorem says its answers cannot satisfy (A) with closedness. Likely the answers fail to be closed at the three vertices, but I found no formula and did not verify it.

Nothing found contradicts the theorem.

## Not opened or not searched

- Alfsen-Shultz: both books and the 1976 Memoir (Thm 8.87 seen only as cited). Acta paper not read directly.
- Araki 1980; Iochum; Iochum-Shultz; Edwards-Rüttimann; Riedel.
- Choe-Greechie-Chae (compact orthomodular lattices): title only. Zierler 1961: record only. **These two are the nearest untested risk** on the topological side.
- Salzmann et al., Kolmogorov 1932, Kramer, Knarr, Immervoll: not opened.
- Facially symmetric spaces, Wilce (abstract only), Chiribella-Scandolo, Müller-Ududec, van de Wetering, Westerbaan, Gudder, Kummer-Mazzola: not examined.
- Papers citing Barnum-Hilgert were not listed systematically; web search only.
- Barnum's 2019 talk: not read. arXiv:2607.24474: abstract only, no classification there.

## For a specialist

Ask: (a) does closedness of minimal projective units in a finite-dimensional spectral set force the covering law or modularity, and is this in Alfsen-Shultz ch. 8 to 10 or in Iochum? (b) Does Choe-Greechie-Chae or Zierler already classify the compact orthomodular lattice that arises?
