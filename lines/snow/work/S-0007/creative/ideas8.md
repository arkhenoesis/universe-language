# The missing law for five contacts, and what is behind it, S-0007

25 December 2026. Start: [ideas7.md](ideas7.md), idea 3, and [theorem.md](../../S-0006/theorem.md). Programs with fixed seeds in `scripts/`. Marks: **[P]** proved here (nobody has attacked it), **[S]** seen in numbers, **[G]** guessed.

d is the resistance between two rim contacts, v the van der Pauw value of a quartet. "Better" means conductance above 1, the even sheet has 1.

## In short

- **[P]** Near the even sheet the exact law for five contacts is a square-root law. It is again a triangle, the zip's border Q = 0, one floor higher.
- **[P]** For any number of contacts the exact law near the even sheet is a list of moments of a cloud of points in the hyperbolic plane.
- **[S]** For strong unevenness one law seems to hold for all numbers of contacts: **the matrix exp(pi d) with zero diagonal has exactly one positive eigenvalue.** For four contacts this is the bound of S-0006. I have a proof plan with one hard step that is not written out.
- So the twin with curvature is more than a likeness, if this law is true: the rim of a better sheet sits on the edge of a hyperbolic space of curvature -1 with many dimensions.

## 1. The exact law near the even sheet [P]

Put the contacts at x_1 < x_2 < ... on the edge of the upper half plane. A weak better spot at z changes d_ij by minus a positive number times p_i p_j (x_i - x_j)^2, where p_i = Im z / |z - x_i|^2.

**What counts.** Two kinds of change say nothing: the contact's own resistance, and moving the contacts. A combination sum of C_ij d_ij that is blind to both must have rows that sum to zero, and sum over j of C_ij/(x_i - x_j) = 0 for each i. Then C, seen as a function of two points s and t, vanishes twice at s = t. So it is (s - t)^2 R(s, t) divided by a known product, with R symmetric and of degree n - 4 in each variable. At s = z and t = its mirror point, (s - t)^2 is -4 (Im z)^2. So every blind combination reads
(positive weight at z) x R(z, mirror of z).
The same argument shows why the direction of a needle does not matter: the part that knows the direction is exactly the part that vanishes.

**Four contacts.** R is a number. One law: v >= 1.

**Five contacts.** R is a symmetric 2 x 2 matrix. All better sheets together give the matrix S = sum of weights x [[1, Re z], [Re z, |z|^2]]. As z runs over the half plane, this is **every** positive 2 x 2 matrix up to scale. So the exact law is: S is positive, det S >= 0. The border det S = 0 belongs to spots at the rim. Every table strictly inside is also given by **one single weak spot**, at exactly one place.

**In measured numbers.** For the quartet without contact k put
s_k = d(ln v_k) x H_k / (product of the four sides of that quartet),
where X = |ab||cd| / (|ac||bd|), Y = 1 - X, and H = -(X ln X + Y ln Y). Then s_k = m |z - x_k|^2 with one m for all five. Hence:
- all s_k >= 0 (the five quartets), **and**
- **sqrt(s_i)|x_j - x_k|, sqrt(s_j)|x_i - x_k|, sqrt(s_k)|x_i - x_j| can form a triangle.** One triple is enough, the others follow. This is the missing law. It is sharp.
- Three quartets give the place z of the single spot that explains everything.
Checked on about 20,000 random cases: same m to 5e-9, no triangle broken, z found again to 1e-5.

**Six contacts.** Write a spot as the three numbers (1, x, q), x = Re z, q = |z|^2 >= x^2. The table gives the six second moments of a cloud of such points. By the S-lemma for quadratic forms the exact law is: the 3 x 3 moment matrix of (1, x, q) is positive, and the mean of q is at least the mean of x^2. A positive S alone is not enough: S = diag(1, 3, 1) is positive, but the test (|z|^2 - 1)^2 gives -4.

**n contacts.** The table gives the moments of degree n - 4 of a positive cloud in the hyperbolic plane: degree 0, 1, 2, ... The laws get harder with each contact, because more forms must be tested. No finite list for all n.

**Limit.** "Near" means first order: conductance 1 + small.

## 2. Strong unevenness: one law for all n

**Conjecture K.** If the conductance is at least 1 everywhere, then for any contacts on the rim the matrix L_ij = exp(pi d_ij), L_ii = 0, has exactly one positive eigenvalue.
- n = 4: this **is** v >= 1. The determinant is minus the Heron product of the three pairing weights. [P]
- Near the even sheet K says "S is positive". So for n = 5 it is exact there, for n >= 6 true but not complete. [P]
- A tree obeys it too: that is a known theorem of Monod, seen in a search extract.

**Numbers [S].**
| Test | Result |
| --- | --- |
| Exact sheet, left 1 and right s, with s = 1.05, 2, 10, 1000; 4, 5, 6, 9 contacts; 60 digits | 640 of 640 have exactly one |
| 720 random strong sheets, contrast 2, 30, 10,000; 4 to 8 contacts | none broke it beyond the error of the grid |
| A second method (growing a round sheet ring by ring), 3 random sheets, 8 and 16 contacts | holds; with too few waves even the even sheet fails, so only the finer run counts |
| Metal strip on the rim, exact: L = tanh^2(a - b) | holds [P], since 1 - tanh^2 is a positive kernel |
| Worse sheets | fail at once, as they must |

**Not complete for strong unevenness.** Whether every five-contact table that obeys K comes from a better sheet is open.

**Proof plan.** Use the potential u of a source in the middle, with the whole rim at one level, and its stream function w. As in S-0006 the conductance becomes 1 outwards and T = sigma^2 around. Grow the sheet outwards. The rim response G obeys, for x not equal to y,
dG(x,y)/du = - integral of T(z) G_z(x,z) G_z(z,y) dz.
Put P = exp(-2 pi G). K says: sum a_x a_y P(x,y) <= 0 whenever sum a = 0. Then P(x,y) = |X_x - X_y|^2 for points X in a space with many dimensions. Suppose the law is just about to break, for some weights a. Then the sum of a X is zero, and the rate of change of a.P.a is
**- (positive constant) x integral of T(z) |sum over x of a_x (e.r) r/|r|^2|^2 dz**, r = X_x - X_z, e = direction of the rim curve at z.
It is never positive, at every z. So the law cannot break. [the algebra: P]
**The hard step, not written out.** This argument does not use T >= 1, so by itself it proves too much. T >= 1 enters at very small distances: there P behaves like |x - y|^(2/sigma), and this obeys the law only if the power is at most 2. One must show that for T > 1 a first break happens at a finite scale (a Garding type estimate with a power that changes from place to place). Then T >= 1 follows as a limit. I believe this is technical, but a critic should start exactly here.

**Worse sheets.** The mirror law is not "the same with the signs turned". For 1/2 <= sigma <= 1 I expect exactly two negative eigenvalues [G; seen in the exact sheet for s = 0.95 and 0.6]. Below 1/2 it fails (seen for s = 0.3), again because of the power 2/sigma.

**Use.** K proves bad spots from all contacts together. The gain is small: 0.54 instead of 0.56 for a large disc, nothing for small ones. K is worth its mathematics, not its practice.

## 3. Map or likeness?

- **Real, if K is true:** the contacts are points on the edge of real hyperbolic space, of curvature exactly -1 but many dimensions, and exp(pi d/2) are Penner's lengths there. An even sheet uses only a flat circle, that is, the hyperbolic plane. A better sheet needs more dimensions.
- **Not shown:** a surface of curvature <= -1 made from the sheet itself. For such spaces only the quartet law holds in general, and six points are known that pass it and do not fit (arXiv:math/0605418). K is stronger than that. I found no Liouville type equation that does it.
- **Translation asked for:** the condition "a cross ratio comes from the edge of a real hyperbolic space" is studied (Monod and Py; arXiv:2607.14873, seen in an extract). K is this condition for sheets.

## 4. The question of this line

Three pairings at balance describe four points on a circle. Then:
- **Five quartets of five points:** at balance everywhere, they put five points on a circle; the matrix L has rank 3. Just off balance, their five excesses are again held by a balance of three square roots.
- **Fifteen pairings of six points:** give each the sign of its number of crossings. At balance the fifteen signed products of exp(pi d/2) add to **zero** [P]: the signed table has rank 2, so its Pfaffian vanishes (checked, -4e-16 against 12.7 without signs). It follows from the quartets and says nothing new.
So "Q = 0" is the first member of a family: one triangle, then a triangle of roots, then moments. **The third sign works here:** two terms could only be equal; three can balance in a whole region, and the border of that region is the round cone.

**Gate.** K passes: proof or counterexample, unknown to us, days. We found no such law in one search. Ingerman and Morrow describe rim kernels of flat sheets by signs of determinants; the digger should compare.
**Strongest reason against.** Outside geometry few will care, and the small-scale step may hide a real obstacle.
**If no.** A sheet with K broken and all quartets fine would show that four contacts know the truth and more contacts do not, which would be stranger than K.

## 5. By-product without sheets: a zero of two hides nothing, a zero of three hides a hand

**Statement [P].** Waves on n paths add to zero at a dark exit. Their strengths are known.
- n = 2: nothing is hidden. The two are equal and opposite.
- n = 3: exactly one bit is hidden, left- or right-handed triangle (if it is not flat).
- n >= 4: a continuous family is hidden, in general n - 3 numbers.

**How to read the bit.** Weaken one path by e: the light at the exit is e^2 |a|^2. Turn one path by t: t^2 |a|^2. No single push shows the hand, neither do two pushes of the same kind. Weaken one path **and** turn another: an extra term **4 x signed area x e t** appears. It is the same for all three neighbouring pairs, up to the direction of going round, and changes sign for the mirror triangle (checked).
So the hidden thing is invisible to each single push and visible only to a pair of unlike pushes.

**Why it belongs here.** It is the loud zero with the smallest secret, and the secret needs a third sign: two waves have no area.
**In nature.** The same triangle area measures the difference between matter and antimatter in the mixing of quarks: three terms that add to zero, sizes measured, one hand left. There the decay strengths alone also give the area only up to its sign.
**Rival.** Ordinary wave optics says it all, and the area is Jarlskog's number. New could only be the counting rule "which pushes read which secret" for n >= 4 and for zeros of other kinds, for instance balanced chemical cycles.
**Test on paper.** For n = 4: how many pairs of unlike pushes read the whole family? My guess is n - 3 plus one for the hand [G].
**Against.** Easy, and perhaps in a textbook; one search found the triangle in particle physics but no reading at a dark exit.
**If no.** If one kind of push could read the hand, my algebra is wrong, and that is checked in a minute.

## Recommendation

1. Critic: attack the small-scale step of K. Digger: Ingerman and Morrow; Monod and Py; arXiv:2607.14873.
2. If K stands, theorem.md becomes its case n = 4, with one proof for all.
3. Then leave the sheets. Idea 5 with n >= 4 is a small and clean next question.
