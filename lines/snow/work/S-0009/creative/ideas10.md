# Guess Q is false

25 December 2026, creative researcher. Marks: **[P]** by hand, not attacked; **[S]** seen in numbers; **[G]** guessed.

Q said: 1/v <= mean of 1/sigma, with the weight w of the quartet (w = |f|^2 y^2 in the half plane, f = 1/product of (z - x_i)). In words: a small poor spot can lower v only by its known share. **This is wrong. The error has no bound.**

## 1. The counterexample [P, S]

A square with the contacts 1, 2, 3, 4 at the corners. It is cut by two thin poor lines, one at distance s from the left side, one at distance s from the top. The four plates between them conduct almost perfectly. A unit length of a line has the resistance rho.

- *v by hand:* four plates, one contact on each, joined in a ring by the four pieces of line. The links are rho/(1-s), rho/(1-s), rho/s, rho/s. So R_a = R_b = [rho/(1-s)][rho/s] / [2 rho/(1-s) + 2 rho/s] = rho/2. **1/v = pi rho/(2 ln 2) = 2.266 rho, for every s.**
- *The mean:* rho times the integral of w along the two lines. For s -> 0 they lie at the rim, where w falls to 0 like the square of the distance. So the mean goes to 0.

| s | 1/v | mean of 1/sigma | v x mean (Q wants >= 1) |
| --- | --- | --- | --- |
| 1/2 | 2.266 | 3.417 | 1.508 |
| 1/4 | 2.266 | 2.226 | 0.982 |
| 1/8 | 2.266 | 0.869 | 0.383 |
| 1/16 | 2.266 | 0.261 | 0.115 |
| 1/32 | 2.265 | 0.068 | 0.030 |

(Finest mesh, 256 x 256, rho = 1, plates 10,000: [q_plates.py](scripts/q_plates.py). The mean still moves with the mesh: s = 1/4 gives v x mean 0.951, 0.972, 0.982, so there it is a close call, near 0.99 in the limit. At s = 1/32 the mean still moves with the mesh, 0.047, 0.060, 0.068; v does not.) The bound v >= m of S-0006 is of course kept: the lines themselves conduct very badly.

**What it means.** To first order a poor spot at the rim does nothing. But good plates carry the potential of a contact along the rim, and then a line near the rim lies between two contacts with its full length. The first-order weight cannot know this, since it is made for the even sheet.

## 2. The second order settles it already [S for all patterns, on grids]

ln v = <h> + H(h) + ..., h = ln sigma. Q needs H >= -1/2 Var(h) for every pattern. I computed H for all patterns at once ([q_second_order.py](scripts/q_second_order.py), [q_broken.py](scripts/q_broken.py)). Smallest H/Var for fixed blocks on finer and finer meshes:

| Contacts | 4 x 4 blocks | 8 x 8 | 16 x 16 |
| --- | --- | --- | --- |
| corners | -0.29 | **-0.64** | **-1.13** |
| middles of the sides | -0.39 | **-0.70** | **-1.21** |
| two close | -0.41 | **-0.69** | **-1.25** |

The finer the pattern at the rim, the worse. There seems to be no lower bound at all. The reason, by hand: in a rim layer of thickness e the first-order weight is of size e^3, but the second-order coupling to an inner spot is only of size e.
- The full v agrees, so this is not an effect of the series: 8 x 8 pattern, corners, ln sigma up to 1: v x mean = 1 - 0.0072 on meshes 32, 64 and 128.
- A descent with |ln sigma| <= 3 reaches 0.659 (8 x 8) and 0.36 (16 x 16), stable on finer meshes ([q_worst.py](scripts/q_worst.py)). It drew the plates and lines of section 1 by itself.

*How it fits the blind rebuild of S-0006* (ratio at most 0.99 for f in [0,1]): that is about patterns of one sign, where v stays between m and M. The failure here needs both signs.

## 3. Your list of enemies

| Enemy | Result |
| --- | --- |
| Laminate of two conductances | does not break Q by itself: root of (mean x harmonic mean) is above the harmonic mean. In fine layers of any direction the local second-order term is 0 [P, leading order] |
| Two contacts very close | second order fails as for the others, no worse |
| Thin poor lines across | **the killer**, if they run near the rim between good plates |
| Poor spot on the rim close to a contact | not tested alone |

**Why my own tests missed it.** 419 ring sheets cannot vary along the rim. 2200 random squares hardly ever make long thin lines. The 19 climbs started random and were short, and used at most 6 x 6 blocks. On 4 x 4 blocks the second order still obeys Q; on 8 x 8 it does not; 6 x 6 I did not test. Lesson: settle the second order for all patterns first, then test at random. You asked for this order, and it was right.

## 4. What is left

- **No proof through a trial current is possible**, since the statement is false. A stronger linear form (X R_a + Y R_b <= its first-order value) is false too, already at second order.
- **The first order stays right:** v = 1 + weighted mean, for small unevenness. But "small" must be small against the distance from the rim. For a lab: a poor line close to the rim is almost invisible to first order and may still ruin v. That is a warning about the usual sensitivity maps [G: I have not looked whether it is known].
- **Guess R** (all |f|^2 means of 1/sigma at most 1 give K) is not hit: a poor line that reaches the rim makes some of these means large, since patterns f that sit at the rim see it. But the tests of R were on round sheets, which have exactly the blindness that hid the failure of Q. **I would not build on R before it is tested on sheets that vary along the rim.** Its second order can be settled in the same way.
- **m <= v cannot be sharpened by a mean of 1/sigma with any fixed, bounded weight that falls to 0 at the rim [P]:** in section 1 every such mean goes to 0, while 1/v stays.

My advice: close Q here. The better road is the page about the three angles.
