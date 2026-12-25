# Critic 2 on "Theorem K for contacts anywhere" (creative/inner_uneven.md, section 2)

25 December 2026. Written by: anthropic/claude-opus-5-6. Second, hostile reading, each step derived again. Numbers: [check_inner_uneven.py](check_inner_uneven.py), [check_inner_uneven.out](check_inner_uneven.out).

**Verdict: stands after these changes.** I found no gap that stays open. Three places are too short or not literally right (A, B, C below); each closes in a few lines, given here. It stays "proved by hand, read inside this line, not by an outside expert", and rests on the same textbook facts as proof.md.

## Words that must go in

**A. (f), Fact A: "The rest is word for word the same" is not right.** Point 3 of Fact A uses <f, W f> >= <f, |D| f>. That came from the half-endless cylinder. Now the inside of a circle is a strip plus a ring, and the constant 1 is lost. Words:

> Compare with conductance 1 on the same region Omega_u. Map Omega_u to the disc by a conformal map; on the rim it is a smooth change of variable theta_u(w), with theta_u' between two positive bounds and all derivatives bounded for u0 <= u <= u1. The energy for conductance 1 is a double integral of |f(w) - f(w')|^2 / sin^2((theta - theta')/2), so it is at least c <f, |D| f>, with one c > 0 for all u. So <f, W f> >= c <f, |D| f>, and the norm of R is at most 1/c.

The other use, ||F(s)|| <= ||phi||, only needs W >= 0 and stays. The start of the recursion is right: at u0 and a little beyond T is constant, so B = s|D| there; and the strip has W = s |D_theta| theta'(w), which is s|D| up to a smoothing operator.

*"Current let out at p" makes no new operator.* Words:

> Fact A is used for G with the even sink on the rim, as before. Then G^p(x,y) = G(x,y) - h(x) - h(y) + number, with h(z) = G(p,z). The point p and all x_j keep a fixed distance from every circle u >= u0. So h and G(x_j, .) are smooth on the circle, with all bounds uniform in u (regularity up to a smooth rim). N^p is N times e^{2 pi h(x)} e^{2 pi h(y)} times a number: the same class, the same positive leading symbol.

**B. (f), the weak norm and the minimiser must be written out.** |D|^s does not see the mean, and the mean is not 0 now. Words:

> Weights are (a, t_1..t_m) with integral a + sum t_j = 0. Write a = a0 - (sum t_j)/(2 pi), a0 with mean 0. Norm: ||a0||^2_{-4} + sum t_j^2. The numbers t_j are finitely many, and the parts of the form that hold them have smooth kernels, so (i) becomes: form >= c ||a0||^2_{-3/2} - C (||a0||^2_{-4} + sum t_j^2). The form is closed, the spectrum discrete, the least value Lam is reached.
> For the minimiser, on the rim: (N a)(z) + sum t_j N(x_j,z) = Lam |D|^{-8} a0 + number. The number belongs to "total 0" and vanishes in d/dz. So (Pa)' = -Lam (|D|^{-8} a0)', where Pa holds the inner parts too. The equations at the x_j are not needed. By (ii), a is smooth, with a C^1 bound uniform in u.
> b_z: for a test function f on the rim its rim part gives integral a g (f - f(z)) - f(z) sum t_j g_j(z). Both are at most C max(|f| + |f'|). Its inner numbers t_j g_j(z) are bounded. So the norm of b_z is bounded for all z, cuts and u.

Then, without the term Lam (there is no -1/(2 pi) now), where Lam < 0:

    Lam' = 2 pi integral T <b_z, N b_z> dz - 2 Lam integral T c (|D|^{-8} a0)' dz >= -C |Lam| .

The cut is needed only for rim with rim. Rim with inner: one pole times a smooth function, at most a logarithm. Inner with inner: no cut. The point x = y = x_j weighs nothing, since P = 0 there.

**C. (g): the limit is right, but not for the reason given.** "That one is unique" fails for gradients in L^q with small q (Serrin's examples); near q = 2 it is true. It is easier to use what S-0006 already proves. Words:

> Take sigma_n smooth, >= 1 + delta, with one upper bound, equal to a constant near the arc on a strip that shrinks to it. The arc has area 0, so sigma_n -> sigma almost everywhere (up to the factor 1 + delta). In "Rough sigma" of S-0006 spread an inner contact over a small disc in place of an arc. The three steps stay: for a fixed spread the energies converge; the potential U with current in at one and out at another spread contact has ||U|| <= C, with C from the two bounds of sigma only; away from its own two contacts U is Hölder with constants from the same bounds and the distances (inside De Giorgi and Nash, at the rim after a reflection). So shrinking the discs is equally good for all n, and the limits change places. So all quartet combinations of G converge, also for two or more inner points. That the strip lies on the contacts does no harm: no bound sees where sigma_n was changed.

By Step 0 (a) to (c) of proof.md this is enough for n >= 4, and n <= 3 is trivial. At this place sigma may jump at a contact.

## Smaller additions

1. **(e)** "In a ring u has no critical point" is stated only. Words: "By Hopf the slope across both edges is not 0 and has one sign. So the number of critical points inside, counted with their index, is the Euler number of the ring, 0. For a solution with smooth sigma every critical point has a negative index. So there is none." It holds at both edges too. T = sigma^2 comes out as before.
2. **(d)** The start is right. Add: "The law on the strip is known for finitely many contacts inside and on its rim (map it to the disc, power 1/s). P^p is continuous up to the smooth rim, so a rim function is a limit of point weights. So Lam(u0) >= 0." Both kinds of weights together are needed here, and inner_contacts.md gives both.
3. **(d)** "The arc" must be a simple arc with a positive distance from the rim (a broken line inside the disc will do). The strip is the smooth neighbourhood of the whole arc, *also around its ends*. So a contact at an end of the arc lies inside the strip like all others.
4. **Blending** keeps sigma >= 1 + delta, since it is a mean of two numbers >= 1 + delta. Say it.
5. **(a), (b), (c) are right.** In (b) the regular part at p also changes with u, by the same formula, so G^p is consistent. In (c) all terms fit, with P = 0 at each point with itself.

## What the statement covers

- **n contacts, any mix.** Contacts on the rim are never on the arc; they come in at the end as limits of rim functions. They may be 0, 1 or many. With exactly one inner contact take the arc as a point (m = 0): the same proof, and the missing limit for jumps in inner_contacts.md is closed by C. With no inner contact take any inner point as p and drop it at the end. So this is **one** theorem and holds K as a case.
- Contacts must be different points. If two run together, P_ij goes to 0 and the statement stays true, but says less.
- **Wide ideal contacts inside** are covered as well, if they do not touch: they are metal in the sheet, conductance as large as you like, then a limit in the finished table.
- **Not covered:** holes, a least conductance below 1, magnetic field, direction-dependent conductance (the step from a matrix to its root was written for the rim only; not checked here for inner contacts).

**Words for the finding:** "A flat sheet without holes has local conductance at least 1 everywhere (bounded, jumps allowed). Take n different point contacts, n at least 2, on the rim or inside. Then the table exp(pi d_ij), 0 on the diagonal, has exactly one positive eigenvalue. Proved by hand, read by a second reader inside this line, not by an outside expert." Beside it: "An even sheet of conductance 1 lies on the border of the law only through its rim contacts (four or more). With at most three of them on the rim it obeys with room to spare. So inner contacts make the law a weaker test of a sheet." And for four contacts with some inside: there is no fixed order; the law is the triangle inequality for the three products sqrt(L_ij L_kl).

## The numeric check, by another method

Core: even disc with 2 to 4 inner contacts. Around it a ring uneven along and across. The creative researcher used blocks and round layers. I integrate the ring from the outside in and join it to the closed formulas of the core. So the inner numbers never use the growth formula.

- Even sheet against the closed formula: 1.2e-10.
- **Growth formula (b) on an uneven sheet** (ring 1.0 to 2.4). Four inner contacts: difference quotient 0.0090481, formula 0.0090464 (the gap falls with the square of the step). Three inner and one rim contact: 0.188178 and 0.188175. The creative researcher had checked it on an even sheet only.
- **The law:** least conductance 1.00, ring to 1.15: 736 tables on 6 sheets, none broken; 4 were unresolved and obey clearly with more waves (about -1e-3). Ring to 3.0: 732 tables on 6 sheets, none broken, none unresolved.
- **Control, ring from 0.80:** 113 of 718 broken; in 17 of them at most 3 contacts lie on the rim, so inner contacts are needed to see it. So the test can fail where it matters.
- *My own slip on the way:* the rim-rim numbers of grow.py hold only up to f(x) + f(y). That is harmless with rim contacts alone, but wrong as soon as inner contacts join. With it the mixed growth check was 2 percent off. It is taken out in my script. Whoever uses grow.py with inner contacts must do the same.
- *Limit:* all inner contacts lie in an even disc, as in the proof. The step (g) is not tested by this; the block sheets of the creative researcher touch it.
