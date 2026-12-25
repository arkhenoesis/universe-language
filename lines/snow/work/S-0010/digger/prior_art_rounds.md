# The rule "own opposite": is it in print?

25 December 2026, digger. Marks: [full], [part], [abstract], [quoted] (search result or another paper), [memory], [own] (my step, not attacked).

## Verdict

**Yes, it is in print. The rule is dead as new mathematics.** Dickenstein and Tobis, "Additive Edge Labelings", arXiv:0904.2600 (2009) [part: problem, definitions, statements, proofs of the easy half] ask exactly our question: when is a label on each link the sum of two private labels, f(i,j) = g_i + g_j, counted on a clock with d steps? Their Theorem: exactly if
- every **even** round has alternating sum 0, and
- for **even d only**, every **odd** round has an even sum.

For odd d no odd round says anything by itself. This is our rule for every graph and every number of kinds. Every finite commutative group is a product of clocks, so the general case follows step by step. They also count the private labels that fit: 1 for odd d, 2 for even d (connected graph with an odd round). They use the normal form of the matrix of links and places (Smith).

**What is left of ours [own]:** the sentence "on a table in which all places are linked, trios tell everything exactly if every kind is its own opposite". It is a two-line corollary. The case of two signs is classical (two-graphs, below).

## 1. The same rule under other names

| Name | What is there | Read |
| --- | --- | --- |
| **Two-graphs** (Seidel) | Links with signs, places may switch sign: the set of "odd" trios fixes everything | [part] as told in Chien and Waldron, arXiv:1312.5393 |
| **Flows on signed graphs** (the mirror of our question: our "safe sums" are flows when every link counts as negative [own]) | Beck and Zaslavsky, math/0309331: groups of odd order behave alike. DeVos, Rollova, Samal, arXiv:1701.07369: for even order one more number decides, how many independent kinds are their own opposite. Qian, arXiv:1805.07878: flows fall into equal classes, one for each such kind | [abstract]; [part]; [part] |
| **Homology of signed graphs** (the "twisted" version) | Chen, arXiv:2508.11288: homology for any commutative group; the kinds with 2a = 0 have their own symbol there | [part: abstract, introduction] |
| **Rank of the matrix of links and places** | Over numbers where 1 + 1 = 0 the rank is places minus pieces; otherwise places minus *balanced* pieces (Jeurissen, Zaslavsky), told in arXiv:1303.3083 | [quoted] |
| **Tetrads** (Spearman 1904) | One hidden factor leaves r12 r34 - r13 r24 = 0. Drton, Sturmfels, Sullivant, math/0509390: tetrads generate *all* such laws. So for sizes, quartets are enough, for any number of tests | [part] |
| **Crossing of plant lines** (diallel, Griffing 1956) | Yield = g_i + g_j + special part. The special part has p(p-3)/2 free numbers, so three parents show nothing | model [quoted], count [memory] |
| **Telescopes** | (N-1)(N-2)/2 phases, N(N-3)/2 sizes, as a gauge theory | arXiv:2108.11399 [part] |
| **Neutrinos** | The product m11 m22 m12* m21* cannot be changed by private phases: two places with links to themselves | arXiv:1502.06508 [quoted] |
| **Real or complex quantum states** | Chien and Waldron: if no two states exclude each other, triple products fix a set of states up to private phases. arXiv:2612.22054: a set of pure states in d levels can be made real exactly if all rounds of length 3 to d + 1 are real; d + 1 cannot be lowered | [part]; [part: statements] |
| **Synchronization** | Links with direction only, as far as I saw. The sum form I did not find there | [quoted] |

Our contacts belong to the row of tetrads: contact resistances are private sizes, and L_12 L_34 / (L_13 L_24) is a ratio of the two halves of a tetrad. This is worth one sentence in S-0009: *the readings that do not depend on the contacts are Spearman's tetrads.* The law K itself is an inequality and is not touched by this.

**Not settled.** "Kotzig" and "local complementation": two short arXiv searches, nothing that fits; not looked at closely. Balance in psychology with three or more relations: one search on group size and one on group labels found no statement on trios against quartets; arXiv:2505.22802 treats any group, but with direction. Cameron and Tarzi, "Switching with more than two colours" [quoted]: a different game, there switching exchanges colours, and in finite cases everything can be switched into everything.

## 2. Is there a place in nature where closed rounds decide "own opposite or not"?

**For links without direction I found only one: neutrinos, and that is not ours.** For links *with* direction three cases have data. In each the field already asks the question and uses the trio, so we would learn a method, not something new.

| Case | "Own opposite" means | What the data must look like | Rival | State |
| --- | --- | --- | --- | --- |
| **1. Pictures from linked telescopes** | the source looks the same after a half turn: every wave is real, plus or minus | For each trio of stations the sum of three phases, with error: only 0 or 180 degrees if yes, any value if no | Errors that do not sit at one station (leakage, averaging over time); a trio so small that it cannot see the shape gives 0 anyway | Public: github.com/eventhorizontelescope/2019-D01-01, black hole M87, csv files, licence file there. I read the README and the file list only. **The answer is published**: not symmetric [quoted] |
| **2. Rings of three superconductors** | the phase steps between the pieces are 0 or 180 degrees | Flux in the ring without outside field: 0 or 1/2 of a quantum if yes, other values if time has a direction in the material | Trapped flux; a ring too small to hold the full value | Tsuei and Kirtley 1994: one half, in rings with three joints, not with two [quoted]. Numbers in papers; I found no data file |
| **3. Three single photons** | the inner states of the photons can all be written with real numbers | Three pair overlaps and the counts of threefold events; the round of three has phase 0 or 180 if yes | Mixed states and lost photons lower the size and can hide the phase | Menssen and others, arXiv:1609.09804 [abstract]; arXiv:2410.15883 [abstract; tables of phases quoted]. No open data file seen |

If one is wanted, case 1 is the only one with an easy public file. It would be an exercise with a known answer. The black hole data were not opened beyond the README, so a plan could still be locked first; but the published answer is known to us, so it is **not** a blind test.

## 3. Advice

- **Do not make this rule the next question as mathematics.** Use it as a known tool and cite Dickenstein and Tobis.
- "Can somebody inside count the kinds?" is answered for exact readings: trios show even or odd, even rounds the rest. Open to my knowledge: *how many noisy readings* are needed to tell k from k' kinds. I did not search that.
- What may still be ours is the use in the programme: the short reason for clm-exavkdwc (three signs of pairs multiply to plus, so four patterns with weight 1/4). It needs a check against the original proof and an own search.
- For the owner the story stays good and true: one small known rule stands behind friends and foes, quarks, telescopes, plant lines and contacts on a sheet. That it is known makes the likeness more solid, not less.

## Limits

No site refused me in this search; one file (Cameron and Tarzi) did not load. Dickenstein and Tobis: the harder half of the proof was not checked. Their paper is a preprint in the copy I read; I did not look for a journal version. Spearman, Griffing, Seidel and Zaslavsky were not read in the original.
