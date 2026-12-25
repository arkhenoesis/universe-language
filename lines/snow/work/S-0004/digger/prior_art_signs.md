# Which groups of signs are possible (item F)

25 December 2026. For idea 2 of `../../S-0003/creative/ideas3.md`. Marks: [full], [part], [abstract], [search extract], [second-hand], [memory].

**Statement asked about.** Values are 0 or (kind, positive real size). Equal kinds add. Sum and product group freely, the product spreads over the sum, everything can be cancelled, sizes multiply, one kind changes nothing. Then the kinds form a group. If a sum is never larger than its parts, or if finitely many values span everything, this group is one of exactly three: two signs, a circle, a three-sphere.

## Verdict

**True, and a direct corollary of old theorems. The sentence about sign groups I found nowhere.** What is ours is the wording and the short bridge, not the mathematics. It should be called a corollary.

## The bridge (short, mine; to be attacked)

1. Free order of the sum follows from the two spreading laws and cancelling. The values and their opposites form a ring.
2. The values (1, r) are a copy of the positive numbers. (1, r)(k, s) = (k, rs) = (k, s)(1, r), so they commute with everything. With opposites they give the real numbers. The world is a real algebra A with 1.
3. Sizes multiply, so a product of non-zero values is never 0.
4. The kinds are the non-zero values divided by the positive numbers: A* / R>0. This is a group as soon as every non-zero value has an inverse, which the theorems below deliver.
5. **Way 1, sum never larger than its parts.** The size is then a norm with |xy| = |x||y| exactly. Urbanik and Wright, or Arens, give R, C, H.
6. **Way 2, finitely many values span.** Frobenius gives R, C, H. No rule for the size of a sum is needed.
7. The three groups: R*/R>0 = {+1, -1}; C*/R>0 = circle; H*/R>0 = three-sphere.

## The theorems, as printed

Source for most: Yahaghi, arXiv:2401.00985 [part]; checked against arXiv:2612.06523 [part], Baez math/0105155 and arXiv:1101.5690 [part]. **The originals of 1877, 1916, 1938 and 1960 were not served to me; I did not read them.**

| Theorem | Gives | Commuting product? | Complete? | Unit? | Free grouping of the product? |
| --- | --- | --- | --- | --- | --- |
| Frobenius 1877: finite-dimensional real division algebras | R, C, H | not needed | not needed (finite span instead) | follows | **needed** |
| the same for algebraic algebras without zero divisors | R, C, H | not needed | not needed | follows | **needed** |
| Ostrowski 1916: a field complete under a size that is not of the "ultra" kind [second-hand: Wikipedia, which cites Cassels, Local Fields, p. 33] | R, C | **built in** (field) | **needed** in this form | built in | built in |
| Mazur 1938, Gelfand: normed real division algebras (complex case: only C) | R, C, H | not needed | not needed in Yahaghi's form; textbooks say "Banach" | built in | **needed** |
| Arens 1947: real algebra with a norm that nearly multiplies | R, C, H | not needed | not needed | see source | **needed** |
| Urbanik and Wright 1960, Theorem 1: real algebra **with unit** and |xy| = |x||y| | R, C, H, O | not needed | not needed | **needed**; without it there are infinite examples | not needed |
| Hurwitz 1898: finite-dimensional, unit, size from an inner product | R, C, H, O | not needed | finite | **needed** | not needed |
| Pontryagin: connected, locally compact division rings [search extract] | R, C, H | not needed | locally compact | built in | **needed** |

- **Best single citation for Way 1: Urbanik and Wright, Proc. Amer. Math. Soc. 11, 861 (1960).** Free grouping removes O. The unit must be named as an assumption; our text has it ("one kind changes nothing").
- Mazur published without proof [Wikipedia]. Arens: Bull. Amer. Math. Soc. 53, 623 (1947) [from the reference list of 2401.00985].

## Where the assumptions bite

- **No rule for sums, no finite span: many more sign groups.** Example: quotients of polynomials with complex coefficients. ideas3.md says so already.
- **No free grouping of the product:** the seven-sphere of the octonions joins. It is not a group.
- **Way 2 allows strange sizes** on C (the size of a direction may jump wildly). The group of kinds stays the circle. So say "the group is the circle", not "the size is the usual one".
- **"Exactly three" also comes from shape alone.** The only spheres that are continuous groups have dimension 0, 1 and 3 [search extracts: Samelson; Curtis and Dugundji 1969; Santa-Maria Megia, "Which spheres admit a topological group structure?"]. If idea 3 of ideas3.md (kinds always form a sphere) holds, this is a **second, independent way** to the same three, with the product needed only on the kinds.

## Who has said it in this language?

- **Hyperfields.** Signs as "numbers divided by positive numbers" is standard: the sign hyperfield is R/R>0, the phase hyperfield C/R>0 (Viro, arXiv:1006.3034 [search extract]; Anderson and Davis, arXiv:1710.00016 [part]). Bowler and Su, arXiv:2003.03751 [part], even put the sizes back: signs and sizes give the real, phase and sizes the complex case. They classify another class ("stringent"). I found no list "two signs, circle, three-sphere" and no entry for H/R>0. **This is the closest language; an expert will call our sentence obvious there.**
- **Multisign algebra**, arXiv:2512.05421 [search extract here; see also our S-0001 report]: s signs in a circle, any s >= 2, by giving up free grouping of the sum. It is the complement of our statement: keep s = 3 signs and lose free grouping, or keep free grouping and get the whole circle.
- **Polysign numbers** (Golden): two signs give R, three give C, claimed without a theorem. There three signs are generators, not all the kinds. That fits: three signs with free grouping **generate** the circle's world.
- **Polar form** of C and H is in every textbook. No text found that turns it round and asks which groups can occur.

## The small gem 1 + w + w^2 = 0

Known: w^3 = 1, w not 1, no zero divisors, so (w - 1)(1 + w + w^2) = 0 and the sum is 0 [memory, textbook]. New is at most the reading "three signs must cancel together and never in pairs".

## Amplitudes: who puts in what

| Work | Put in | Comes out |
| --- | --- | --- |
| Goyal, Knuth, Skilling, arXiv:0907.0909 [part] | each sequence is a **pair** of real numbers; continuity; the sum and product laws; probability depends on both parts | five products: complex, two variants (mu = 0 and mu = +1), two that do not commute; the link to probability leaves complex |
| Caticha, quant-ph/9804012 [part]; Tikochinsky [second-hand] | a **complex number** from the start | the sum and product rules |
| Baez, arXiv:1101.5690 [part] | nothing derived; groups and their representations | R, C and H all belong to one structure |
| ours | sizes that multiply and obey the triangle rule; more than two kinds; order of products does not matter | complex |

- Quaternions cannot appear in Goyal et al.: a pair is too small. The paper says of quaternion versions only that they are "ad hoc".
- So the gain is small but real: **"pair" is replaced by "a third kind exists".** The cost is the triangle rule for sizes and "order does not matter". An amplitude's size is not directly seen in experiments, so the triangle rule must be justified, not assumed as obvious.

## Our claims

- clm-exavkdwc: undoing an unread record of three answers takes at least 3 results over C, 4 over R, H, O. "As many values as contents" leaves only C. **Nearest in spirit:** also three against two. But it starts from Jordan worlds, not from signs.
- clm-72hrdc45, clm-dj6ktwey: lead to Jordan worlds (balls, real, complex, quaternion, 3x3 octonion). They do not pick the number system. Their list has the same root: Hurwitz.
- clm-kmm94wtp: a silent step (a phase) removes real numbers. This is close to "more than two kinds removes R". Cite it.
- No claim states a list of sign groups.

## What is left that nobody says (as far as found)

1. The sentence itself: "with free grouping there are exactly three possible groups of signs". A corollary; fine as a clear statement, not as a new theorem.
2. The trade: a third multiplicable sign forces either the whole circle or the loss of free grouping of the sum.
3. "Pair" replaced by "third kind" in the amplitude argument.
4. Two independent ways to the number three (by size, and by shape), if idea 3 holds.

Limits: one or two searches per question; most originals not read.
