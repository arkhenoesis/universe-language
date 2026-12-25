# Attack on Conjecture K, S-0009

25 December 2026. Critic 1. Written by: anthropic/claude-opus-5-6. Numbers: [attackK.py](attackK.py), [attackK.out](attackK.out) (no grid).
The creative researcher's draft was not opened before part 1 was finished.

## Part 1. Can a direction break it? Not one that I tried

Notation: a = weights on the contacts, A(z) = sum a/(z - x), P = exp(-2 pi G), G the rim response. The even sheet is blind to a when sum a = sum a x = sum a x^2 = 0.

**1a. Second order for small inner spots, by hand.** Take any finite number of small better spots at inner places z_k, of any shape, also needles.
- First order is minus a positive number times |A(z_k)|^2 for each spot. (s-u)^2 = ((s-z) + (z-z*) + (z*-u))^2 with z* the mirror point; all other terms die.
- So the first order vanishes only if A(z_k) = 0 at every spot. Then also
  - the first-order change applied to a is zero at every contact, so there is **no** mixing term with the other directions;
  - the effect of one spot on another vanishes, because it has a factor A(z_k);
  - the direction of a needle drops out, as at first order.
- What stays is minus a positive number times |A'(z_k)|^2, from two sources with the same sign: the square of the first order, and the spot's own answer to the next wave.
- For a round spot in the middle, radius r, m = (s-1)/(s+1): **P_3 = -(m + 2 m^2) r^4.** Exact ring series agrees (s >= 1: always negative).
- So the second order is negative for s >= 1. No break here. For slightly poor spots (-1/2 < m < 0) it is positive.

*Limits:* fixed contacts, spots small against their distance from the rim, first order exactly zero. Computed: the round middle spot in full. For two spots only the square term was computed; that the other terms vanish is by hand.

**1b. One rim spot, all orders.** Half disc or half rings around a rim point, any conductances, contacts outside it. With t = 1/distance, P = (t-s)^2 exp(sum E_k (ts)^k). In powers of t this is two separate three-term chains, and K holds exactly when every pivot is <= 0:
d_1 = -2, d_4 = -2 c_3, d_n = -2 c_(n-1) - c_(n-2)^2/d_(n-2), where sum c_n x^n = exp(sum E_k x^k).
- 400 random cases with 1 to 4 half rings, then 500 climbing steps, to step 30: no break. The least margin |d_n|/(2 c_(n-1)) is 0.517.
- That least value is simply full contrast, where by hand c_n = n+1, d_n = -(n+1), margin (n+1)/(2n) > 1/2. The metal half disc is the worst case found, and it is safe.
- A poor half disc (0.8) breaks at once.
- **My own error, kept on record:** a first version in ordinary numbers "broke" K in 484 of 3000 cases. It was rounding (q - 1 below 1e-16). With 250 digits nothing breaks. Do not trust double precision for this test.

**1c. A jump that ends at the rim.** 1 on the left, s on the right, 4 to 8 contacts crowded at the jump down to 1e-12, s - 1 from 1e-8 to 1e6, 60 digits: 1500 cases, no wrong sign. This is a sign test of the determinant, weaker than counting eigenvalues.

**Not tried:** two rim spots that act on each other, rim needles with a slant, contacts inside a spot.

**Verdict of part 1:** K stands. 1a is an argument, 1b and 1c are tests along exact families.

## Parts 2 and 3

Done as the attack on the written proof: [critique_proof.md](critique_proof.md).
- *Algebra of the flow:* right, for all weights with sum 0. The ends x = z carry no weight, since P(x,z) ~ |x-z|^(2/sigma) and the cut terms are integrable. The pointwise identity at null weights was also computed (attackK.out, 5).
- *Where sigma >= 1 is needed:* on every circle of the growth, only at the smallest scales, through sin(pi/sigma) > 0. For sigma < 1 the least value is minus infinity.
- *Simpler proof:* none found. Any replacement must use k < 1 at small scales, because the rest of the proof is also true for sigma < 1.
