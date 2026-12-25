# Ideas of the creative researcher, S-0003

25 December 2026. Start: Theorem A of S-0002 (single kinds, equal kinds add, free grouping, all can be cancelled, finitely many kinds: exactly two). Programs with fixed seeds and their output are in `scripts/`. Proofs are sketches; nobody has attacked them yet. Best first.

## 1. A third sign without a continuum looks like infinite curvature

**Question.** What lies between ordinary arrows and the pleccative rule?

**Statement.** Take a space with a base point 0. A state is a point: its kind is the direction seen from 0, its size is the distance. Define a + b as **twice the midpoint of a and b**. Equal kinds add, opposite points cancel, order does not matter.
- Curvature zero: this is the sum of arrows. Grouping is free.
- Curvature -t^2 with t to infinity, directions fixed: two different directions cancel and the larger keeps the difference. **This is exactly the zip's sum of two values.**
- In between, grouping fails a little. In the example below the gap grows like t^2 at first and ends at the zip's value.
- For a whole crowd, take the **mean** (the point with the least sum of squared distances) instead of repeated sums. It goes to Q(v)/N for N members, the zip's readout.
- **Repeated sums do not go to the zip's rule.** See "a trap" below.
- At any finite curvature a finite list of three or more directions is never closed: two neighbours always make a new direction between them. So only two directions, or infinite curvature, can do without the continuum.

**Proof sketch.** For sizes r >= s and angle theta, the larger direction wins and |a + b| = r - s - (2/t) ln sin(theta/2) + something that dies out. For the crowd: far out, triangles look like tripods, and the mean moves along with the distances.
**Weakest step:** the crowd mean. The convergence is argued, not proved in detail.

**A trap, found by trying to break my own first version.** After a sum the direction is off by a tiny turn, about e^(-t r). Later doubling carries that tiny turn far out, where it counts. So ((a1 + b0.6) + a1) + a2 should be 3.4 in the zip, but it goes to 2.6 (2.707, 2.637, 2.611, 2.604 for t = 10, 30, 100, 300). Without b it is 3.4. So a strongly curved world **remembers** a cancelled partner where the zip forgets it. The rule of the zip needs one more step: rounding the direction after each sum.

**Checked** (sizes 1, 0.6, 0.8 at 120 degrees; 700 digits). Zip: |a + b| = 0.4, grouping gap 0.5 of the total.
| t | 0 | 0.1 | 1 | 10 | 100 | 300 |
| --- | --- | --- | --- | --- | --- | --- |
| size of a + b | 0.872 | 0.871 | 0.785 | 0.430 | 0.403 | 0.401 |
| gap / total | 0 | 0.0009 | 0.075 | 0.481 | 0.499 | 0.4996 |

Crowd means. Crowd (1, 0.6, 0.2) in three directions: 0.0706, 0.0679, 0.0671 for t = 50, 150, 500, against the zip's 0.0667. The distance is 0.1918/t, as the formula for two values predicts: (2/3)(-2 ln sin 60 degrees) = 0.1918. A second crowd gives 0.2000 against 0.2000, a balanced one 0.0009 against 0 (both t = 150). (`nested_limit.py` has a coarser search and gives 0.0700 for the first crowd; `crowd_mean.py` is the better one.)

**In nature.** Velocities in relativity live in such a space (curvature -1/c^2, size = rapidity). The midpoint is the common rest frame of two equal masses. So for very fast pairs this frame moves with half the pleccative rest, plus -ln sin(theta/2). For proton against lead at the LHC, half the rest is 0.5 ln(208/82) = 0.465, the shift the experiments quote. That case is head-on, so it has only two signs.

**Where the hidden crowd lives.** Keep energy and momentum, and grouping is free again. Keep only the velocity, and it is not. A balanced crowd of motions has velocity zero but **more mass**. That is the zip's loud zero. The push that reveals it is an ordinary push: the crowd is harder to move.

**Rival.** Everything here is relativity and hyperbolic geometry. The sum is known as Ungar's "coaddition", and "a + b is twice the midpoint" is a known identity there. That strongly curved spaces look like trees is known too.
**Against.** No new physics. The factor 2 is a choice. The limit to the zip's rule may stand in the literature on means in trees; two searches did not show it.
**Test.** A crowd whose mean does not go to Q(v)/N, above all one close to balance.
**If no.** The rule of the zip would not be a limit of smooth worlds at all, only a picture of two values.

## 2. A third sign that can also be multiplied is the complex number

**Question.** The zip also multiplies signs in a circle. What remains if this product and free grouping are both kept?

**Statement.** Assume, with real sizes:
1. each state is nothing or one kind with a size r > 0, and equal kinds add;
2. grouping is free for the sum and for the product; everything can be cancelled;
3. the product spreads over the sum from both sides; sizes multiply; kinds multiply to kinds; one kind changes nothing;
4. a sum is never larger than the sizes added;
5. the order of a product does not matter;
6. there are at least three kinds.

Then the world is the **complex numbers**, and the kinds are the full circle. Without 6 the real numbers join. Without 5 the quaternions join. Nothing else.

**A small gem inside.** Let w be a third sign with w*w*w = 1. Put s = 1 + w + w*w. Then w*s = s. If s were something, its kind k would obey w*k = k, so w = 1. So **s is nothing**: the three signs cancel *together*. This is derived, not assumed. And cancelling in pairs is impossible: 1 + w = 0 would give w = -1, which is no third root of 1. So the zip's sum and the zip's product cannot live together with free grouping.

**Proof sketch.** Free order of the sum follows from 3. The world is then a real algebra whose sizes multiply (4 makes the size a norm). Such algebras are only R, C and H if grouping of products is free (Mazur; Urbanik and Wright 1960; quoted from later sources).
**Weakest step.** Those theorems, not read in the original. Assumption 4 is needed: quotients of polynomials with complex coefficients, with a strange size, escape without it.

**Link to our claims.** clm-exavkdwc: to undo an unread record with three answers, a message needs three values with complex numbers and four with real ones. The reason is this sum: 1 + w + w^2 = 0 needs three signs. With two signs and three messages, at least 1/3 is left over (grid search), with four messages nothing.
clm-pc9thp59: a measured photon in three paths fills 8 dimensions. That fits complex numbers.

**Rival.** Goyal, Knuth and Skilling (arXiv:0907.0909) derive complex amplitudes from the same rules for "one after the other" and "either way". They **put in** that an amplitude is a pair of real numbers. Here the pair would come out of "more than two kinds" and "order of a product does not matter". That is the only possible gain.
**Against.** The classification does all the work. And why should nature's amplitudes have more than two kinds?
**Test.** On paper: a world that obeys 1 to 6 and is not C. In nature: Peres's test with three paths. The three pairwise contrasts a, b, c obey a^2 + b^2 + c^2 - 2abc = 1 exactly if the kinds lie on one circle. Published photon tests so far report no deviation (arXiv:2405.00380 says so); what they really test is disputed (arXiv:1604.04950).
**If no.** A second operation does not tighten the choice, and the product of signs is only decoration.

## 3. The kinds always form a sphere, and only a continuum of kinds lets order matter

**Question.** If there are infinitely many kinds, what shape do they have?

**Statement.** Let states form a locally compact group in which every state except nothing lies on exactly one continuous ray r -> (k, r), r > 0, and equal kinds add. Then the kinds form a sphere of some dimension: two points, a circle, an ordinary sphere, and so on. Two signs are the sphere of a line. There is **never a separate third sign**.
Extra: with two kinds the order of joining can never matter. From a circle of kinds on it can (stretch-and-shift moves of a line; shifts in place and momentum with their phase). If order does not matter, the states are plain arrows.

**Proof sketch.** Rays forbid compact subgroups except the trivial one. So the group is a Lie group (Gleason, Yamabe) without holes. Every state has one logarithm, so states match arrows one to one (Dixmier, Saito), and directions form a sphere.
**Weakest step.** "No compact subgroup", and the use of Dixmier-Saito, which speaks about solvable groups; the other groups must be excluded by hand.

**Which assumption does each real system give up?**
| System | Kinds | Gives up |
| --- | --- | --- |
| electric charge | 2 | nothing |
| arrows, forces, waves with a phase | sphere or circle | finitely many kinds |
| fast velocities | sphere | free grouping, slightly |
| colour of quarks | 3 that cancel together | one single kind per rest |
| defects in biaxial liquid crystals | 3 classes | equal kinds add (they cancel) |
| turns of a body | directions of the axis | sizes that grow without end |
| votes with one counter | any number | free grouping, fully |
| light mixed to white | hues: a circle | finitely many kinds |

**The nicest case: colour vision.** Three lights cancel to white. By the theorem that must bring a whole circle of hues, purple included. An eye with four receptors must have a **sphere** of hues. Free grouping is Grassmann's law of colour mixing. It is measured, and it fails at low light.
**Data.** Colour matches of single observers (Stiles and Burch) are said to be at cvrl.org; not opened, and see the end for reachability.
**Rival.** Plain linear algebra with three receptors says all this. The theorem adds only why nothing lies between two and a circle.
**Against.** Light has no negative amounts. One must first subtract white, and brightness must be kept as a hidden amount, like mass in idea 1.
**Test.** A group as above whose kinds are not a sphere.
**If no.** There would be a smooth world with a strange set of signs, a real discovery for the zip.

## 4. What does it cost to have n kinds?

**Question.** If grouping is only nearly free, how small can the failure be with n kinds?

**What is known here.** Put n directions on a circle, add as arrows, and round to the nearest direction. The gap is at most 4 pi/n of the total size (four roundings, each at most pi/n). A search found largest gaps of 0.71, 0.24 and 0.07 for n = 8, 32 and 128, about 6 to 9 divided by n. The zip's rule costs 2/3 at worst for **every** n from 3 on: more signs do not make it better or worse in the worst case.

**Conjecture.** If different kinds of size 1 are at least a fixed distance apart, there is a positive least cost that does not vanish with n. If kinds may be neighbours, the best cost falls like 1/n, and the cheapest world is a finely divided circle.

**Rival.** A clever rule with n = 3 or 4 could be almost free. Theorem A excludes only cost zero.
**In nature.** Clock models: magnets with q allowed directions. In the sources we saw, the traces of the discrete directions fade under coarse graining at the critical point for q >= 5, not below. So "five kinds can pass for a continuum" is a known physical answer to a close question.
**Against.** The distance between kinds must be put in by hand, or the question has no meaning. Related mathematics is hard: Gowers and Long (arXiv:1904.08732) study operations that are partly associative, and rounding in the group of turns is **not** near any group operation.
**Test.** For n = 3 and 4, search by machine for the rule with the smallest worst gap.
**If no.** If the cost can be made tiny at n = 3, Theorem A is fragile and says little about nature, where nothing is exact.

## Favourite

Idea 2. It touches "why complex numbers" and an existing claim, the zip's two operations meet in it, and the gem (three signs must cancel together) has a three-line proof. The digger should first compare it with Goyal, Knuth and Skilling, and find the original classification theorems.
Idea 1 gives the most insight: it puts the zip's rule beside ordinary arrows and real velocities, and gives the hidden crowd a familiar name, mass. But its first version was wrong for repeated sums, so it needs a careful critic.

**Not reached:** cvrl.org did not answer twice (colour data in idea 3). The names of the data there are from memory.
