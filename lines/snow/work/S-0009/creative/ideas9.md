# After the proof of K: the right condition, and what five contacts know

**Correction, same day: Guess Q below is FALSE, and without any bound on the error.** See [ideas10.md](ideas10.md). The random tests here missed it. Guess R is not hit by the counterexample, but it lost its best support.

25 December 2026, creative researcher. Marks: **[P]** proved here by hand, nobody has attacked it; **[S]** seen in numbers; **[G]** guessed. Seeds are fixed. sigma = conductance, v = van der Pauw value of a quartet.

## In short

1. **[P]** Near the even sheet the exact condition for K (all contacts) is an average, but not of the plain kind: the mean of ln sigma, weighted by |f|^2, must be >= 0 for **every** analytic pattern f, not only for patterns around single centres.
2. **[S, G]** For strong unevenness neither ln sigma nor sigma gives the condition. The mean **resistivity** seems to give a safe one: if every such mean of 1/sigma is at most 1, K held in all tests. (The same guess for one quartet, 1/v <= weighted mean of 1/sigma, is false: ideas10.)
3. For five contacts K is one more triangle law, for **angles** (a known lemma about tetrahedra). The digger's table has five good quartets, but the pieces do not close to a body in space.

## 1. The exact condition near the even sheet [P]

Half plane, ln sigma = small function rho. For the even sheet P = (x-y)^2. A null weight a has sum a = sum a x = sum a x^2 = 0. A weak spot at z changes ln P(x,y) by a negative number times (x-y)^2 / (|z-x|^2 |z-y|^2). Multiply out for null a. With f(z) = sum a_x/(x - z) only one square is left:

    change of <a,Pa>  =  - (positive number) * integral rho(z) |f(z)|^2 (Im z)^2 dA.

f is analytic and falls like z^-4 (it is a quadratic differential, so the condition is the same after every conformal map). So:

**For small unevenness K holds for all contacts exactly if integral ln sigma |f|^2 (Im z)^2 dA >= 0 for all such f.** In known words: ln sigma is the symbol of a **Toeplitz operator on a weighted Bergman space** (weight (1-|z|^2)^2 on the round sheet), and this operator must be positive. The digger looked it up ([prior_art_Q.md](../digger/prior_art_Q.md), section 2): the operator is well studied; I know of no simpler exact test than "all f". The link to contacts on a sheet was found nowhere.

*Round sheets:* the f are 1, z, z^2, ..., and with t = r^2, n >= 2

    P_n = - integral_0^1 ln sigma(t) t^(n-2) (1-t)^2 dt.

[S] Checked on 200 random ring sheets: relative error 2e-2, 2e-3, 2e-4 at unevenness 1e-2, 1e-3, 1e-4, so only second order is missing ([right_condition.py](scripts/right_condition.py)).

**Your question: "an average seen from every growth centre?"** Necessary, but not enough. (Known in another language: this average is the Berezin transform, and it does not decide positivity; Zhao and Zheng 2014, as quoted in arXiv:2212.02993.) The mean around a centre w is the case f = one bump at w. K also asks for all mixtures of bumps. Seen from distance R, the plain mean is a mixture of the round conditions with positive weights, so one bad condition can hide [P]. Example [S]: a poor ring 0.2 < t < 0.6 in a sheet with ln sigma = eps may be 1.56 eps deeper for K, but 1.83 eps for all centre means ([centre_average.py](scripts/centre_average.py)).

**At the rim** the bumps shrink to a point. So sigma >= 1 on the rim stays necessary; inside, poor spots can be forgiven. In a round sheet the middle is forgiven most by patterns with many waves; in the examples above the pattern n = 2 was the one that broke.

**What are quartets here?** Four contacts at x_i are the case f = 1/((z-x_1)(z-x_2)(z-x_3)(z-x_4)). So v = 1 + weighted mean of rho, a weight that is never negative.

## 2. Strong unevenness: resistivity on the safe side

A spot c in a round sheet s; largest spot radius that K forgives, and what three means would allow:

| s | c | exact | ln sigma | 1/sigma | sigma |
| --- | --- | --- | --- | --- | --- |
| 1.05 | 0.95 | 0.450 | 0.447 | 0.440 | 0.454 |
| 2 | 0.5 | 0.530 | 0.454 | 0.356 | 0.554 |
| 10 | 0.1 | 0.823 | 0.454 | 0.177 | 0.742 |
| 100 | 0.5 | 0.987 | 0.702 | 0.453 | 0.910 |

- Mean of ln sigma is **not** the exact condition: 50 of 1500 sheets scaled to "smallest mean = 0" break K, by up to 1e-3 of P_1 in the three I printed. Mean of sigma is neither necessary (row 3) nor enough (58 of 1500).
- **Guess R:** if the |f|^2 mean of 1/sigma is <= 1 for every f, then K holds. [S] Round sheets: 0 broken in 623 random ones that meet the condition; 0 in 2871 scaled to meet it exactly; 0 in 67 climbs ([mean_resistivity.py](scripts/mean_resistivity.py)). Caution: the climbs end near even sheets or at the rim condition, where the margin is 0 by itself.
- **Guess Q (false, see the top)**, the same for one quartet: 1/v <= mean of 1/sigma with the weight of that quartet. [S] 0 of 419 on ring sheets, 0 of 2200 random squares uneven both ways (ln sigma anywhere from +-0.1 to about +-12), 0 in 19 climbs; smallest margin 0.005 of the squared contrast ([quartet_mean.py](scripts/quartet_mean.py), [quartet_mean_grid.py](scripts/quartet_mean_grid.py)). The mirror statement v <= mean of sigma is **false** (27 of 419, 21 of 2200).

## 3. What the digger's table says

Send contact 1 to infinity: r_ij = sqrt( L_ij / (L_1i L_1j) ) for the other four contacts are **lengths**. (Standard for points at infinity of hyperbolic space.) Then

- a quartet with contact 1 obeys the four-contact law exactly if its three lengths form a triangle. This is one **face**;
- K for five contacts says that the four faces **close to a tetrahedron** in space.

Four good triangles need not close. At one corner the three face angles must obey a <= b + c in all three ways, and a + b + c <= 360 degrees. That is all. **This is known:** K. Wirth and A. Dreiding, "Edge lengths determining tetrahedrons", Elem. Math. 64 (2009) 160-170, Lemma 2.1 (strict signs, for true bodies; the flat case is the border). Ours is only the use for sheets:

**[P, from Wirth and Dreiding] K for five contacts = three quartets that share two contacts obey their law, and their three angles at that corner form a triangle on the sphere.** (Three edges and three angles at a corner fix all six lengths, and such a corner exists in space exactly under this law.) For no unevenness the angles are 0 or 180 degrees; for small unevenness an angle is proportional to the root of the quartet's ln v, and this turns into the square-root triangle of S-0007/ideas8 (by hand, leading order). [S] 20,000 random tables with good faces: K and the angle law never disagree ([angles.py](scripts/angles.py)).

*The table:* contact 1 at infinity, corner 2: angles 36.84, 36.92 and 79.42 degrees. The two small ones add up to 73.76, so 5.66 degrees are missing. Seen from other corners the gap is up to 41 degrees. Contacts 3 and 5 are too far apart: lowering d_35 alone by 0.023 repairs it, the smallest repair; any other single resistance must move by at least 0.056.

**The simple example for a figure (critic 2):** a ring of five resistors 0.3, 0.3, 30, 30, 0.3 with contacts at the corners. All five quartets have v >= 1.036. The clearest view: contact 3 at infinity, corner 5. The three angles are 77.92, 154.61 and 154.61 degrees. Together 387.13, but around a corner there is room for 360 only. So 27.13 degrees are too many. Another view: contact 1 at infinity, corner 2: 37.03 + 37.03 = 74.06 is less than 77.92, so the two small faces do not reach round the large one ([ring_angles.py](scripts/ring_angles.py)). Size of the gain: quartets say "some spot is below 1.036", K says "below 0.951" (critic 2).

**So K knows how quartets fit together.** A quartet gives a size (its angle), never the side on which a contact stands in space. Three quartets together test it. Near the even sheet one can say it so: quartets test the average only on five fixed patterns f, K also on their sums. It is the difference between knowing the diagonal of a matrix and knowing the whole matrix.

- **One formula for any number of contacts** (digger; checked by hand by the coordinator and by me). Pick two contacts a, b. For all others put C_kl = (L_ak L_bl + L_bk L_al - L_ab L_kl) / (2 sqrt(L_ak L_bk L_al L_bl)). **K holds exactly if C has no negative eigenvalue.** The entries are the cosines of the angles at one corner; contact resistances cancel. Why: r_kb^2 + r_lb^2 - r_kl^2 over 2 r_kb r_lb, with a at infinity, is just C_kl. It is ordinary linear algebra (Schur, Schoenberg). [S] 3077 round sheets with a core, 4 to 8 contacts: never a disagreement with the eigenvalue test ([angle_gain.py](scripts/angle_gain.py)).
- For five contacts beyond the quartets K adds exactly one sign: det L > 0 when the quartet laws are strict [P: a principal 4 x 4 part with one positive and three negative eigenvalues leaves one or two positive ones for L, and the sign of the determinant decides].
- *Link to the subject:* a pairing triangle, then a triangle of angles. The border Q = 0 appears again, one floor higher.
- *For a lab:* see [angles_page.md](angles_page.md); the gain is small. Five contacts give a test that quartets cannot give: do three measured angles close? If all quartets look good but the angles do not close, no flat sheet without holes and with conductance >= 1 has this table. Error bars matter: angles near 0 or 180 degrees are badly fixed.

## Limits

Sheets without holes, no magnetic field, point contacts. R was tested on round sheets only. The climbs are short. I did not search the literature for R.
