# S-0007 Does the bound of S-0006 survive a magnetic field if the leads are swapped?

25 December 2026. Mathematics and computer models; no measurement. **Closed: no, in neither direction.** Hand proofs: [worker/hand_proofs.md](worker/hand_proofs.md), attacked by [critic 1](critic/critique.md); the closing lines are there. Conclusion attacked by [critic 2](critic/critique_conclusion.md) and repaired. Counterexample and nearest true theorem: [digger/prior_art_field.md](digger/prior_art_field.md).

**Question.** Without a field, the van der Pauw value v of an uneven sheet lies between its worst and its best spot (S-0006). In a magnetic field each spot has a resistance along the current, rho_xx, and a Hall resistance rho_xy. With one field direction the bound fails. A cure that a maker's manual gives for such measurements is to average each resistance over both field directions (the same as swapping current and voltage leads) and to solve the equation then. The creative researcher proposed, after 900 random sheets without a failure (**Conjecture H**): then, for every constant c, least rho_xx <= 1/v <= largest rho_xx + (rho_xy - c)^2/rho_xx.

## Result

1. **A sheet can look better than its best spot.** Square, contacts in the corners, rho_xx = 1 everywhere, rho_xy = -a, +a, -a, +a in the four corner squares (side 3/8) and 0 in the cross between them. After swapping: v = 1.13 for a = 1 and 2.12 for a = 4, where H allows at most 1. For every four point contacts there is such a sheet, with rho_xy as small as one likes (spots + - + - at the contacts; worker, by hand). But then the excess is small too: it goes with the square of rho_xy, 0.03 to 0.13 percent at 0.1. The square was found by the digger; repeated by me with an own solver ([hall_check.txt](orchestrator/hall_check.txt)).
2. **It can also look worse than H allows.** Long strip, rho_xy = +t in the upper half and -t in the lower. The worker showed by hand that for endless strips 1/v goes to 1/(1 - (2/pi) arctan t). This breaks H for 0 < t < 1. My full solution ([hall_strip.txt](orchestrator/hall_strip.txt)):

| t | H allows 1/v up to | length 1 | 2 | 4 | 8 | hand limit |
| --- | --- | --- | --- | --- | --- | --- |
| 0.1 | 1.010 | 1.007 | 1.014 | 1.025 | 1.041 | 1.068 |
| 0.5 | 1.250 | 1.153 | 1.267 | 1.345 | 1.384 | 1.419 |

3. **The way of averaging matters.** Both failures stand if the *resistances* are averaged first. If one value is computed for each field direction and the two *values* are averaged, the square still fails (each direction alone gives 1/v = 0.88 at a = 1), but the strip does not break H any more (t = 0.5: 1.10, H allows 1.25). There the two values differ strongly (0.75 and 1.45), which is a warning; in the square they are equal, so there is none ([average_of_values.txt](orchestrator/average_of_values.txt); critic 1 found this).
4. **What is true.** For each fixed set of currents that are spread over the rim the *power* lies between that of two sheets without a field. The method is known. v is built from differences of such powers, and there the order is lost.

## What it means

An uneven Hall resistance can fool a measurement of the resistance *in a field* with van der Pauw contacts, also when each resistance is averaged over both field directions. The standard measurement of resistance is made without a field; it is not touched, there S-0006 holds. A maker's manual (Lake Shore, Hall systems, appendix A, read by critic 1) already warns that van der Pauw's calculation is not valid in a field. What we add is that averaging does not cure it; in a few searches we found nobody who says so. In very long shapes, if the resistances are averaged first, the error is of first order in the Hall angle, not of second.

**How near is the model to a real sheet?** In our model rho_xx is the same everywhere and only the Hall part varies. In a sheet with one sort of carriers this needs density and mobility that vary in opposite ways. If only the density varies, the one pattern that critic 2 tried passes the best spot only in strong fields (mobility times field about 7 or more; [density_only.out](critic/density_only.out)). Another pattern may need less.

**Can a laboratory see it?** In the square all readings at one field agree with each other, so the usual checks are silent. What shows is a change with the field: the sheet seems to conduct better in a field than without. Such a "negative magnetoresistance" from bent current paths is known for thick samples with the field along the current (Hu, Parish, Rosenbaum, arXiv:0705.0393, read in part). A change of the carriers' sign is not needed: adding a constant to rho_xy changes nothing.

## What failed, and what we learned from it

- **900 random sheets were a weak attack.** For small rho_xy the bound says that a quadratic form is never negative. It has few negative directions (51 of 1024), so random patterns miss them. The eigenvector found the counterexample at once. Squares hide the second failure: it needs a long shape.
- I first wrote "can fool the standard measurement", and told the owner that laboratories usually do this swap. Critic 1 corrected both: the standard one has no field, and there is more than one way to average.
- "For example an uneven density of carriers" was wrong as an example: density alone makes rho_xx uneven too. Critic 2 saw it.
- The digger's theorem about powers was stated for point contacts; there the powers are infinite. It needs currents spread over the rim.
- The worker first tried to prove the left side; the proof attempt was stopped when the counterexample came.

## Limits

Models only. Point contacts in the corners, one thin layer, sharp borders between regions. We do not know how often real sheets come near such patterns. Part D of the hand proofs (v cannot grow without end at a fixed largest rho_xy) is a sketch.

## Next ideas (kept, not followed)

How large can the error be at a given Hall angle? A guess of the worker: 1/v between 1 - 2 theta/pi and 1/(1 - 2 theta/pi). It is a good question for a group that measures sheets; it has little to do with cancelling signs, so this line goes back to its subject.
