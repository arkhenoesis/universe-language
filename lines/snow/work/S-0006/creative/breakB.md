# Trying to break Conjecture B, and a proof

25 December 2026. Programs `scripts/breakB_*.py` and `scripts/sheet.py`, fixed seeds, output beside them.

**Verdict.** B did not break. While looking for the missing step I found a short proof. It is mine alone so far; critic 2 should attack it before anybody calls it a theorem.

**Statement.** A flat sheet, one piece, four point contacts 1, 2, 3, 4 in this order on its outer rim. The local conductance may change from place to place. Let v be the conductance that van der Pauw's equation gives. Then
**least local conductance <= v <= largest local conductance.**
For a sheet with a direction (a symmetric tensor A at each place), the local conductance is sqrt(det A).

## 1. The equivalence

- **Scaling.** Multiply all conductances by c: all resistances are divided by c, so v is multiplied by c. B says: all local values at most 1 gives v <= 1, all at least 1 gives v >= 1. Divide by the largest or the least value: this is the statement above. Backwards it is trivial. So they are the same.
- **Holes** are places with conductance 0. The upper bound stays and says something: a hole can only lower v. The lower bound becomes 0 and is empty.
- **Metal islands** are places with infinite conductance. The lower bound stays, the upper one is empty.
- So "without holes" is not needed, if holes are counted as conductance 0. The contacts must all lie on the outer rim.
- **Tensors.** Only sqrt(det A) counts. If sqrt(det A) = 1 everywhere, van der Pauw's law holds exactly, however wild the directions are. Checked with ratios up to 100 between the two directions: the largest deviation in 12 sheets falls 0.125, 0.050, 0.021 on finer grids. So a sheet can look perfectly even and not be so.

## 2. The proof

Call the current from 1 to 3 the main current. Let u be its potential and w its stream function, total current 1. Use (u, w) as new coordinates. The sheet becomes an endless strip 0 < w < 1. Contacts 1 and 3 are the two ends. Contact 2 lies on one edge, contact 4 on the other.

**Step 1: the strip is simple.** In the new coordinates the conductance along the strip is exactly 1, across it is T = det A (for a plain sheet: local conductance squared), and there is no mixed term. Reason: along = (grad u . A grad u)/(same) = 1; mixed = grad u . A J A grad u = det A (grad u . J grad u) = 0, with J the quarter turn; and the determinant is kept.

**Step 2: two numbers decide v.** With d the two-point resistances, S13 = d13 + d24, S12 = d12 + d34, S14 = d14 + d23:
- D = (S14 - S12)/2 is the shift between 2 and 4 along the strip (up to its sign),
- F = S13 - (S12 + S14)/2.

Van der Pauw's equation becomes 2 cosh(pi v D/2) = exp(pi v F/2). For given D, a larger F gives a smaller v.
D is fixed by the positions of 2 and 4 in the strip. **It does not depend on T**, because u solves the strip for every T.

**Step 3: how F depends on T.** The energy of a current changes with T by minus the square of the field across the strip. Now 2F = d13 + d24 - W, where W is the energy of the current that enters at 1 and 3 and leaves at 2 and 4. d13 does not depend on T. The difference of the two squares is a product:
dF = -(1/2) x integral of (dp/dw)(dq/dw) dT,
- p: one unit enters at each end, two leave at contact 4;
- q: two units enter at contact 2, one leaves at each end.

**Step 4: both factors have the same sign everywhere.** All current of p must go to the upper edge, all current of q comes from the lower edge. Let f = T dp/dw. The equation for p gives (f/T)_uu + f_ww = 0. On the edges f is zero apart from the contact, where it has one sign; at the ends it fades. The maximum principle for this kind of equation says that f has one sign inside. The same holds for q, with the same sign. So the product is never negative, and **F falls when T rises anywhere**.

**Step 5.** For T = 1 the strip is an even sheet and v = 1. If T <= 1 everywhere, raise it to 1: F falls. So F was larger and v <= 1. If T >= 1, the other way round. Holes and islands follow as limits.

**Why the earlier try failed.** "Better parts always raise v" is false between two uneven sheets, because D changes as well. In the strip D stands still. That was the missing idea.

**What a critic should attack.**
1. That (u, w) covers the strip once, for rough conductances. I rely on the known theory for such maps in two dimensions and did not look up the exact theorem.
2. The maximum principle for rough T. Plan: smooth T, then a limit. The limit is not written out.
3. The point contacts. Near contact 2 one factor grows like 1/distance and the other stays bounded, so the integral exists if the sheet is even near the contacts. For rough sheets take a limit.
4. Limits for conductance 0 and infinity.
5. Contacts of finite size are **not** covered. Nor is a magnetic field.

**Checks of the proof** (`breakB_proof_check.py`). Even strip: Step 2 holds, error falls four times for each finer grid. 300 uneven strips, T from 1e-6 to 1: F never below the even value, D the same to 1e-12, no field with the wrong sign. 20 uneven square sheets with 9216 places each: the product has the right sign at every place.

## 3. The attacks

**The solver.** One conductance per cell, linear finite elements, which is also an exactly flat network. Test against an exact case: left half 1, right half s, solved with the sn map of the square and image charges. Relative errors with 256 cells per side: 1e-6 to 2e-5, for s = 1, 10 and 10,000, falling four times per finer grid. The even grid has an error of the same size (5e-3 to 6e-4 with 16 cells). In the attacks it is divided out, and the rest is extrapolated.

| Attack | Tried | Result |
| --- | --- | --- |
| exact half-and-half sheet, contrast up to a million, contacts as close as 1 part in 10,000 | 5 x 2 million quartets | none outside; smallest margin -1.5e-14 (rounding) |
| inclusions that touch the rim, sit on a contact, thin ones near two contacts, 12 at once, free ones; contrast 3, 1000, a million | 360 sheets | none outside; least margins -4e-7, which is the noise of the extrapolation |
| climbing on a map of 144 blocks, 5 quartets, contrast 3 and 1000, downwards and upwards, 4 starts each | 80 climbs | always ends inside: down to 4e-10 to 7e-4 above the bound, up to 8e-5 to 1.5e-2 below it. The map becomes even where current flows |

The climbs find no other lowest point than the even sheet. That fits the proof.

## 4. Other roads, for the record

- **Many holes.** Mixtures of an even sheet with fine holes give every conductance between 0 and 1. So the upper bound is the same as "an even sheet with any number of holes gives v <= 1". For one hole the inequality was conjectured by Szymanski and others and treated by Miyoshi, Crowdy and Nelson with Fay's identity. I could not open their text (error 503), so I do not know how many holes they prove. The strip proof needs no theta functions and takes any number.
- With Fay's identity I tested a sufficient condition: one hole, 400 random cases, always met; two holes, 5 percent not met. Those cases need not come from a real sheet. Road left.
- **Steady paths.** Along sigma^t, 800 random maps showed no falling v. Along cuts min(sigma, c) the least slope was -0.0006 at contrast 1000; I did not find out whether this is the grid. Not needed any more.

## 5. New or not?

We found no such bound, and no strip argument, in two searches. Koon's weights and a 2014 paper on local sensitivity are close and unread. The digger should look in: Koon 1992; the 2014 sensitivity paper (core.ac.uk 43246145); Szymanski (arXiv:1301.1625, 1412.0707); Price 1972 on directions; Miyoshi, Crowdy and Nelson 2021; and work of Alessandrini, Nesi and Astala on maps made from potentials.

**What the third sign does.** The three pairings give the two numbers D and F. The zip's border Q = 0 is the equation for v. The proof itself is ordinary potential theory; honest credit goes there.
