# Plan S-0007: how far can uneven Hall resistance move the van der Pauw value?

Main worker, 25 December 2026. **Not locked.** Proofs: [worker/hand_proofs.md](worker/hand_proofs.md) (A to D). No main run was made.

## What is already answered, by hand

| Question | Answer |
| --- | --- |
| Left side of H, min rho_xx <= 1/v | **False for every quartet** (A). Small spots + - + - at the contacts, any shape. The digger found the same pattern by computer |
| Right side, 1/v <= max [rho_xx + (rho_xy - c)^2/rho_xx] | **False** (B). rho_xx = 1, rho_xy = +t and -t in two halves, border along a long strip: 1/v tends to at least 1/(1 - (2/pi) arctan t). t = 0.5: 1.419, H allows 1.250. Works for 0 < t < 1 |
| The digger's proof about powers | **Right**, but for currents spread over the rim. For point contacts the powers are infinite (C) |
| Can v be as large as one likes at given t = max of abs(rho_xy), rho_xx = 1? | **No**, there is a finite V(t) (D, proof sketch). It does not follow from the powers. Its size is unknown |

A is proved to leading order, with exact fractions for the matrix. A and B agree with second-order grids. Neither B nor D has been attacked.

## Question left

rho_xx = 1, abs(rho_xy) <= t, averaged v, theta = arctan t (largest Hall angle). How large is V(t)?

**Statement to test (H2):** 1 - 2 theta/pi <= 1/v <= 1/(1 - 2 theta/pi).
A guess. B reaches the right end. The left end is only its mirror image; the digger's best there is v = 2.125 at t = 4, H2 allows 6.4.

**Serious rival (R):** the strip in B is not the worst case. Thin layers across the strip raise R_a, the middle line slows the decay of R_b, and both together pass the right end. For the left end: the true limit is much closer to 1, so H2 is true there but says little.

## What would refute what

- **B:** the full solver at t = 0.5 gives 1/v <= 1.25 at a = 10, or values that do not go towards 1.419 for a = 4, 6, 8, 10.
- **D:** v at fixed t keeps growing in the climbs without a sign of a limit. (This would be a hint, not a proof.)
- **H2:** one sheet beyond an end by more than 1 percent on three grids, with a gap that does not shrink to 0.

## What I compute after the lock

1. Solver tests: even sheets with rho_xy = 0, 1, 5; adding a constant to rho_xy changes nothing; lead swap equals field reversal; the digger's 1.130.
2. Sheet B, t = 0.1, 0.5, 1, and a = 4, 6, 8, 10. Fixed, no search.
3. First by hand: strips where rho_xy depends on y only. H2 is then a statement about one decay rate.
4. Directed climb on both ends of H2 with the exact gradient. a = 1, 2, 4; t = 0.3, 1, 4; 10 starts each: second-order eigenvectors, A, B, B with cross layers, random. The end maps again on grids 2 and 4 times finer.

**Stopping rule.** If step 3 refutes H2, step 4 is not run. Step 4 stops at the first refuting sheet, or after all 180 climbs, or after 3 hours (2 cores, 4 GB). No new a, t or starts after seeing results. "Not refuted" is not "true".

**If we stop here instead:** the result is already whole. The usual lead swap does not protect the value, in either direction, and in long shapes the error is of first order in the Hall angle.

**Not done:** no literature search of my own. For the digger: the decay rate pi - 2 arctan t at a border between two Hall regions, which may well be known.
