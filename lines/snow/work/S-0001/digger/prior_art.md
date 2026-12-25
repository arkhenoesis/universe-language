# Prior art for the "pleccative" subject (S-0001, digger)

25 December 2026. Question: what in the zip is known under another name?

**How it was read.** F = read in full, or all parts that matter here. P = read in part. A = abstract only. S = seen only through another source, not opened. "Own check" = a small exact computation or a short argument by the digger, not a source.

**Symbols.** v = hidden amounts per label, S = their sum, Q(v) = max(0, 2 max v - S), d_i = S - 2 v_i.

## Table

| Item of the zip | Known as | Source and place | Read, how sure | What is left |
| --- | --- | --- | --- | --- |
| Word "pleccative" | A meme. A third sign, written with a bar, beside plus and minus | pleccative.davep.dev; LessWrong post by Hastings, 11 Dec 2026; two weak news pages | Both pages F. Original X post not seen. Start date disputed: 30 Nov (two pages) or 2 Dec 2026 (davep) | Nothing. The word covers only the arithmetic, not stages 2 to 7 |
| Addition of labelled sizes (a) | Addition on a metric spider | Basrak, J. Appl. Prob. 47 (2010) 1136, Eq. (4), p. 1139. Says: commutative, not associative for k >= 3, k-1 inverses | P (sections 1, 2). Certain | Nothing |
| The same, with cyclic product (b) | Multisign Algebra | arXiv:2512.05421v3, Def. of addition and multiplication; Z/s x P | P (introduction, related work, definitions, list of theorems, conclusions). Certain | Nothing |
| Many inverses exclude associativity | Standard argument | Same paper, section 2 | F. Certain | Nothing |
| Unit steps | Boyer-Moore majority vote | Moore, Report 32 (the MJRTY algorithm); similarity noted in arXiv:2612.15936, section 2 | Report F. Own check: 25,123 sequences, no mismatch | Nothing |
| Adding two reduced values | Merging Misra-Gries summaries with one counter | Agarwal et al., Mergeable Summaries (PODS 2012), Lemma 1, Theorem 1 | That section F. Own check: 625 pairs, no mismatch | Nothing |
| Every order leaves at least Q | Lemma 1 there with k = 1; also Prop. 3.6 of arXiv:2612.15936 | as named | F for both places. Certain | Exact set of end results, see below |
| Latent v and readout Q (c) | Frechet mean on a spider, times total mass | Basrak p. 1140 (after Sturm 2003, Prop. 5.7); Hotz et al. arXiv:1202.4267, Def. 2.7, Thm 2.9 | Basrak P, Hotz P, Sturm S. Certain. The zip says this itself in stage 2, R5 | Nothing |
| Q as a number | Smallest length of a sum of arrows with lengths v_i | Vissani hep-ph/9906525, Eq. (3): smallest neutrinoless double beta mass; N terms noted | That section F. Certain | Nothing |
| Q = 0 | Polygon inequality; 0 lies in the many-valued sum | Viro arXiv:1006.3034, section 5.1 | That section F. Certain | Nothing |
| Numbers d_i, "balanced zero hides structure" | Folded first moments; directional derivatives of the Frechet function; stickiness | Hotz, Def. 2.7; Lammers, Van, Huckemann arXiv:2311.08846 (directional and perturbation sticky, remark on folded moments); arXiv:2304.05025 | P, P, A. Sure | Stage 2 R1 and R3 (limited probe budget) not found |
| Rebuilding v by added probes (d) | Linear algebra with J - 2I; near kin: finding a ReLU network by queries | no exact source | Search only | Small result; easy once a branch is open |
| Mass-conserving transfers, threshold (n-2)/(2(n-1)) (d) | Stochastic matrices, majorization | no source for the threshold | Search only | Not found. Elementary |
| Cyclic masks, exact inverse (d) | Circulant matrices, difference sets, coded aperture ("uniformly redundant arrays") | Fenimore and Cannon, Appl. Opt. 17 (1978) 337 | S. Fairly sure | Only the way Q realises the mask |
| Equal pair and triple counts (e) | k-deck problem, homometric sets | Keleti and Kolountzakis math/0603415, Cor. 1.1, Thm 2.22, 2.23; Grünbaum and Moore 1995 | KK P, GM S. Certain. Own check: the pairs at n = 24 and 60 agree | Nothing |
| State and observer together (f) | Minimal realisation, unique up to a change of basis; gauge freedom in gate set tomography | Petreczky and van Schuppen arXiv:1010.5160; Nielsen et al. arXiv:2009.07301 | P, P. The link is an own argument | A short list of n + n² experiments; noise bound |

## 1. The four named sources

**Who coined the word.** A pseudonymous user of X, in a joke post "i made a third type of number". The post on LessWrong and the Python page came later and took the word over. Both use exactly the rule of the zip for three signs: equal signs add, unequal signs cancel, the larger keeps the rest, signs multiply in a circle. The LessWrong post also has distributivity, the loss of associativity, two inverses, and associativity when two of three signs agree. So "no unique definition" in the zip is true of the meme, not of these two pages.

**Same sense in the zip?** In stage 1 yes, extended to n labels. From stage 2 on "pleccative" names something else: a hidden list of amounts and one readout. In that model the hidden addition is ordinary.

**arXiv:2512.05421** appeared a year before the meme. Its version 3 names Basrak as the origin of the addition. It also separates itself from loops, quasigroups, hyperfields and polysign numbers.

**arXiv:2612.15936** was read in the zip only as an abstract. It contains two things that matter: the bound max(0, 2 max - sum) for every order (Prop. 3.6) and the remark on Boyer-Moore and Misra-Gries.

## 2. What the zip has wrong about its sources

1. **Stage 6, two papers exchanged.** The masks A ∪ (B+1) and A ∪ (B+d+1) are Theorem 2.23 of Keleti and Kolountzakis, math/0603415. The zip credits "Theorems 2.22-2.23" of Jaming and Kolountzakis, math/0207051. That paper ends its section 2 at 2.9. Its Theorem 3.2 (n = pq) fails when a prime is 2, and its closing explanation for n = pqr is wrong; the later paper says both.
2. **Stage 6, the full answer is known.** Every subset of Z_n is fixed by its triple counts, up to a shift, exactly if n is a power of an odd prime, a product of at most three odd primes, or 2, 4, 6, 8, 10 (Cor. 1.1).
3. **P54-R01 is not what the zip says.** The original is about graphs with the same cycles (Whitney). It is not a general statement on "geometries with the same signatures". The zip does say that it had not read it. P95 and P96 treat weighted graphs read by contrasts; their pair formula uses similar algebra, not the readout Q.
4. **Basrak is missing,** though the zip knows that the spider addition is older.

## 3. The leads, one by one

- **Boyer-Moore, Misra-Gries:** confirmed, exactly.
- **Annihilation A_i + A_j -> 0:** confirmed as the same unit rule, in space and time. Deloubrière, Hilhorst, Täuber (cond-mat/0209471, F up to the 1D model): for q > 2 "there exists no microscopic, local conservation law". The longer paper (cond-mat/0403246, P) says the difference is strictly conserved for q = 2. ben-Avraham and Redner 1986: S.
- **"Only two cancelling kinds keep a lasting difference":** the first half is said there, for a conserved difference. The second half needs care: a kind with more than half of all units always survives. Mairesse and Moyal (arXiv:1404.6677, P) prove the matching fact for random arrivals: with p >= 3 mutually cancelling groups the store is stable under every policy whenever each group has a share below one half (Thm on stability, third line); with two groups it never is. That is Basrak's Theorem 1(iii) for units.
- **Sticky means, tree space, tropical line:** confirmed. Three half rays from one point are the tropical line and the space of trees with four leaves (Speyer and Sturmfels math/0304218, example d = 2, n = 4, P). The tree-space paper of Billera, Holmes and Vogtmann: S.
- **Hyperfields:** Viro's triangle sum a, b -> [|a-b|, a+b] is associative (his proof: quadrilaterals). By the same proof the sum of many sizes is an interval with smallest value Q(v) (own step). It forgets the labels. It is a different, associative repair of the same rule.
- **Loops, quasigroups:** refuted for three or more signs; arXiv:2512.05421 says so. Polygroups and fusion categories: not searched.
- **Gate set tomography, realisation:** confirmed as frame. Known controls T and Q generate all matrices with equal column sums (own check, n = 2 to 6, dimension n² - n + 1). Only multiples of 1 commute with all of them. So the theorem of stage 7 follows from the uniqueness of minimal realisations. The zip's next question, unknown controls, is gate set tomography.
- **Decision models:** refuted in this form. Ditterich 2010 (PMC2999395, P) has, for three choices, one input minus half of each other one. That is "largest against average", not Q.
- **arXiv:2602.21207, Kim, three-sign cancellation:** not close. Plus and minus cancel; the third sign swallows both and adds the sizes; two third signs give several results. The defect 2 min(a,b) is there, for (+,a), (-,b), (third,c), and means a + b - |a - b|. It cites neither spiders nor multisign algebra.
- **Entangled qubits:** Higuchi, Sudbery, Szulc (quant-ph/0209085, F): numbers v_i <= 1/2 are the smaller eigenvalues of the parts of some pure state of n qubits exactly if Q(v) = 0. It is about existence: a given state with Q = 0 need not be pure. For larger parts the inequality is necessary, not sufficient (their closing remark). Qian, Alonso, Eberly (arXiv:1806.08415): A.
- **Mixed whole:** "v_i minus the others <= 1 minus the largest eigenvalue of the whole" follows in one line: add a partner that makes the whole pure, then use that closing remark. Bravyi (quant-ph/0301014, P) describes this step. We found nobody who writes the inequality, but it should be called a corollary, not a result.
- **All end results of a Boyer-Moore type pairing:** the coordinator's formula is right in 1,256 cases (own check, n = 2 to 5), and one-pass orders reach everything that free pairing reaches. Zero is reached exactly if S is even and Q = 0. The proof is short: x pairs among the others leave r = v_i - (S - v_i) + 2x. We found no source. arXiv:2612.15936 lists such sets by computer. The nearest name is "sizes of maximal matchings in a complete multipartite graph"; look there before any claim.

**Own leads.** (1) Voting by small agents: any protocol that finds the largest of k groups needs at least k² - k states per agent (Natale and Ramezani arXiv:1901.06549, theorem in their lower-bound section, P). This is a proved cost of the memory that the label-and-size value throws away. (2) Jaffe arXiv:2609.24816 (P): how long until a mean on an open book sticks, with real gene trees. (3) Momeni and Hooshmand arXiv:2611.33206 (P): hidden counts read from the inner state of Boyer-Moore.

## 4. Our own claims and the old programme

No claim mentions majority cancellation, spiders, triple counts or polygon inequalities for parts; the search tool matches words only. Nearest, all in `view-from-inside` unless noted:

- **Close to stage 7:** clm-qd9bwk8k (an influence is invisible exactly if it lies in the commutant, up to an inner turn), clm-6f8rmqpu, clm-4psf3hn7, clm-vgyverqj (more data of the same kind never split a fibre). Stage 7 section 3 is a classical example of these.
- **Same kind of question:** clm-582v34db and clm-vue72d89 (space-from-links), clm-fe9tgy4f, clm-2vxyrh44 (E0), clm-qcrehaua (quantum-links: loads and resets separate signs).
- **Questions touched, loosely:** qst-9gyp8tcs, qst-3kg6hxfx, qst-hnavaapr.
- **Old programme:** P54, P95, P96 exist in full in its local store and were read in their first parts. No earlier work on this arithmetic was found.

## 5. What is left

We found no earlier work, in a few web and arXiv searches, for:

1. the classes of balanced states that a limited probe budget cannot separate, min(d_i, budget), and the sharp budget (stage 2, R1, R3);
2. the sharp transfer share (n-2)/(2(n-1)) (stage 3, C2);
3. the exact set of end results of all orders;
4. the explicit experiment list and noise bound of stage 7.

All four are short and elementary. An expert may call them exercises. In none does the third sign do deep work. In 1 and 2 it matters in one plain way: with two labels a common amount cannot be seen by adding, with three it can.

## 6. Three known results not to reinvent

1. **Basrak 2010, Theorem 1.** Random sums under this addition: if one label outweighs the others, ordinary growth; at the balance point, half a bell curve; if none outweighs, the sum stays bounded. Hotz et al. extend it to open books.
2. **Higuchi, Sudbery, Szulc 2002.** Q = 0 is the exact condition for the parts of a pure state of qubits. This is the strongest link to nature that we found, and it needs no new arithmetic.
3. **Keleti and Kolountzakis 2006, Cor. 1.1** (with Grünbaum and Moore 1995). It settles for which n triple counts fix a set.
