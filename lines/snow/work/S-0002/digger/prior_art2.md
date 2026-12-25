# Prior art, second round (items A to E)

25 December 2026, digger. How I read a source: **F** = the text itself, all parts that matter here. **P** = in part. **A** = abstract, or what a search page showed. **S** = only through another paper. "My step" = a conclusion of mine that no source prints. "Not found" means: not found in a few searches.

## Short answers

| Item | Known as | Source and place | Read | What is left |
| --- | --- | --- | --- | --- |
| A. The set of possible ends | maximal matchings of a complete multipartite graph | Sitton 1996, Furman Univ. Electronic J. of Undergraduate Math. 2 | S | two lines from Sitton; the set itself not found in print |
| B. v_i <= sum of other v_j + g | subadditivity of 1 minus the largest eigenvalue, used on a pure whole | Klyachko quant-ph/0409113 Thm 6.3.1; Audenaert 0705.1276 Thm 1; Shi 2205.13043 Thm 1 | P, F, P | nothing as mathematics; use as a test for a partner not found |
| C. Data | see the list | | descriptions only | one good set, one good second |
| D. Q in double beta decay | "well of unobservability", "chimney", closed Majorana triangle | Vissani hep-ph/9906525; 2603.06787; 2511.15391 | P | nothing |
| E1. One-number sizes: two kinds | groups covered by finitely many cyclic groups | B. H. Neumann 1954/55, Thm 6.3 | F | the wording with kinds; an exercise |
| E2. Two-number sizes: more kinds | cutting R^d into finitely many disjoint semigroups | Kemperman 1986, Indag. Math. 89, 71-78 | A, S | nothing deep |

## A. The end-state set

A run that cancels unlike units in pairs until one kind is left is a maximal matching in the graph where unlike units are joined. In such a graph the units left over are always of one kind. So "only one kind left" is not an extra condition.

Sitton: the largest matching in a complete multipartite graph with n points and n' points in the largest class has min(floor(n/2), n - n') pairs. I saw this only as quoted in a search result; the journal page did not give me the file.

My step: kind i can be left with r units exactly if the rest, with v_i - r units of kind i, can be paired off fully. By Sitton this needs S - r even and no class above (S - r)/2. That gives

max(1, 2v_i - S) <= r <= min(v_i, S - 2m), r of the parity of S, m = largest other class.

This is our formula. **So it is two lines from a published theorem. Do not claim it as new.** I found nobody who prints the whole set. I searched for spectrum of maximal matchings, equimatchable, edge domination number, Boyer-Moore outcomes, merge order of Misra-Gries, coloured balls. One nearby fact: Boyer and Moore prove that the input splits into the c copies left and (n - c)/2 unlike pairs.

## B. The unseen partner

**It is known, and a sharper form is known.**
- Klyachko 2004, section 6.3, asks how close to pure a two-part state can be when its parts are given. Theorem 6.3.1: the greatest possible top eigenvalue is the sum of min(lambda_i, mu_i). So **the least possible g is half the sum of |lambda_i - mu_i|**, for any dimensions, and it is reached. Our |v_1 - v_2| is only the first term.
- Audenaert 2007, Theorem 1: 1 + |rho|_q >= |rho_1|_q + |rho_2|_q for q > 1 and every mixed two-part state. Large q gives g <= v_1 + v_2.
- Shi 2022, Theorem 1: the polygon rule for v = 1 - top eigenvalue, pure states, any dimensions, any grouping of the parts. Count the purifying partner as one part and our statement is there.
- Ge and others 2401.02066, Theorem 1: for an entropy, "polygon rule for all pure states" and "subadditive for all states" are the same thing. The bridge is purification. This is our one-line step, in print, for entropies. (P)
- arXiv:2610.28162 (October 2026) gives new inequalities for three parts in every dimension, and a short proof of Klyachko's lemma. These use more eigenvalues and are the next stronger tests. (P)

**As a test.** Walter, Doran, Gross and Christandl (1208.0365, supplement "Experimental Noise") bound the global purity from below by local spectra, from Audenaert: tr rho^2 >= sum of local purities - (N - 1). They use it to show that a state is pure enough. We would use the other side, to show that it cannot be pure. I did not find that use in print. This is a gap in use, not in mathematics. An experiment on entanglement polytopes with photons exists (1502.05095, A).

**Against the entropy form** S(whole) >= S_i - sum of the others:
- *Qubits: Q always tells at least as much.* If Q = 0, a pure whole exists (Higuchi, Sudbery, Szulc), so no valid bound can object. Also in amount: g >= Q gives S(whole) >= h(Q), and h(Q) >= h(v_i) - sum of h(v_j), since h is concave with h(0) = 0. My step. In 200,000 random lists of 2 to 5 qubits there was no exception. For three qubits Q saw a partner in 50 percent of lists, entropy in 20 percent.
- *Larger parts: sometimes one, sometimes the other.* A part with six equal levels and two qubits at 1/2: Q = 0, but the entropy bound gives 0.58 bit. My example.
- So for parts with more than two levels, use both, and Klyachko's form.

**A limit.** g > 0 says "the watched whole is mixed". It cannot tell a quantum partner from classical noise.

**Check.** 20,000 random mixed two-part states with 2 to 4 levels: no violation of Klyachko's bound beyond rounding (-1.5e-15).

## C. Public measured data

I opened no result file. **Zenodo blocked our network** (403, "unusual traffic", with a link for a person to unblock). I did not go around the block. What I say on Zenodo sets comes from DataCite, so file lists and sizes are missing there.

The error estimate is mine: with N clicks per setting the largest eigenvalue of a qubit has a statistical error of at most about 1/(2 sqrt N). Calibration errors are usually larger.

| Set | Licence | Size | Inside, by its description | Use |
| --- | --- | --- | --- | --- |
| **Three photons, GHZ to biseparable**, figshare 33952156 (2026) | CC BY 4.0 (DataCite; figshare's own field is empty) | 3.8 MB, 194 files | full tomography of a family of states: four settings 50/50 to 90/10, ten angles each; files per setting and matrices. The readme warns that qubit 2 is bit-flipped | **best**: small, three unequal parts, many states. Number of clicks not stated in the readme |
| **Donor in silicon**, two nuclei and one electron, figshare collection 5471706 | not shown | GHZ tomography 42.5 MB (article 14898984); all parts together over 8 GB | raw GHZ tomography, Bell states, gate set tomography | **second**: parts of different nature, so unequal noise is likely |
| Three quantum dots in silicon, Zenodo 4722604 | CC BY 4.0 | unknown | "data accompanying the publication"; GHZ fidelity 88 percent (A) | good if raw counts are inside |
| Seven of ten superconducting qubits, figshare 22802981 | CC BY 4.0 | 88 kB | a seven-qubit density matrix (Fig. 3) | easy to use, no raw counts |
| 96 qubits, random settings, Zenodo 24116174 | CC BY 4.0 | unknown | 1024 settings x 1024 shots, angles and outcomes | statistical error near 0.001 per qubit, but the parts are alike, so Q = 0 is almost sure |
| Ten-qubit GHZ, Zenodo 21915359 | CC BY 4.0 | unknown | counts on an IBM machine, readout error near 1 percent | same objection |
| Four-photon GHZ, Dryad z08kprrv4 | CC0 | 182 GB | certification runs | too heavy |
| Spin and two photons, Copenhagen archive (DOI 10.17894/ucph.ae40a3f7-cf34-44e3-98ee-cf780fd11ea2) | not shown | 1.7 GB raw | fidelity measurements | probably no full single-part states |
| Ten ions, Zenodo 2527010 | CC BY 4.0 | unknown to me | data of four figures, tab-separated | purities of groups; single parts not stated |

The KIT set 10.35097/RNbuograoVUFQNBB is about one qubit, not three.

**Warning for the plan.** With maximally entangled parts every v is near 1/2 and Q = 0 whatever the noise. Q > 0 needs one part that is much more mixed than all the others together. In the photon set this can happen only near the biseparable end, where v is near (0, 1/2, 1/2) and Q sits on its edge.

## D. Neutrinoless double beta decay

- *Measured:* no signal. KamLAND-Zen, full data: half-life above 3.8e26 years, effective mass below 28 to 122 meV, depending on the nuclear calculation (A).
- *Inverted order:* the effective mass is never zero. The least value for a massless lightest neutrino is 15.7 to 22.3 meV (2511.15391, P).
- *Normal order:* it can be zero. With sin^2(theta12) = 0.3092, dm21 = 7.50e-5, sin^2(theta13) = 0.02215, dm31 = 2.513e-3 (from memory, not taken from a page) I get **Q = 0 for a lightest mass from 2.4 to 6.5 meV**.
- *With errors:* above 10.0 meV or below 0.2 meV the effective mass exceeds 1 meV at 3 sigma for every phase (Penedo and Petcov, 2603.06787, conclusion, P).
- *Is "a zero that hides three masses" worked out?* **Yes, fully.** Merle and Rodejohann 2006 (hep-ph/0603111, P) call the region the "chimney", 2603.06787 the "well of unobservability". 2511.15391 says that a zero would not exclude Majorana neutrinos and uses the closed triangle to fix the two phases. We can cite it as an example. There is nothing to add.

## E. How many signs?

**E1. Nearest theorem.** B. H. Neumann, "Groups covered by finitely many cosets", Publ. Math. Debrecen 3 (1954), 227-242. Page 242, **Theorem 6.3: a group can be covered by finitely many cyclic groups if and only if it is finite or cyclic.** I read this page in the original. Later papers credit the fact to Baer (Acciarri and Shumyatsky, J. Algebra 407 (2014), p. 359).
- For whole sizes E1 follows at once (my step). The values form a group, covered by finitely many infinite cyclic groups, so it is the whole numbers. The kinds other than the first lie on its negative side, and two endless lists k, 2k, 3k... and l, 2l, 3l... on one side always meet. So there is one negative kind.
- For sizes from any ordered group one needs the covering lemma: cosets of subgroups of infinite index can be left out. Neumann's page 227 gives its place as (4.4) of "Groups covered by permutable subsets", J. London Math. Soc. 29 (1954), 236-248 (S). A formal proof is in Lean's Mathlib, file GroupTheory/CosetCover.
- I did not find E1 with kinds and sizes anywhere, neither as a theorem nor as an exercise. Call it an exercise from Neumann.

**E2. Nearest theorem.** J. H. B. Kemperman, "Decomposing R^d into finitely many semigroups", Indag. Math. 89 (1986), 71-78. By its abstract it finds the exact structure of the additive semigroups that occur in a partition of R^d into finitely many disjoint Borel semigroups. The publisher's page refused me. The cone case is printed in 1205.2074, Theorem A.1: a convex cone occurs in such a partition exactly if it is a finite disjoint union of relatively open polyhedral cones. **So "worlds with finitely many kinds, free grouping and sizes of several numbers" is Kemperman's subject.** He starts from R^d; E1 gets the group from the rules. That is the difference.

**Others near by**
- Abu-Ghazalah and Ruskuc, 1205.6169: semigroups that are finite disjoint unions of copies of 1, 2, 3, ... This is our world with whole sizes, without 0 and without opposites. They prove finite presentation and residual finiteness, not a count of kinds. They say there is no general structure theory. (P)
- Multisign Algebra, 2512.05421v3: unique opposites follow from free grouping (section 2), and the largest associative parts of its system are exactly the two-sign subsets. This is the nearest statement in our own field. It does not say "exactly two". (P)
- Donoven: a group is a union of two proper subsemigroups exactly if it has a non-trivial left-orderable quotient (quoted in 2002.04072 as in preparation, S).
- Partitions of groups (Zappa's survey and others) are about finite groups, as far as I saw. Not read.
- Half-open cone decompositions are standard in lattice point counting (Koeppe and Verdoolaege, S). They are a tool there. Nobody calls the cone a sign.

**Who states the contrast "one number: two signs; a third sign needs two numbers"?** T. Golden, on the polysign page (archived copy of 11 April 2021, F for the part on sums) and on Usenet: sums in two signs form a line, in three signs a plane, in n signs a space of n - 1 dimensions. He takes it that equal amounts of *all* n signs cancel together. He proves no theorem, and does not show that a third sign is impossible on a line. So **the slogan is his; the impossibility half is Neumann's**; I found nobody who joins them. LessWrong comments on the pleccative post regret the lost associativity, but no one gives a theorem.

For cube coordinates on hexagon grids I found the rule x + y + z = 0, but no source that reads the three sectors as signs. Three-phase current and balanced ternary: I did not get to them.

**A hole in the text of S-0003/proof.md.** Condition (0) is one-sided: "one is always the other plus a size". If the adding of sizes may depend on order, this does not make sizes plus opposites a group, and the bracket "so P is the positive part of a totally ordered group" is false. Example: maps x -> 2^n x + b with n > 0 and b any whole number, or n = 0 and b > 0, where p + r means "first p, then r". Of two different maps one is always the other plus a map of the set. But take q: x -> 2x + 1 and p: x -> 2x. Then q - p is x -> x + 1/2, which is neither in the set nor an opposite. **Repair:** ask for differences on both sides, or let sizes add in any order. Whether the theorem itself fails without the repair, I do not know.

## Not reached

Sitton's paper and Kemperman's paper themselves; Zappa; Neumann's first 1954 paper; all file lists on Zenodo; three-phase and balanced ternary; polygroups.
