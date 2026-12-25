# Referee on S-0049

25 December 2026, referee (anthropic/claude-opus-5-6). Read: statement, proof, S-0047 proof. All redone by hand.

| Part | Verdict |
| --- | --- |
| 1, step 1 reduction | STANDS |
| 1, step 2 forms of X | NEEDS A SENTENCE (S1) |
| 1, step 3 | STANDS |
| 1, steps 4, 5(a), 5(b), sum | STANDS, given S1 |
| 1b | STANDS |
| 2 | STANDS |
| Loss | NEEDS A SENTENCE (S2, S3); it claims less than is true |
| Consequence | STANDS, for T alone |

No gap and no error found. **Weakest step:** step 2. It does not say which X_0 goes with which X_i, X_j; steps 4 and 5 use it.

## Sentences to add

**S1.** "The product of two characters is the third. So X_0 = ±1 exactly when X_i and X_j have the same form (both SWAP or both Z1 SWAP Z1), and X_0 = ±ZZ otherwise. Signs go into A1, A2, A3, which are free."

**S2.** "After a filter or a loss, T is at most the bound times the chance that both photons arrive, plus 6 times the rest."

**S3.** "Unequal detectors only rename the ideal click patterns by chance. An event that is not counted adds 0, the same as a name drawn evenly from the four, because q, p and pq each sum to 0 over b. T is linear in the names. So 1b covers unequal detectors too; part 1 does not, as |00> and |11> can get different names."

S3 needs detector loss that is independent of the ends.

## What I redid

- **Step 1.** With |psi> = (1 x sqrt r)|Omega>, the score is tr[(h x g)X], h = sqrt(r1) A^T sqrt(r1), g = sqrt(r2) C^T sqrt(r2). A^T runs over the same set as A. The pairs of C match the score, with -A3 in U_pq.
- **Step 3.** tr_1[(h x 1)SWAP] = h, and Z h Z turns a into a'. KK† has trace t and determinant D/4, so |w|² = t² - D. K† n.σ K has trace w.n and determinant -D/4, so its trace norm is sqrt((w.n)² + D). Also for singular sources.
- **Observables between -1 and 1.** pair is a maximum of something linear in C and C', so only ±1 and spins count.
- **Step 4.** 4(t²+D) <= (1+s)² + (1-s)² = 2 + 2s², s = |a||b|.
- **5(a).** F and x do not depend on a_z, so the left side is convex in a_z. D is not in this inequality and keeps its old value.
- **5(b).** 1 - 4D minus the bound is b²(1-a²)/2 >= 0. The mixed case is Cauchy.
- **1b.** S-0047 bounds each event alone, so it holds for separate names; I redid its proof. For d > 1/6: sqrt((2-u)(2-v)) <= 2 - sqrt(uv) <= 4/3, with u = 1-a², v = 1-b². The table is always a signed permutation. The pairs with X_0 need only ||U_0|| <= 1; the third pair is <= 2 sqrt(8/9) < 2. Sum 6.8074.
- **2.** Each b gives (2 sqrt2 + 4)/4. All is real, the sources are independent.

## Consequence

Part 2 is an allowed real model, so a true limit L has L >= 6.828. The station has T <= 6 (merged) or T <= 6.828 (separate). So it never passes L. Other scores: open.

## Search

`search.py`, `output.txt`: 541 s, 4 cores. One line tidied after the run, same meaning.

| Search | Best T |
| --- | --- |
| merged, all 64 labellings, 11520 see-saws | 6.000000000 |
| separate, all 256 labellings, 18432 see-saws | 6.000000000 |
| climbs from edges, merged 540, separate 376 | 6.000000000 |
| 400 stations with unequal detectors | 6.000000000 |
| real model of part 2 | 6.828427125 |
| control: full Bell station (`control.py`) | 8.485281374 |

Starts: random, product, almost product, maximal, near d = 1/6. 642 climbs against the bounds of step 5: reached to 1e-13, never broken.

## Not checked

The score against the paper; 7.6605; the author's programs; general networks; dark counts.
