# A route to a proof (orchestrator, 25 December 2026, not attacked yet)

*Superseded: the creative researcher found a complete and shorter proof the same hour, see [theorem.md](../theorem.md). This route is kept because its step 3 is a second way to one half for near pairs. Its program is a check of that step only.*

**Setting.** Simply connected sheet, scalar conductivity sigma, equal to 1 in a thin layer along the rim (general sheets by approximation). d(x,y) = resistance between rim points x and y, made finite by the same small contacts everywhere. X(x,y) = exp(pi d(x,y)/2), scaled so that X(x,y) is about |x-y| for near points.

**Aim.** sigma >= 1 everywhere gives, for contacts 1,2,3,4 in order, X13 X24 <= X12 X34 + X14 X23. sigma <= 1 gives the opposite. For sigma = 1 equality (van der Pauw, Ptolemy). By scaling this says: the van der Pauw value lies between the smallest and the largest local sheet resistance.

**Step 1, near pairs.** Let contact 2 move into 1 (both at x) and 4 into 3 (both at y). The aim becomes
  K(x,y) <= X(x,y)^-2, with K = d^2/dx dy ln X (for sigma = 1 both are 1/(x-y)^2 in the half plane).
K is, up to a factor, the answer of a small pair of contacts at y to a small pair at x.

**Step 2, stream coordinates.** Send current 1 from x to y. Let s be its potential, t its stream function (0 on one rim arc, 1 on the other). In the coordinates (s,t) the sheet is a strip of width 1, and because s and t themselves must stay solutions, the conductivity becomes the tensor diag(1, a) with a = sigma^2 (the determinant is kept). The strip is even near its ends, and its regularized length is d(x,y). A small pair at x sends in the first uneven mode, exp(-pi s) cos(pi t). So the aim of step 1 is: **the first mode gets through the strip at most as well as through an even strip of the same length, if a >= 1; at least as well if a <= 1.**

**Step 3, the half a >= 1.** phi_ss = L phi with L = - d_t a d_t. On functions of t with mean zero L >= pi^2. The mean of phi stays 0. For N(s) = norm of phi(s,.): N'' >= pi^2 N. phi dies out to the right, so N' + pi N <= 0 [(N' + pi N)' >= pi (N' + pi N), and it goes to 0 at the right end]. So N exp(pi s) never rises, and what arrives is at most what an even strip lets through. Done.

**Open.** (i) The half a <= 1 (bad spots, holes). (ii) From near pairs to any four contacts: a comparison for d_x d_y ln X^2 <= 2 X^-2 with X like |x-y| on the diagonal. (iii) Care with step 2 when the potential has critical points: inside a simply connected sheet with one source and one sink on the rim there are none (Alessandrini), to be cited.
