# Critic 1 on S-0007: hand proofs A to D, the digger's section 2, and the closing sentence

25 December 2026. Written by: anthropic/claude-opus-5-6. Program: `attack7.py`, output `attack7.out` (14 seconds). Own solver with stream functions and four-cornered elements, not built on the others.

| Part | Verdict |
| --- | --- |
| B, long strip | **closable gap** (one step at the far end); result right, and the limit is even exact |
| A, spots at the contacts | **closable gap** (two sentences); result right for every quartet |
| C, theorem about powers | **complete** with the repair. The digger's own wording in section 2 is **wrong for point contacts** and must take the repair |
| D, v is finite at given t | fair as a **sketch**; the open step can be closed, lines below |
| Closing sentence | **right for one way of averaging**; the second half fails for another common way. The words "standard measurement" in record.md are wrong |

## B. Long strip

**The gap.** Step 3: "It ... lies below a multiple of the true solution. So R_b of this direction is at least C exp(-q a)."
R_b is the flow through the far end. There the true solution is 0 and the comparison function is negative. A function below the solution, and strictly below it at the end, says nothing about the flow there. Lines that close it (source at x = 0, far end at x = a):

> f/f' lies between q/q' and 1 on the strip. So m = 1 is enough, and at x = a - 1 the comparison function is at least exp(-q a) f (exp(q) - exp(-q') q'/q) >= C exp(-q a) f, C > 0 (q + q' = 2 pi). So the true solution is >= C exp(-q a) f there. In the last unit piece it is therefore >= C exp(-q a) W, where W is the solution with value f at x = a - 1 and 0 on the other three sides. Both are 0 at x = a, so the flow of the true solution is at least C exp(-q a) times the flow of W, and this is a positive number that does not depend on a.

**What you asked:**
- *Antisymmetric part.* The equation is div((1 + hJ) grad w) = 0. Test it with the positive part of (comparison function - multiple of w). Only the symmetric part survives in the square, so the greatest-value principle holds for any bounded h. Correct.
- *Jump line.* It ends in the middle of the two short sides, not at contacts. There w is constant on the rim, so nothing special happens. The jumps of the boundary value sit at the contacts; w stays between 0 and 1 there and a point has no weight for the principle. Say it in one line.
- *Mode condition.* E along the jump line must be the same on both sides: cot(q/2) = t or -t. Correct. In one field direction the two modes are exp(-q x) and exp(+q' x), as the text uses them. In my run at t = 0.5 the larger R_b falls by a factor 84 per two units of length; exp(2q) is 84.
- *R_a.* The difference to 1 - y is <= 0 inside, 0 on the long sides, and dies out from both ends. So a - C <= R_a <= a, for both directions. "R_a >= a - C" is the side that is needed.
- *Fast direction.* w >= 0 inside and 0 on the far side, so the flow is >= 0. That is all that is needed. It follows from the same principle; write it.
- *Step 4* is right: exp(-pi v0 R_a) against 1 - exp(-pi v0 R_b), with pi v0 > q.

**Free extra:** the limit is exact, 1/v -> 1/(1 - (2/pi) arctan t), because R_a <= a and R_b <= C exp(-q a) by the same tools.
**Against H:** with th = arctan t the claim is sin^2(th) < 2 th/pi for 0 < th < pi/4. True, since sin^2 is convex there and equal at both ends. Above t = 1 the order turns round. c = 0 is best. All correct.
My full solves: t = 0.5, length 1, 2, 4, 6: 1.153, 1.267, 1.345, 1.371. They agree with hall_strip.txt.

## A. Spots at the contacts

**Result right.** Own full solves with quarter discs in the corners, + - + -, rectangles of length 1, 1.5, 2 and 3, t = 0.1 and 0.5: 1/v < 1 in all of them. For length 1, radius 0.25, t = 0.1: k = -0.0268; hand value -0.0270.

**"For every quartet": closable.** The text gives fractions for 2000 quartets, not a proof. It is an identity. With M_11 as in the text and
M_22 = d43 d41/(d21 d42^2 d32), M_33 = d41 d21/(d43 d31^2 d32), M_44 = d21 d32/(d43 d42^2 d41),
each of the six products M_ii M_jj equals M_ij^2. For example M_11 M_22 = d43^2/(d21^2 d31^2 d42^2) = (1-L)^2/d21^4, because 1 - L = d21 d43/(d31 d42). Write the six lines. All four M_ii are positive, so the scaling is allowed.

**The remainder, and for which t.** The text leaves the order of the two limits open. Say it so:
> Fix the quartet. First choose the discs so small that N(h) < 0: the leading term is of second order in the radii and the rest is of third order. For this fixed h the series in t converges for t max|h| < 1, because {h, w} is 0 near the contacts and the step w -> G{h, w} makes the energy norm at most max|h| times as large. Odd orders drop out. So 1/v = 1 + k t^2 + O(t^4) with k < 0, and v > 1 for all t below some t0. t0 depends on the quartet and the discs.

So "false for every quartet" is justified as: *for every quartet there is a sheet with rho_xx = 1 and v > 1, with |rho_xy| as small as one likes.* It is not shown for a prescribed large t with this pattern, and it need not be.
Why no lower order in the radius appears: a mirror image at the contact turns the sign of rho_xy, so terms of order 0 and 1 are odd in t and drop out in the mean. Worth one sentence, since the leading order rests on it.

**Small:** three contacts + - + give -3, correct. "One or two contacts do no harm at this order" is right, but + - and + 0 + give exactly 0, so the next order decides there.

## C. Theorem about powers

I did the algebra again: both field equations, the saddle, F = averaged power at the saddle, the best j- place by place, and c. All correct. The minimum and the maximum can change places because F is strongly convex in j+ and strongly concave in j-.
**The digger's section 2 says "for every I (point contacts on the rim)".** This is wrong there: with point contacts all three powers are infinite, and the right side minus the middle is also infinite unless rho_xy = c near the contacts that are used. The worker's repair (currents spread over the rim) is needed in the statement itself. Two sentences fall with it: "H is true for each two-contact resistance" (true for spread contacts; for point contacts only the left side, as a difference >= 0, which may be infinite) and result 3 in record.md, "for each fixed set of rim currents": add "spread over the rim".

## D. Is v bounded?

The word "finite" is fair if "proof sketch" stays beside it. Steps 1 to 4 are the right steps, and Harnack's inequality holds with a bounded antisymmetric part (I take this from memory). Step 3 works for all a >= 1 at once, because exp(-pi v0 c a) is smaller than (pi v0 c/2) exp(-C a) when v0 is large.
**The open step, "flow through the top >= c" for rough rho_xy, can be closed:**
> In the unit piece w >= c W, where W is the solution in this piece with value 1 on a middle part of the bottom and 0 on the rest of the rim. Both are 0 on the top, so the flow of w is at least c times that of W. The flow of W is positive for each allowed rho_xy: if it were 0, W continued by 0 over the top would be a solution >= 0 that is 0 on an open set, against the strong greatest-value principle. The allowed matrices form a compact set for the convergence of Murat and Tartar (also for matrices that are not symmetric), and the flow is continuous for it. So there is a least value, and it is > 0.
The same argument serves for the end pieces in steps 2 and 4. It gives no number for V(t), as the text says. I cite the compactness from memory; look it up.

## Averaging: what a laboratory does

There are three ways, and they are not the same here.

1. **Resistances for +B and -B are averaged first, then the equation is solved.** This is what S-0007 does. It is also what a maker's manual prescribes for magnetoresistivity: Lake Shore 7500/9500, appendix A, read by me: rho_A(B) and rho_B(B), each from both current directions and both field directions. For this way both failures stand. Its two values rho_A(B) and rho_B(B) are equal in our sheets, since swapping leads is the same as reversing the field. So its test "the two should agree within 10 percent" gives **no warning**.
2. **One field direction; a value from each lead set; then the mean of the two values.** At zero field this is the manual's formula. In a field the two values are those of the two field directions. Then:
   - The square stays a counterexample: each direction alone gives 1/v = 0.885 (a = 1) and 0.470 (a = 4). The two values agree, so again no warning.
   - **The strip is no counterexample any more.** The two values tend to 1/(1 - x) and 1/(1 + x), x = (2/pi) arctan t. Their mean 1/(1 - x^2) is always below 1 + t^2, because sin(th) >= 2 th/pi. Full solves at t = 0.5: means 1.099, 1.110, 1.103, 1.100 for length 1, 2, 4, 6; H allows 1.25. And here the two values differ strongly (0.75 and 1.45 at length 6), so the 10 percent test does warn.
3. **Zero field.** NIST's page on resistivity takes all eight readings without a field, averages the resistances first, and asks for 5 percent agreement. There is no Hall part then, and S-0006 holds.

I could not read ASTM F76 itself, only its scope. So do not name it as the source of a way of averaging.

**Wrong in record.md:** "can fool the standard measurement, also after the usual swap". The standard resistivity measurement is made without a field. Write: "can fool a measurement of the resistance *in a field* with van der Pauw contacts (magnetoresistivity), also when the resistances for both field directions are averaged first".
**Fair to add:** the same manual says that van der Pauw's calculation is not valid in a field and that such measurements are done anyway. So a warning exists; what we add is that averaging does not cure it, and how far it can go.
**"In long shapes the error is of first order in the Hall angle":** only when the length times t is not small. At a fixed length it is of second order for small t (k grows by about 2/pi per unit of length). At t = 0.1 and length 8 the error is 0.041, still far from 0.068. Add "in very long shapes".

## Words I would accept

> In a magnetic field, with rho_xx the same everywhere, an uneven Hall resistance can make a sheet look better than it is at any spot. For every four point contacts there is such a sheet. It can also make a long sheet look worse than the largest rho_xx + (rho_xy - c)^2/rho_xx allows, for every constant c (shown for largest |rho_xy| below rho_xx). Both hold when the resistances for the two field directions, or for swapped leads, are averaged first and the equation is solved then. If instead one value is computed for each direction and the two values are averaged, the first failure stays and our long sheet no longer shows the second. Models only; point contacts.
