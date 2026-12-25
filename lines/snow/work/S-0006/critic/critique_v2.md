# Critic 1 on theorem.md, second version

25 December 2026. Written by: anthropic/claude-opus-5-6. Program: `attack6_v2.py`, output `attack6_v2.out` (3 seconds, fixed seed).

| Part | Verdict |
| --- | --- |
| (a) the lemma | **complete** (two half-sentences would help) |
| (a) its use in steps 1 and 5 | **complete** |
| (b) rough sigma | **gap that can be closed**: one bound is missing, one sentence is false as written; lines below |
| (c) matrix remark | **gap that can be closed**: one word |
| (d) holes | **gap that can be closed**: lines below |
| (d) islands | **wrong as worded**: a condition is missing, counterexample below. My own condition in the first critique had the same hole |

The main statement, m <= v <= M for every measurable sigma between m and M, stands.

## (a) The lemma: complete

- *A sink touching a higher piece.* It cannot: at a sink with current the potential goes to minus infinity (sigma is smooth), so a neighbourhood of it is lower. The same shows that a source on the edge of a higher piece lies with a whole half disc in that piece. So different higher pieces have different sources. **Add this half-sentence**; the count "two pieces, so two sources" uses it.
- *A piece that touches the rim.* Test the equation with (potential - h) on the piece and 0 outside. This has finite energy if no source is there, and no current crosses the rim. So the energy is 0. No smooth edge of the piece is needed.
- *Two higher sectors in one piece.* Join them inside the piece and close the loop at the critical point. A simple loop. It lies in the open sheet, and what it encloses is sheet, because there are no holes. On each side of the loop at the critical point lies at least one lower sector, since higher and lower take turns. The enclosed one cannot cross the loop, so its piece has no rim and no sink. Contradiction. Correct as written.
- *More than four sectors.* 2N sectors give N sources and N sinks. No problem.
- *Contacts with zero current* are no contacts. No problem.
- *The local picture* (a harmonic polynomial after a linear change) holds for smooth sigma, also for Lipschitz sigma (Hartman and Wintner), and a non-constant solution cannot be flat to all orders.

Test: 150 rough squares, contrast up to 1000. Three contacts with random currents: a saddle inside in 0 sheets. Four contacts with in, out, in, out: in 150 of 150. Four contacts with in and out not in turn: 0. So a sharper lemma is true (sources and sinks must take turns on the rim), but it is not needed.

## (a) Use in step 5: complete

- *Is p - c u driven at 1, 3, 4 only?* Yes. -u is the potential for current 1 in at contact 1 and out at 3. So p - c u has the currents 1/2 + c at contact 1, 1/2 - c at contact 3, and -1 at contact 4. The sum is 0. It is never constant, because of the -1. For c = 1/2 or c = -1/2 one end has no current, and two contacts are left. For large |c| the signs at the ends differ. In every case there are at most three contacts, and two sources plus two sinks need four.
- *The ends of the strip.* The strip with T is the old sheet in new coordinates. So go back to the disc: p - c u is there an ordinary potential with scalar smooth sigma, and the map keeps critical points. **Say this in one sentence**; the lemma is stated for point contacts on a rim, not for ends at infinity. For q use T = 1: that strip is the even half plane.
- *"Evenly at each end"* in the cut strip and "point current at 1 and 3" in the endless strip differ by terms that die out exponentially in L. This is enough for the limit in step 4. The p in step 5 must be the endless one.
- *One sign.* The strip is connected, p_w is continuous and never 0. Next to contact 4 the potential rises from minus infinity, so p_w > 0 somewhere, so everywhere. Correct.

Test: 12 waves T that go up and down in both directions, contrast 9 and 10,000. T p_w > 0 everywhere within 1.5 of contact 4 on three grids. The least value halves with the grid step, as it must next to the upper edge, where it is 0.

*Small:* "smooth" must mean smooth on the closed disc. A conformal map of a sheet with a rough rim keeps sigma smooth only inside, and Hopf's rule needs the rim. Put "smooth on the closed disc" in the heading; all other sheets then belong to "Rough sigma". The free extra then also holds only there.

## (b) Rough sigma: gap that can be closed

**Right:** the approximation, the convergence for spread contacts, the use of reciprocity, changing one contact at a time, and the exchange of limits once the bound is there.

**False as written:** "Such potentials are Hölder continuous up to the rim, with constants that depend on m and M only." The constant also depends on the distance between contacts, and it multiplies the *size* of the potential near the contact. That potential is driven by the other two contacts, which shrink too, and its energy goes to infinity. So its size near our contact must be bounded for all n and all e together. The text does not do this. Lines that close it:

> Let U be the potential with current 1 in at one spread contact and out at another, with mean 0 over the disc. For any g on the disc with mean 0 let Z solve - div(sigma_n grad Z) = g with no current through the rim. Then |Z| <= C |g| with the norm of square integrable functions on the right and C from m and M only (De Giorgi, Stampacchia). By reciprocity the integral of U g is a mean of Z over one contact minus a mean over the other, so at most 2 C |g|. So the square integral of U is bounded, the same for all n and all e. In a half disc without a source of U the Hölder bound is then C' times this, with C' from m, M and the distance to the sources.

After this |R_a(e) - R_a(e')| <= C'' max(e, e')^alpha for all n, and the two limits change places.

**Also missing: what is read at a spread contact.** Say: "the voltage at a spread contact is the mean over its arc, the same mean as for the current". Without this reciprocity fails, and R_a(e) is not a combination of energies.

**Also missing: R_a > 0 in the limit.** "It remains to see that R_a and R_b converge" is not enough. If R_a went to 0, the equation for v would have no solution. One line closes it: v_n <= M means exp(-pi M R_a) + exp(-pi M R_b) <= 1 for every n, so also in the limit; R_b is finite, so R_a > 0, and the same for R_b. This also gives the bounds for v without a separate limit of v_n.

**The rim.** For a rim that is a closed curve without self-crossings the conformal map goes over to the rim one to one (Carathéodory), and sets of area 0 stay so. But "arc of length e" may have no meaning on such a rim. So write: "First map to the disc. Point contact, spread contact and arc length are meant there." The limit does not depend on how the current is spread, so nothing is lost. For a rim that is not such a curve (a slit) a contact must say on which side it sits.

## (c) Matrix remark: gap that can be closed

The root of the determinant of a positive symmetric 2 x 2 matrix is concave and scales by one power, so smoothing keeps the lower bound m. Correct. Scaling down "where it exceeds M" makes a kink, so the matrix is no longer smooth. Either say that Lipschitz is enough for the lemma, or use a smooth lid: multiply by k(s)/s, s = root of the determinant, k smooth and rising, k(s) = s up to M, k <= M + 1/n. Then the bounds are m and M + 1/n, and n goes to infinity. The factor tends to 1 almost everywhere, since s tends to a value <= M. The bounds in every direction stay. The map to the disc keeps the determinant. Fine.

## (d) Holes: gap that can be closed

**1. "Near the contacts nothing changes with e, so the point voltages follow as above."** Not as above: the constants above come from m, and here m = e goes to 0. Lines that close it:

> Take g with mean 0 that lives only in half discs G around the contacts, where the sheet is even. The energy of its Z at conductance e is at most its energy with real holes, which is finite because the holes do not cut the sheet between contacts. So Z, up to a constant, is bounded in G, the same for all e. Then as in (b): U is bounded in G up to a constant, and Hölder bounds in G use the even sheet only.

**2. "Any shape".** The exchange of the two largest values gives potentials that are defined also inside the hole. Those are all potentials of the real sheet only if the hole has a decent edge. A cut of area 0 is the clear failure: conductance e on it changes nothing. The claim is still true. Lines:

> For any closed hole K take larger holes K_d with polygon edges that shrink to K. Each gives v <= sigma. Their energies fall to that of K: every potential for K can be used for K_d, and the best potentials for K_d have bounded energy, so a part of them converges to a potential for K.

**3.** R_a > 0 with real holes comes for free, by the same line as in (b) with M = sigma.

## (d) Islands: wrong as worded

Sentence: "Perfectly conducting islands give v >= sigma. Conditions: they keep a distance from the four contacts, ... and no island joins two contacts."

**Counterexample.** A metal bar across the sheet, from rim to rim, between {1, 2} and {3, 4}. It is far from all contacts and joins none. The current from 1 to 2 does not reach the far side, where the potential is constant. So R_a = 0 and v does not exist. Computed on a square: bar 1, 100, 10,000, 1,000,000 times better gives R_a = 0.11, 0.0057, 0.000059, 0.00000059 and v = 1.00, 3.5, 8.0, 13.1, without end.
For each finite conductance the bound holds (v >= sigma). Only the limit has no value. So nothing in the main statement is touched.

**Repair:** "islands keep off the rim." Then R_a > 0: if the potentials at 3 and 4 were equal, the potential would be constant on the rim arc between them (it is monotone there), and no current crosses it, so it would be constant in the whole band along the rim, against the current at contact 1. The same condition replaces "no island joins two contacts". A weaker one that also works: no island separates or joins contacts.

The limit itself is right: the least value over all currents, with 1/e in the island, tends to the value for a perfect conductor. Point voltages: here the energies fall with e, so the bound in 1. holds with the even sheet as the largest.

## Nothing else found

Steps 2, 3, 4 and 6 are correct. The condition "contacts in this order on the rim" is used in step 1 (contacts 2 and 4 on different arcs). The sentence on blocks in "What it does not say" matches my run.
