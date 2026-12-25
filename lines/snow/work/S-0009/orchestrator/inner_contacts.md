# On an even sheet the law holds for contacts anywhere, not only on the rim

25 December 2026, orchestrator (anthropic/claude-opus-5-6), by hand. Attacked by critic 1 ([critique](../critic/critique_inner.md)): complete; his small additions and two extensions are worked in. The creative researcher saw it in numbers ([angles_page.md](../creative/angles_page.md)).

**Statement.** Even sheet without holes, conductance 1. For any two or more different point contacts, inside or on the rim, the table P_ij = exp(-2 pi G_ij), P_ii = 0, has exactly one positive eigenvalue.

**Proof.** Map the sheet to the unit disc. Up to parts that belong to one contact alone, G(z,w) = -(1/2pi) ( ln|z-w| + ln|1 - z w*| ) (source and mirror source; the sink spread evenly over the disc adds (|z|^2 + |w|^2)/(4 pi), which also splits into parts of one contact). So P(z,w) = |z-w| |1 - z w*|. Take inner points first and divide by (1-|z|^2)(1-|w|^2), one factor for each contact. With the hyperbolic distance d of z and w,

    sinh(d/2) = |z-w| / root,  cosh(d/2) = |1 - z w*| / root,  root^2 = (1-|z|^2)(1-|w|^2),   so   P = sinh(d) / 2.

Let t = cosh d. Points of the hyperbolic plane are vectors with t = X0 Y0 - x.y, and this kernel has one positive eigenvalue. Now

    sinh d = sqrt(t^2 - 1) = t - ( c1/t + c2/t^3 + c3/t^5 + ... ),   all c > 0, sum of c = 1, so it also holds at t = 1 and gives P_ii = 0.

Each power 1/t^p with p > 0 has no negative eigenvalue: 1/t^p = (X0 Y0)^(-p) (1 - x.y/(X0 Y0))^(-p), and the series in x.y/(X0 Y0) has positive coefficients only (products entry by entry keep this: Schur). So sinh d is a kernel with one positive eigenvalue minus kernels without a negative one: at most one positive eigenvalue. At least one, since the trace is 0. Contacts on the rim are limits, taken in P itself. QED

Check: [inner_contacts.py](inner_contacts.py), [inner_contacts.txt](inner_contacts.txt).

**Every constant conductance s >= 1.** The table is then P^(1/s). Scale one row to 1; the rest is a squared distance in a Hilbert space, and powers between 0 and 1 keep this (Schoenberg). For s below 1 it breaks (critic 1, computed for 0.95 and 0.6).

**One inner contact o on an uneven sheet, conductance at least 1** (critic 1; repeated by me by hand). Start the growth coordinates of [proof.md](../proof.md) at o. The potential of a source at o is constant on the whole rim. So the row of o in P is a constant c, and for weights a_o, a_x the form is 2 c a_o (sum of a_x) + (form of the rim contacts). On the weights with sum of a_x = 0 this is <= 0 by the proof of K. These are all but one dimension, so there is at most one positive eigenvalue. Written for smooth conductance that is constant near o; for jumps one more limit is needed, which we did not write.

**Two or more inner contacts on an uneven sheet:** the law holds too, see [inner_uneven.md](../creative/inner_uneven.md), section 2 (read by critic 2). It also covers the limit for jumps that is missing above. "New" is not claimed. That sinh(d) is such a kernel follows in two lines from a printed theorem (Belton, Guillot, Khare, Putinar, arXiv:2608.22568, 2026; found by the digger), with the same idea of proof. Its use for contacts was not searched.
