# Critic 2 on S-0002

25 December 2026. Under attack: `record.md` and the finding `best-whole-of-two-state-parts.md`. Own programs, none shared with the worker or the orchestrator: `edges.py`, `frontier.py` (with `klyachko_2x3.json`), `climb.py`, `classical.py`, each with its `.out`.

**In short.** The mathematics stands. The newness of the second half does not: the 2 x 3 example, with the same two spectra, was printed in 2018. Two sentences of the record are false as worded.

## Must repair

**1. The failure at 2 x 3 is published, with exactly our two spectra.**
Sentences: "Not found in few searches: the failure of a purest whole at 2 x 3" (record); "found nothing on the failure at 2 x 3" (finding).
- Xin Li, *Maximal lexicographic spectra and ranks for states with fixed uniform margins*, arXiv:1801.00986 (v2, 27 November 2018), Example 3.7. A fully mixed two-state and a fully mixed m-state part, m = 2k + 1 odd. The spectrum with the largest first entry (then second, and so on) is (4^k, 1, 1)/2m. Another whole has (4^(k-1), 3, 3)/2m and smaller rank.
- For m = 3 these are (4,1,1)/6 = (2/3, 1/6, 1/6) and (3,3)/6 = (1/2, 1/2): our X and Y.
- Li uses them against a conjecture of Klyachko (quant-ph/0409113, Conjecture 6.4.2): the whole with that spectrum also has the least rank. A best whole for all measures would have both. So "no best whole" follows from Li in one line. Li does not say "majorize".
- The example also follows from Klyachko's printed list for 2 x 3 (same paper, A.3.1). For fully mixed parts one line reads 0 <= 3n3 + n2 + n4 - n1 - n5 - 3n6. With spectrum (x, 1-x) this gives x <= 1/2.
- What may be left: the word "majorization", the elementary proof, and the contrast with two-state parts. The finding must say so. Its second half should be "known example, short own proof".

**2. "For parts with two states: yes" is false for the question asked.**
The question is: "Does Q say everything that single parts can say about the whole?" Take v = (0, 0) and v = (1/2, 1/2). Both have Q = 0. In the first case the whole is surely pure. In the second it can be anything from pure to fully mixed. The worker's own T1 has the other side, p <= sum of the v_i. True is: Q says everything about how pure the whole *can be at best*. The finding words this rightly ("least mixedness").

**3. Point 2 compares numbers in different units.**
Sentence: "it is silent whenever Q is silent, and gives a smaller number when both speak".
- As numbers this is false. v = (0.5, 0.01) gives Q = 0.49 and an entropy bound of 0.92 bits. In 100,000 random lists the entropy number was above Q in 34,330. Proved is: the entropy bound is at most h(Q), the entropy of the best whole.
- "Smaller" also fails with one nonzero v: then the two are equal. The bracket behind it says so, the sentence does not.
- The headline "never does better" has no size in it. For larger parts it is false: sizes 2, 2, 5, all fully mixed, give Q = 0 but an entropy bound of 0.32 bits. This belongs in point 4.

## Should repair

**4. The title says more than was shown.** "A two-state with a three-state part does not" (title) and "For larger parts: no. ... there is no purest whole any more" (record). Shown is one list. By Klyachko's list, 500 random 2 x 3 spectra have a best whole in 483 cases and none in 17. Say "need not".

**5. "Without entanglement nothing balances" contradicts our own words.** S-0001 defines "balanced" as Q = 0. The record's next lines say that independent noise on two parts gives Q = 0. Proved is: without entanglement the whole is at least as mixed as its most mixed part. And "a zero that hides a crowd needs entanglement" holds only if "zero" means a pure whole, not Q = 0.

**6. The orchestrator's random check checks nothing.** `no_best_whole.py` builds f as a unitary divided by sqrt 2, so f is fully entangled from the start, and then finds the partner fully mixed. That is the conclusion put in. The finding leans on it: "Random wholes, built wholes and a second program found none." No program of the worker or the orchestrator searches 2 x 3 wholes for (x, 1-x). Mine do (see below); cite those or drop the sentence.

**7. "Measuring the purity of the whole is nearly always better"** is an opinion from a table in `worker/plan.md`. No run supports it. Mark it as a judgement.

**8. The searches cannot be checked.** "Not found in few searches", but `S-0002/digger/` is empty, and no search words are given.

## Remarks

**9.** "(10,000 shots)": it is 10,000 *per axis*, three axes, 400 runs, and the true whole is pure and unlinked.

**10.** "Among all wholes one is the purest": one *spectrum* is best. Many different wholes have it.

**11.** "One whole wins in one measure, another in entropy": right, and now sharper. By Klyachko's list the least entropy for the fully mixed 2 x 3 pair is exactly 1 bit, reached by Y. This settles the open point in IDEAS ("between 0.585 and 1 bit"), as far as that list is complete.

**12.** Y is a familiar state: the even mixture over total spin 1/2 of a spin 1/2 and a spin 1. In S6, (3,3) times (2,2,2) = (4,1,1) + (3,3) + (2,2,1,1) + (1^6): X and Y are its two largest pieces, and neither is above the other. I recognised the spin form myself and have no source for it.

**13. The classical twin is missing, and it would make the contrast stronger.** Joint tables with given lists are the subject of "minimum entropy coupling" (Cicalese, Gargano, Vaccaro, arXiv:1901.07530). Own count over all corners:

| Random lists | without a best joint table |
| --- | --- |
| 2 x 2 | 0 of 2000 |
| 2 x 3 | 40 of 2000 |
| 3 x 3 | 38 of 300 |
| 2 x 2 x 2 | 511 of 2000 |

A round case: three two-state lists with v = (0.5, 0.4, 0.2). So for three two-state parts the classical world often has *no* best whole, and the quantum world always has one. The fully mixed 2 x 3 pair is the other way round: classically it has a best table. I found no source that says this, after two searches. It is a lead, not a result.

## What I tried to break and could not

- **Majorization for all lists in [0, 1/2].** The proof covers n = 1 (Q = v, the part itself), n = 2, zeros, equal largest values (then Q = 0) and many v = 1/2. The corners of the polytope are right: with one polygon condition tight, the last value is again 0 or 1/2; with two tight, all others are 0. Own construction without a solver: 1515 lists, among them 15 edge cases and 1500 round lists full of ties; largest deviation 4e-16.
- **"Every whole that reaches 1/3 has this spectrum."** Right. The top vector must take 1/3 + 1/3 from the three-state part. What is left there is one pure level, so the rest is a product with spectrum (1/6, 1/6).
- **"No whole majorizes both."** Right. It would need (x, 1-x) with x >= 2/3, and a two-state partner forces x = 1/2. Three independent roads agree: the hand proof, Klyachko's list, and climbing over wholes with exactly mixed parts. The climb for both goals at once stops at 0.90 of what is needed.
- **Is 2 x 3 the smallest failure?** Yes. Below it there is only 2 x 2, and by the first half two-state parts never fail, however many.
- **Entropy comparison, ties and edges.** 100,000 lists with ties: it never speaks when Q is silent and is never above h(Q).
- **Separable wholes.** The bound max v is right for any number of parts (Nielsen and Kempe, applied to part i against the rest), and it is reached.

## Literature

| Source | What it says | Read |
| --- | --- | --- |
| Li, arXiv:1801.00986 | our example at 2 x 3 (Ex. 3.7, m = 3); large gaps in rank for n x (n+1) (Ex. 3.8) | these parts |
| Klyachko, quant-ph/0409113 | Thm 6.3.1 cited rightly; Conj. 6.4.2 and list A.3.1 are not mentioned by us | these parts |
| Bravyi's two-part condition, as quoted by Klyachko (3.8) | contains the case of two two-state parts | there |
| Carlen, Lebowitz, Lieb, arXiv:1301.4605 | asks for the least entropy whole of two given parts; it lies at an extreme point | introduction |
| Satyanarayana, arXiv:1305.3672 | the fully mixed 2 x 3 pair has no pure whole | first page |

For the first half (one best whole for any number of two-state parts, in every measure) I found no source either.
