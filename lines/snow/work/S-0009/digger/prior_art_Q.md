# Is the weighted bound, the mean over all patterns, or the picture of closing angles in print?

25 December 2026, digger. Marks: [full] read in full; [part] read the named part; [abstract]; [quoted] only seen as quoted by another paper; [own] my own step, nobody has attacked it. Guess Q was dropped during this search (creative/ideas10.md), so part 1 is short.

## In short

1. **Closing angles for five contacts: in print since 2009, almost word for word.** Wirth and Dreiding, Lemma 2.1. What is ours is the use for sheets.
2. **Mean over all patterns: the operator is known, the answer too.** It is a Toeplitz operator on a weighted Bergman space. "Mean seen from every centre" is its Berezin transform. That a good Berezin transform is not enough is known (Zhao and Zheng). I found no general criterion that is simpler than testing all f. The link to contacts I found nowhere.
3. **Thin lines that fool the measurement:** the sensitivity map changes when line defects are present; this is in print for four-point probes in a row (Boll and others 2014). A theorem "no mean with a fixed weight bounds v" I did not find, nor the two-line example.

## 1. First-order weight, and lines near the rim

**The weight C y^2 / prod |z - x_i|^2.** I found it printed nowhere in this form. This is weak evidence: Koon, Wang, Petersen, Hansen 2013 has "exact, analytic expressions" for these weights [abstract] and stays unread; both free copies refused my requests earlier. Do not call the formula new. Szymanski and others, arXiv:1504.05763 [part: introduction], state that the weighting function is conformally invariant.

**Nearest works on lines and cuts**

| Work | What it says | Read |
| --- | --- | --- |
| Boll, Lotz, Hansen, Wang, Kjaer, Boggild, Petersen, Phys. Rev. B 90, 245432 (2014) | Four probes in a row, two ways to connect them. For an even sheet the two sensitivity maps differ. With many line defects they become the same, as on a wire. Checked against conformal mapping of one line defect. **So the map depends on the defects.** | [abstract] |
| Lotz and others, Appl. Phys. Lett. 105, 053115 (2014) | Computer study with random line defects: change from 2D to nearly 1D current; the small probe tends to show a slightly higher conductance than a square with edge contacts | [abstract] |
| Rouget and others, Metals 7, 369 (2017) | Discs of carbon with cracks, measured and simulated. A crack through the whole thickness, coming in from the rim, hardly changes the van der Pauw value. A flat crack parallel to the disc does, since it changes the thickness | [part: text without tables] |
| Golz and others, arXiv:1806.08162 | Crystals with parallel grain boundaries: conductance along and across them differs, by more than 20 times at 50 K. Read as a direction effect of the whole crystal, not as a wrong mean | [part: section on extended defects, conclusion] |
| Koon 2006 | A full short acts about 3.1 times its first-order value, a cut less than first order | [abstract, from S-0006] |

**These do not contradict the two-line example.** A full cut from the rim only changes the outline, and the outline does not matter for v (van der Pauw's own theorem, if the contacts stay on the rim and the sheet stays in one piece). A line that still conducts a little, between good plates, is a different thing: it stands between contacts with its whole length.

**The hand value in ideas10 is right [own, repeated].** Around the ring the links are rho/s, rho/(1-s), rho/(1-s), rho/s. Opposite links always have the product rho^2/(s(1-s)), and the sum of all four is 2 rho/(s(1-s)). So R_a = R_b = rho/2 for every s.

*Safe wording:* "Sensitivity maps are known to change with line defects (Boll and others 2014). We give a simple example in which a map made for the even sheet is wrong by any factor. We found no such statement in print."

## 2. The mean over all patterns

**Dictionary.** On the round sheet: h = ln sigma is the symbol; the analytic f with weight (1-|z|^2)^2 form the Bergman space A^2_2; "integral h |f|^2 (1-|z|^2)^2 >= 0 for all f" says that the Toeplitz operator T_h is positive. The case f = bump at w is the Berezin transform of h at w, which is the plain mean seen from w.

**What is known**

| Statement | Source | Read |
| --- | --- | --- |
| Symbols abs(z)^2 + a abs(z) + b exist with positive Berezin transform and T_h not positive (space without weight) | Zhao and Zheng, "Positivity of Toeplitz operators via Berezin transform" (2014) | [quoted] in arXiv:2212.02993 and 2603.10879 |
| For symbols that depend on the radius only, T_h is diagonal: T_h >= 0 exactly if every moment mean is >= 0. This is our P_n condition | Perala and Virtanen, arXiv:2212.02993 | [part] |
| Even the weaker question (positive up to a compact part) cannot be read off the Berezin transform near the rim, also for radial symbols. A conjecture of Perala and Virtanen is disproved | arXiv:2603.10879 | [part: abstract, introduction] |
| The derivative of the map from currents to voltages is minus the integral of h grad u . grad v | for example Garde and Hyvonen, arXiv:2403.03320 | [part: setting] |

So "seen from every centre is necessary, but not enough" is a known fact in another language. Only the statement for this space and its meaning for contacts are ours.

**Check for our weight [own, numbers].** h = t - sqrt(t) + b, t = |z|^2, b = 0.2073: the least centre mean is 0, but the pattern f = z has mean -0.0023. With -1.2 in place of -1: -0.0118. ([scripts/berezin_quadratic.py](scripts/berezin_quadratic.py); centres were taken on a grid.)

**An extra step [own, please attack].** Voltages of the whole sheet give the same condition with *no* weight: integral h |g|^2 >= 0 for all analytic g. The contact condition is the stronger one:

    1 = sum_k (k+1) t^k (1-t)^2 ,   so
    integral h |g|^2 = sum_k (k+1) integral h |z^k g|^2 (1-|z|^2)^2 .

If every term on the right is >= 0, so is the left side. (h bounded, g in the space without weight; then the sum converges.) The other way fails: poor for t < 0.4, good outside, h = -1 and +1: least mean +0.20 without weight, -0.57 with weight. So near the even sheet: **K implies that the whole sheet dissipates no more than the even one at equal currents, but not the reverse.** 3000 random ring sheets agree.

**Not found:** Bergman, Toeplitz or quadratic differentials together with impedance tomography or van der Pauw (arXiv abstracts: 0 hits for three groups of words; web searches). A search result, not a proof.

## 3. The closing angles

**Wirth and Dreiding, "Edge lengths determining tetrahedrons", Elem. Math. 64 (2009) 160-170** [part: sections 1 to 4, with proofs]. Six lengths whose four faces are triangles belong to a tetrahedron exactly if at one corner the three face angles have a sum below 360 degrees and obey the triangle inequality; "from the triangle inequality for spherical triangles". Lemma 2.1 sharpens this: one corner with three acute angles is enough to look at. Theorem 3.1 is the same with the Cayley-Menger determinant; they give it to Menger, with an early paper of Blumenthal for a similar way of proof. Their example with four good triangles and no body: five lengths 4 and one of 7.

So section 3 of ideas9 is this lemma after sending contact 1 to infinity. They treat true bodies (strict signs); the flat case is the border.

**Five points at infinity.** Lengths after sending one point to infinity, and Gram matrices of light-like vectors, are standard for ideal tetrahedra: arXiv:1802.08049 [part: introduction, section 3]. For four points at infinity of quaternionic hyperbolic space, arXiv:1505.01240 [part: theorem statements] has an exact condition by the sign of a determinant. I did not find the case of five real points written out. Rivin's work is about given dihedral angles of a polyhedron in 3-space; here five points need 4-space, so it is only a neighbour [memory]. "Tetrangle inequalities" in distance geometry (Crippen and Havel) are limits on one distance when the other five are known; that is the "smallest repair" table of the creative researcher [memory, name seen in search results].

**One formula for every number of contacts [own, please attack].** Pick any two contacts a, b. For the others put

    C_kl = ( L_ak L_bl + L_bk L_al - L_ab L_kl ) / ( 2 sqrt( L_ak L_bk L_al L_bl ) ),   C_kk = 1.

**K holds exactly if C has no negative eigenvalue.** Reason: take the block of a and b out of L. It has one positive and one negative eigenvalue. What remains (Schur complement) is -D C D with a positive diagonal D. So L has one positive eigenvalue exactly if C >= 0. Meaning:
- C_kl is the cosine of the angle at corner b, with a at infinity. The quartet (a,b,k,l) obeys its law exactly if C_kl lies between -1 and 1.
- Five contacts: C is 3 x 3. That is the closing of three angles.
- n contacts: (n-2)(n-3)/2 angles, all at **one** pair of contacts. The other quartets then follow.

This is ordinary linear algebra (Schur, Schoenberg), so not new as mathematics. It may be handy: one pair is enough, the numbers are pure cosines, and unknown contact resistances cancel. Check: 20,000 random tables with 4 to 8 contacts, never a disagreement. The five-contact table fails at every pair, with the angles of ideas9 ([scripts/pair_angles.py](scripts/pair_angles.py)).

## Limits

- Not read: Koon 2013 and 2014, Zhao and Zheng 2014, the full texts of Boll and Lotz (free copies only at a site that refuses automatic requests).
- Several exact arXiv word searches gave 0 hits; such searches see abstracts only.
- The two [own] steps were tested in numbers, not attacked.
