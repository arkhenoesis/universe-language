# Two or more contacts inside an uneven sheet: no break found, and a proof

25 December 2026, creative researcher (anthropic/claude-opus-5-6). **Section 2 was attacked by [critic 2](../critic/critique_inner_uneven.md): it stands after changes in (d) to (g). The orchestrator worked them in with the critic's words and repeated them by hand.** Not read by an outside expert. Marks: **[P]** derived by hand here, nobody has attacked it yet; **[N]** seen in numbers; **[C]** cited or taken from [proof.md](../proof.md).

**State at the end of this task: open.** No break in the attack. A proof by hand is in section 2, but nobody except its author has read it. Until a critic has attacked it, the record should keep "two or more inner contacts: open". I start no further runs.

## In short

- **Attack: no break [N].** Sheets with conductance at least 1, contacts inside and on the rim. The lowest values lie at 1.000 and belong to sheets that have become even. That is the border we know.
- **I expect that the law holds for contacts anywhere [P, not attacked].** The rival "the law belongs to the rim, because all contacts must sit on one circle" fails, because the growth proof can carry inner contacts along as fixed extra points. Two changes are needed: let the current out at one inner contact, and start from a thin even strip instead of a point.
- *Four contacts with some inside have no fixed order.* The plain reading is: the three products sqrt(L_ij L_kl), one for each way to pair the contacts, obey the triangle inequality in all three ways. Value v >= 1 says this.

## 1. The attack

| What | Cases | Lowest value |
| --- | --- | --- |
| Round sheet, two layers (one is 1, the other up to about 10^6), exact series; **two inside, two on the rim** | 5349 random, 10 climbs | random 1.0040; climbs 1.0000012, on an even sheet |
| The same, 4 or 6 contacts, 0 to 2 on the rim (all patterns, not only quartets) | 4214 random, 24 climbs | 1.00008, on an even sheet |
| Square, 8 x 8 blocks, ln sigma from 0 to 6, two inside and two on the rim; blocks and contacts move | 37 descents | 1.0153; 1.0176 and 1.0181 on finer meshes |
| The same, 4 or 5 contacts, one or two on the rim, all patterns | 35 descents | 1.028; 1.031 on finer meshes |
| By hand: contacts inside very good plates; in poor channels between plates; at channel ends; islands; across a good ring; beside a good line; stripes | 12 sheets, 3 meshes | 1.78 (four islands) |

Scripts, each with its .txt: [inner_round.py](scripts/inner_round.py), [inner_four.py](scripts/inner_four.py), [inner_grid.py](scripts/inner_grid.py), [inner_recheck.py](scripts/inner_recheck.py).

**Two faults of mine on the way.**
1. The first run showed 0.9990 and 0.9962. That was a false alarm: a series for two contacts on the rim converged too slowly. With the slow part in closed form the breaks are gone. The wrong run is kept as [inner_round_first_run_wrong.txt](scripts/inner_round_first_run_wrong.txt).
2. For large q the eigenvalue method drowns in rounding ([inner_jump.py](scripts/inner_jump.py): 7.01 became "50"). In inner_grid.txt read every entry above about 5 only as "well above 1". Near 1 the method is safe. inner_four.py uses no eigenvalues.

**Limit of the attack.** A climb that ends on an even sheet says little about the rest. It shows that no direction out of the even sheet was found that goes below 1.

## 2. The proof [P, attacked by critic 2, repaired]

**Statement.** One-piece sheet without holes, conductance sigma >= 1 and bounded, any different point contacts inside or on the rim. Then P_ij = exp(-2 pi G_ij), P_ii = 0, has exactly one positive eigenvalue.

One inner contact is done ([inner_contacts.md](../orchestrator/inner_contacts.md)). Let there be at least two inner contacts, p, x_1, ..., x_m.

**(a) Let the current out at p.** Put

    G^p(x,y) = G(x,y) - G(x,p) - G(p,y) + (regular part of G at p),   P^p = exp(-2 pi G^p).

This is a change by f(x) + f(y). Divide the table by its row and column of p: that row becomes constant. So the table has one positive eigenvalue exactly if **<a,P^p a> <= 0 for all weights a on the other contacts with total 0**.

**(b) Growth formula, now also for inner points.** Send current in at x and out at p. Nothing leaves through the rim. Add a thin layer at the rim, F_uu + d_w(T F_w) = 0. The new layer draws the current d_w(T F_w) du from the old rim. So the potential at y against p changes by the integral of (G(y,z) - G(p,z)) d_z(T d_z F) du. Integrate by parts:

    d/du G^p(x,y) = - integral T(z) g_x(z) g_y(z) dz,   g_x(z) = d/dz G^p(x,z),

for x, y each a fixed inner point or a rim point (rim with rim: principal value, x not equal to y). There is no constant -1/(2 pi) here, since no current leaves at the rim. Checked against closed formulas on an even sheet of conductance 1.7, three inner contacts and two rim contacts: pairs with an inner contact agree to 6 digits. The rim-rim pair agrees to 0.0005, with a cut-off series ([inner_identity.py](scripts/inner_identity.py)).

**(c) The same algebra.** Weights are now a = (smooth function on the rim, numbers at x_1..x_m), with total 0. Put c(z) = sum and integral of a_x g_x(z), and b_z = a_x g_x(z) - c(z) delta_z. Its total is 0 again. The chain rule g_x(z) P^p(x,z) = -(1/(2 pi)) d_z P^p(x,z) holds for inner x too, and P^p is 0 on the diagonal at every point. So, as in (3) of proof.md,

    d/du <a,Pa> = 2 pi integral T <b_z,P b_z> dz - 2 integral T c (Pa)' dz.

**Here the rival falls.** z runs over the rim, but x and y need not lie on it.

**(d) The start.** We cannot start at a point: an inner contact would have to leave the rim during the growth, and the bounds blow up there. So draw a simple arc through p, x_1, ..., x_m, at a positive distance from the rim. Let Omega_0 be a thin smooth strip around it, also around its ends, inside the sheet. In Omega_0 and a little beyond, replace sigma by a constant s >= 1 + delta, blended smoothly (a mean of two numbers >= 1 + delta, so the bound stays). The law on the strip is known for finitely many contacts inside and on its rim ([inner_contacts.md](../orchestrator/inner_contacts.md): map it to the disc, power 1/s). P^p is continuous up to the smooth rim, so a rim function is a limit of point weights. By (a): <a,P^p a> <= 0 at the start.

**(e) Coordinates from the strip to the rim.** Between the edge of Omega_0 and the rim is a ring. Let u be the potential with one level on each edge, w its stream function. By Hopf the slope across both edges is not 0 and has one sign. So the number of critical points inside, counted with their index, is the Euler number of the ring, 0. For smooth sigma every critical point has a negative index. So there is none, also not on the edges. So (u,w) are smooth coordinates, T = sigma^2 as before. All inner contacts keep a fixed distance from every circle u >= u_0.

**(f) The estimates of proof.md.**

- *Fact A* is used for G with the even sink on the rim, as before. Near the edge of Omega_0 T is constant, and the first operator there is s|D| up to smoothing. One point changes: <f, W f> >= <f, |D| f> came from the half-endless cylinder. Compare instead with conductance 1 on the same region Omega_u. Map Omega_u to the disc by a conformal map; on the rim it is a smooth change of variable theta_u(w), with theta_u' between two positive bounds and all derivatives bounded for u0 <= u <= u1. The energy for conductance 1 is a double integral of |f(w) - f(w')|^2 / sin^2((theta - theta')/2), so it is at least c <f, |D| f>, with one c > 0 for all u. So <f, W f> >= c <f, |D| f>, and the norm of R is at most 1/c.
- *Current let out at p makes no new operator.* G^p(x,y) = G(x,y) - h(x) - h(y) + number, with h(z) = G(p,z). The point p and all x_j keep a fixed distance from every circle, so h and G(x_j, .) are smooth on it, uniformly in u. N^p is N times e^{2 pi h(x)} e^{2 pi h(y)} times a number: the same class, the same positive leading symbol.
- *Weak norm.* Weights are (a, t_1..t_m) with integral a + sum t_j = 0. Write a = a0 - (sum t_j)/(2 pi), a0 with mean 0. Norm: ||a0||^2_{-4} + sum t_j^2. The numbers t_j are finitely many, and the parts of the form that hold them have smooth kernels, so (i) of Lemma B becomes: form >= c ||a0||^2_{-3/2} - C (||a0||^2_{-4} + sum t_j^2). The form is closed, the spectrum discrete, the least value Lam is reached.
- *Minimiser.* On the rim (N a)(z) + sum t_j N(x_j,z) = Lam |D|^{-8} a0 + number. The number belongs to "total 0" and vanishes in d/dz. So (Pa)' = -Lam (|D|^{-8} a0)', where Pa holds the inner parts too. The equations at the x_j are not needed. By (ii), a is smooth, with a C^1 bound uniform in u.
- *Size of b_z.* For a test function f on the rim its rim part gives integral a g (f - f(z)) - f(z) sum t_j g_j(z). Both are at most C max(|f| + |f'|). Its inner numbers t_j g_j(z) are bounded. So the norm of b_z is bounded for all z, cuts and u. The cut is needed only for rim with rim.
- *Gronwall.* Where Lam < 0: Lam' = 2 pi integral T <b_z, N b_z> dz - 2 Lam integral T c (|D|^{-8} a0)' dz >= -C |Lam|. And Lam >= 0 at the start. So Lam >= 0 up to the rim.

**(g) Take the strip away.** Take sigma_n smooth, >= 1 + delta, with one upper bound, constant near the arc on a strip that shrinks to it. The arc has area 0, so sigma_n -> sigma almost everywhere (up to the factor 1 + delta). In "Rough sigma" of S-0006 spread an inner contact over a small disc in place of an arc. The three steps stay: for a fixed spread the energies converge; the potential U with current in at one and out at another spread contact has ||U|| <= C, with C from the two bounds of sigma only; away from its own two contacts U is Hölder with constants from the same bounds and the distances. So shrinking the discs is equally good for all n, and the limits change places. So all quartet combinations of G converge, also for two or more inner points; that the strip lies on the contacts does no harm. With Step 0 (a) to (c) of proof.md this is enough. Then delta -> 0. QED

With exactly one inner contact take the arc as a point; with none take any inner point as p and drop it at the end. So this is one theorem, and K is a case of it.

**Checks by critic 2, own method** ([check_inner_uneven.out](../critic/check_inner_uneven.out)): the growth formula on an uneven sheet with four inner contacts, 0.0090481 against 0.0090464 (step error), and with three inner and one rim contact, 0.188178 against 0.188175. The law on 12 good sheets: none of 1468 tables broken (4 needed more waves). Control with a ring from 0.80: 113 of 718 broken, 17 of them with at most three contacts on the rim. The inner contacts lie in an even disc there, so (g) is not tested by it.

**What it does not give.** Sheets with holes: then the ring argument in (e) fails, and holes are zero conductance. Conductance below 1. Nothing is claimed as new; no search was made for this statement.
