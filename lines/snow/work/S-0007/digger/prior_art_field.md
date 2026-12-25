# Conjecture H (uneven sheet in a magnetic field): prior art, and a counterexample

*Note by the orchestrator: the theorem in section 2 needs currents that are spread over the rim. With point contacts the powers are infinite ([critic 1](../critic/critique.md), part C). So "H is true for each two-contact resistance" holds for spread contacts only.*

Digger, item K, 25 December 2026. About section 2 of [ideas7.md](../creative/ideas7.md).
Marks: [full], [part] = the sections named were read, [abstract], [search extract], [memory].

## Answer

1. **The left side of H is false.** There are sheets with rho_xx = 1 at every place whose lead-swapped van der Pauw value v is far above 1. H says v <= 1. See section 1.
2. **The right side is still open.** I neither broke nor proved it.
3. **In print I found neither H nor a counterexample.** The nearest true theorem is about the energy of a current, not about v. See section 2.
4. **The shift by a constant c is standard.** See section 3.

## 1. The counterexample

Square sheet, contacts in the four corners, rho_xx = 1 **everywhere**. rho_xy is -a, +a, -a, +a in the four corner squares (going round) and 0 in the cross between them. v is averaged over field up and down and divided by the even sheet on the same grid.

| Corner square, share of the side | a = 0.5 | a = 1 | a = 2 | a = 4 |
| --- | --- | --- | --- | --- |
| 2/8 | 1.0110 | 1.0406 | 1.1256 | 1.280 |
| 3/8 | 1.0349 | **1.1298** | 1.4212 | **2.125** |
| 4/8 (no cross) | 1.0001 | 1.0002 | 1.0003 | 1.000 |

- Values on the grid with 128 cells per side. For 3/8 and a = 1 the grids 32, 64, 128 give 1.1333, 1.1305, 1.1298.
- **Two programs agree:** mine (four-cornered elements, both field directions solved apart) and the creative researcher's solver (triangles): 1.1298 and 1.1298; at a = 4: 2.125 and 2.124.
- Swapping the leads gives the same number as reversing the field (checked on the related patterns in `hall_counterexample.txt`). A quarter turn maps the pattern to its negative, so here even ONE field direction gives this value.
- **No change of carrier sign is needed.** Adding a constant to rho_xy changes nothing: with rho_xy between 1 and 3 the value is again 1.1296.
- Without the cross v tends to 1. I have no explanation written out.

**Why random trials missed it.** For small rho_xy = t h(x) one gets 1/v = 1 + t^2 q(h), q a quadratic form in h. H needs q >= 0 for every h. On the grid q has clearly negative directions, but few: with corner contacts 51 of 1024, least eigenvalue -0.437 per mean square of h, the same on grids 16 to 32. Random patterns almost never hit them. For other contact places the least eigenvalue also is negative (still growing with the grid, so no limit claimed).
Lesson: 900 random sheets were a weak attack here; the eigenvector of the second-order form is a strong one.

**What it means in a laboratory.** Swapping leads, or reversing the field, does not protect. An uneven Hall resistance can make a sheet look twice as good as its best place.

Scripts: [small_hall_form.py](scripts/small_hall_form.py), [hall_counterexample.py](scripts/hall_counterexample.py), [hall_quadrants.py](scripts/hall_quadrants.py), [hall_shift_check.py](scripts/hall_shift_check.py), outputs beside them.

## 2. The nearest true theorem

**Statement.** Let R_s(I) be the power used by the currents I at the rim contacts. It is the same for both field directions. Let R[r] be the power for a sheet without field and with resistivity r(x). Then for every constant c

    R[rho_xx](I)  <=  R_s(I)  <=  R[rho_xx + (rho_xy - c)^2 / rho_xx](I)      for every I (point contacts on the rim).

**Proof (short, mine in this form; the method is known).** Let j and j' be the currents for field up and down, j+ half their sum, j- half their difference. Then j- carries nothing through the rim, and

    R_s(I) = min over j+  max over j-  of the integral of  rho_xx |j+|^2 - rho_xx |j-|^2 - 2 rho_xy j- . (j+ turned by a quarter).

Put j- = 0: left side. Allow every j-, place by place: right side with c = 0. A constant c drops out, because j- comes from a stream function that is 0 on the rim. QED

**So H is true for each two-contact resistance** (compared with the uneven sheets named, no field). In the example the resistance 1-3 did rise, by 0.91 at a = 1. H fails because v is built from differences of such powers. The proof for v without a field needed more than this order: D stays and F falls. In a field the local sign argument is lost.

**The method in print.**
- Fannjiang and Papanicolaou 1994, SIAM J. Appl. Math. 54, 333 [part: sec. 3 to 3.2 and 3.3]: a symmetric part plus an antisymmetric part; adding and subtracting the two directions gives least-value principles from above and from below. For periodic flows and the effective diffusivity. They say themselves that the operator is not local.
- Cherkaev and Gibiansky 1994, J. Math. Phys., doi 10.1063/1.530782 [abstract]: two min-max and two least-value principles for complex conductivity, for bounds on mixtures.
- Milton 1990, Comm. Pure Appl. Math., doi 10.1002/cpa.3160430104 [abstract]: general frame of the variational and the translation method.

## 3. The shift by c

Standard. Milton 1988, Phys. Rev. B 38, 11296 [abstract]: "After Dykhne", the problem in one two-dimensional medium is carried over to a family of related media; with two materials in a field one can go to a problem without field. Dykhne's original I know from [memory] only. For point contacts on the rim the shift is one line (section 2). **Careful with wide contacts:** there the stream function is not constant along a metal contact, so c does not drop out.

## 4. Other places searched

| Work | What it has | H? |
| --- | --- | --- |
| Sample, Bruno, Sample, Sichel 1987, doi 10.1063/1.338202 [abstract] | Swapping leads = reversing the field, for every linear sheet whose local law has the Onsager form | Backs the averaging, no bound |
| Stroud and Bergman 1984, doi 10.1103/PhysRevB.30.447 [abstract] | Exact results for mixtures with holes or superconducting parts in a field | No |
| Ard and others, arXiv:2408.15195 [part: abstract, introduction, Theorem 1] | The Hall conductivity of a fine mixture stays between the local extremes. They warn that rim measurements may seem to violate this | No. Closest in spirit. About sigma_xy, not v |
| Briane and others 2008, doi 10.1016/j.jmaa.2007.07.044 [title only] | Two-dimensional Hall effect in mixtures | Unread |
| Parish and Littlewood, arXiv:cond-mat/0312020, cond-mat/0508229 [part: start and word search] | Networks of four-contact elements, linear magnetoresistance | No bound found |
| Guttal and Stroud, arXiv:cond-mat/0502162 [abstract] | Two materials in equal shares: exactly linear growth with the field | No |
| Bierwagen and others 2008, doi 10.1063/1.3052930 [abstract] | Uneven density can give the wrong carrier sign; contacts in the corners repair the sign | No. Our example has corner contacts, but concerns v, not the sign |
| Zhou and others 2015, PRL 115, 186804 [abstract] | Density gradient read from the difference between field up and down | No |
| Koon and others on Hall weights | See item I, still unread | Unknown |

Searches for "apparent negative magnetoresistance" with van der Pauw and symmetrized fields gave nothing on this effect. That does not prove it is new.

## 5. Second question: must the number of pieces be even?

**I found no such statement for hypergroups or multigroups** (two searches). It may be too short to have been written down: with unique opposites x -> -x pairs the pieces, and no piece is its own partner.
Nearby: ordered canonical hypergroups, Linzi and Stojalowska, arXiv:2009.08954 [search extract]. Kim, arXiv:2602.21207 [abstract]: a system with three signs and sizes; its author says that it is "almost associative but not a canonical hypergroup". That fits the parity statement.

## 6. What could replace H

- The right side alone: 1/v <= max [rho_xx + (rho_xy - c)^2 / rho_xx]. Test it with the same second-order form. The largest q I reached for h = +1 or -1 was about 0.5 to 0.65 on the finer grids, against 1 allowed. That search climbs only locally.
- The left side for two contacts instead of four. That is a theorem (section 2).
- How large can v get for |rho_xy| <= a, rho_xx = 1? The table gives lower bounds.
