# Is the theorem, or its argument, in print?

Digger, item I, 25 December 2026. About [theorem.md](../theorem.md).
Marks: [full] read in full, [part] read in part, [abstract] abstract only, [second hand] from another text, [memory] not checked.

## Answer

**I found nobody who states the theorem or uses the argument.** That is a search result, not a proof that it is new. Not read: Koon, Wang, Petersen, Hansen 2013 and 2014 (the nearest work), and the full text of Tang 2026.
**Single steps are known.** Coordinates from potential and stream function, the kept determinant, and the first variation are standard. The combination "D stays, F falls" I did not find.

## 1. Nearest results on the van der Pauw value

| Work | What it has | What it lacks |
| --- | --- | --- |
| Price 1972, J. Phys. D 5(6), doi 10.1088/0022-3727/5/6/315 [abstract] | Even sheet with direction: the method gives the geometric mean of the two main resistivities | The abstract speaks of one tensor for the sample. "Tensor changes from place to place, det constant" is not in it |
| Koon and Knickerbocker 1992 [abstract] | One reading is a weighted mean with some negative weights | No bound seen |
| Koon and others 2013, 2014 [abstract] | Exact weights for small local changes; 2014 goes beyond first order | No bound in the abstracts. **Main unread risk** |
| Szymanski and others 2013, arXiv:1301.1625; 1412.0707 [part] | One insulating hole: the inequality as a conjecture | No proof ("not known yet") |
| Miyoshi, Crowdy, Nelson 2021, CMFT 21, 707 [part] | One insulating hole, proved with Fay's identity | **Exactly one hole.** Sec. 8: more holes are expected to work, "details remain to be worked out" (my short form) |
| Ausserlechner 2022, JAMP 10, 960 [part] | One hole, simpler proof. The introduction names error bounds for uneven sheets as the motive and says uneven conductance "is supposed to" act like small voids | No proof for uneven sheets |
| Ausserlechner 2023, ZAMP, doi 10.1007/s00033-023-02069-8 [abstract] | Any number of holes, complementary plates | Links between plates, no van der Pauw inequality in the abstract |
| Tang, 9 December 2026, Zenodo 25023289 [abstract] | Any number g of holes. Four contacts cannot fix the conductance; at least 20(g+1)^2 contacts can | **Even conductance only.** No inequality in the abstract |
| Chen, December 2026, physics-commons issue 976 [part: issue and part of the proof text] | Claims that the value falls steadily as a round, centred hole grows. Lean proof | Round centred hole only. Status there: "AI-checked", expert review still to come. I did not run it. Method: products and chords, not ours |
| Feng 2026, doi 10.1063/5.0350218 [abstract] | Weights for local Hall readings | No bound |

**What Ausserlechner 2022 lists as open** (end of the paper): steady fall with hole size; the general behaviour against hole size; contacts on different rims; contacts of finite size; a conducting hole; more than one hole.
**What our theorem would answer, if it holds:** the bound by 1 for more than one hole, and the opposite bound for conducting holes, with all contacts on the outer rim.
**What it does not answer:** the other end of the envelope, the steady fall, contacts on different rims, finite contacts.

"Cornbleet": Crossref shows no work on van der Pauw under this name. Perhaps the name is wrong.

## 2. The source that seemed dangerous is harmless

Shapovalov and others 2024, MFiNT 46, 517 [part: introduction, model, conclusions], read from the public web archive; the journal is open access and its server did not answer. The words "non-physical results" are not a result of this paper. It refers to Koon and Knickerbocker 1992. Its own model is a ring of four resistors, and it shows odd single resistance curves. In the parts I read it never compares a van der Pauw value with the smallest and largest local value. **No counterexample there.**

## 3. The theorem that step 1 needs (rough sigma)

- Bers and Nirenberg 1954: representation theorem behind all of this [second hand, through the next two].
- Alessandrini and Magnanini 1994, SIAM J. Math. Anal. 25, 1259, doi 10.1137/S0036141093249080 [second hand: Magnanini's survey arXiv:1604.00530, sec. 2.3, read]. For bounded measurable coefficients u + iw = F(chi(z)), chi a quasiconformal homeomorphism, F holomorphic. "Geometric critical points" are the zeros of F'.
- Alessandrini 1987, Ann. SNS Pisa 14, 229 [part, numdam]: rim data with N maxima give at most N - 1 critical points inside, simply connected domain; sec. 4 treats rough coefficients.
- Astala, Lassas, Paivarinta 2005, arXiv:math/0401410 [part, LaTeX]: a quasiconformal map carries bounded measurable conductivities to such conductivities, with the formula DF sigma DF^t / J.

**How to put it together (my reasoning, please attack).** u + iw is quasiregular and its rim values run once around the strip. So F is one to one by the argument principle, and u + iw is a homeomorphism. No smoothness is needed. Care: the two ends of the strip are at infinity; cut them off or map to a disc.

## 4. A shorter way to step 5, also for rough sigma

p_w is the Jacobian of the pair (u, p) in the coordinates (u, w). Both u and p solve the **same** equation. Such pairs are called sigma-harmonic mappings.

- Alessandrini and Nesi 2001, ARMA 158, 155, doi 10.1007/PL00004242 [abstract; its Theorem 3 read as "Theorem B" in their paper COCV 7, 379 (2002), part]: the pair is locally one to one exactly when no combination a u + b p has a geometric critical point.
- Same paper [abstract]: then the Jacobian is not zero almost everywhere, for measurable coefficients. Repeated in arXiv:1810.03003 [part].

**Use (my reasoning, please attack).** A combination a u + b p has currents only at contacts 1, 3, 4, and they add up to zero. So its stream function on the rim is a step function with at most three steps: one rise and one fall. It has one maximum arc and one minimum arc, so there is no critical point inside (section 3). Hence p_w has one sign almost everywhere. The same for q with contacts 1, 3, 2. This would replace the maximum principle for the adjoint equation and remove the smoothing there. The limit for point contacts, and steps instead of continuous rim values, must still be written out. The common sign of p_w and q_w comes from the edges, as in theorem.md.

## 5. The other tools

- **Stream coordinates giving diag(1, sigma^2).** I did not find this exact line in print. It follows at once from the transport formula above and the kept determinant. Call it standard, not ours. Potential and stream function as coordinates are common in fluid mechanics (for example Gopalan 2009, doi 10.1080/10618560902798079 [title only]).
- **F > |D|** (step 3) is the Kalmanson condition d13 + d24 >= the other two sums. Known for flat networks: Forcey, arXiv:2108.00550; arXiv:2601.08465 [both: search extract]. Those are networks, and the condition is only this first inequality, not ours.
- **Keller, Dykhne:** duality for mixtures in two dimensions [memory]. It explains why sqrt(det) appears. No four-contact bound found.
- **Quadrilaterals:** between two contacts of finite size, the resistance lies between those for the smallest and the largest sigma (Rayleigh) [memory]. That is the two-contact relative of the theorem. It does not give it, because single four-contact readings are not monotone. I found no four-contact version.
- **Decay along a strip** (only for the older route): Toupin 1965, doi 10.1007/BF00282253; Knowles 1966, doi 10.1007/BF00253046; Wheeler and Horgan 1976 for second-order equations in two dimensions, doi 10.1090/qam/450770 [titles checked, content from memory].

## 6. What I searched and what stayed closed

Web searches with the words asked for; Crossref from 2023 on; arXiv for "van der Pauw" from January 2025 on and in mathematics; the works that cite Szymanski 2013, Miyoshi 2021 (both papers), Ausserlechner 2022, Koon 2013 and 2014 (OpenAlex, titles). None has a title that points to our theorem.

- **Koon 2013 and 2014:** free author copies are recorded at DTU Orbit (doi 10.1063/1.4826490, 10.1063/1.4896947). DTU Orbit (403) and core.ac.uk (robot check) refused my automatic requests. I stopped there. A person can open them in a browser: core.ac.uk/download/43246145.pdf.
- **Tang 2026:** Zenodo refused direct downloads from this network. The abstract comes from DataCite. A person can open zenodo.org/records/25023290.
- Research repositories without a DOI, theses and books are not covered. Two theses would be worth a look: the one Ausserlechner cites as [14] or [15], and work from Szymanski's group.
