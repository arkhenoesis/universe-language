# Outwards from the bound on van der Pauw's value, S-0007

25 December 2026. Start: [theorem.md](../../S-0006/theorem.md): for four contacts in order on the rim of a flat sheet, the van der Pauw value v lies between the least and the largest local conductance. Below, "the bound" means this. Programs with fixed seeds and output are in `scripts/`. All data are invented. No measured data were opened. Nobody has attacked this yet.

**Verdict.** Ideas 1, 2 and 3 pass the gate as mathematics. Idea 4 passes narrowly. No public data set was found where a certificate would tell something the authors do not know already.

## 1. Proof of a bad spot without knowing the shape

**Question.** Measure many quartets on the rim. What is proved about the inside?

**Statement.** Somewhere the local conductance is at most v_min, and somewhere it is at least v_max. This follows at once from the bound. **Not needed:** the outline of the sheet, the distances between the contacts, a model, or a picture. Only the order of the contacts, and that the sheet is flat. Usual tomography needs the outline, and a wrong outline makes false spots (Kolehmainen, Lassas and Ola, arXiv:math/0408237).

**How strong?** Square of side 1, conductance 1, one disc, 16 contacts, 1820 quartets. "With noise": every four-contact resistance has its own error, and we keep only what stands by 4 errors (one draw).
| Disc: radius, place, conductance | Proved, no noise | 1 percent noise | 3 percent |
| --- | --- | --- | --- |
| 0.2, middle, 0.01 | spot <= 0.56 | 0.57 | 0.58 |
| 0.1, middle, 0.01 | 0.84 | 0.85 | 0.88 |
| 0.1, middle, 0.5 | 0.94 | 0.96 | 0.98 |
| 0.05, middle, 0.01 | 0.95 | 0.96 | 0.96 |
| 0.05, close to the rim, 0.01 | 0.85 | 0.87 | 0.89 |
| 0.05, middle, 0.5 | 0.98 | 0.99 | nothing |
| 0.1, middle, metal (100) | spot >= 1.23 | 1.21 | 1.21 |

So the certificate is **honest but weak**: it proves "something is wrong", not how wrong. A disc of 3 percent of the area that hardly conducts gives 16 percent.

**Wide contacts.** A metal contact on the rim is a very good spot. So "somewhere at most v_min" stays true with wide contacts, "somewhere at least v_max" does not (it may be the contact itself). Seen: contacts over 42 percent of an even rim give v from 1.006 to 1.17. A poor layer under the metal is **not** covered by the proof. In 12 trials with such a layer the bad-spot certificate stayed honest too.

**Rival.** Monotonicity tests (Harrach and others, from memory) also prove things from rim data, and are sharper, but need the outline and contact places. Who knows them should use them.
**Data.** Kuopio Tomography Challenge 2023, doi 10.5281/zenodo.8252369 (newest version), CC BY 4.0 on the version page read (doi 10.5281/zenodo.10418802, 5.6 MB). A round tank, 32 contacts, plastic and other objects, water alone as one training case. Also the tank of arXiv:1704.01178. The objects are known, so this is a demonstration. Zenodo refuses our scripts, so a person would have to fetch it.
**Against.** Four-contact people would say: simply look at the spread of v. True, but the spread alone proves nothing without the bound.
**If no** (a certificate that is wrong in the tank): the tank is not a flat sheet, or the poor layer matters. Both are worth knowing.
**Next step.** Say where the bad spot is, and how large it must be at least. In the strip of the proof, F(sheet) - F(even) is an integral over (1 - T) with a known positive weight along the way. With a known least conductance this should give a least size.
**New?** We found nothing in one search on bounds without the outline.

## 2. The bound in a magnetic field: only after swapping the leads

**Question.** Put the uneven sheet in a magnetic field. Every place has its own rho_xx and its own Hall resistance rho_xy. Does v still stay inside?

**What I found.**
- **One field direction: no.** With rho_xx = 1 everywhere and rho_xy uneven between -1 and 1, v ran from 0.58 to 1.47. Finer grids keep the worst case (1.4702, 1.4687, 1.4684). So a sheet can look better than its best place.
- **Averaged over field up and down: yes, in all trials.** By reciprocity this is the same as swapping current and voltage leads, so no second field is needed. With rho_xx = 1, v was never above 1 in 450 random sheets.

**Conjecture H.** After this averaging, for every fixed number c:
least of rho_xx <= 1/v <= largest of rho_xx + (rho_xy - c)^2 / rho_xx.
Without a field and with c = 0 this is the old bound. A constant can be taken off rho_xy because a constant Hall resistance adds no voltage between neighbouring contacts.
**In words.** Uneven Hall resistance alone can only make a sheet look **worse**. Magnetoresistance from uneven density is known in general; this would be a sharp bound for the simplest measurement.

**Checked.** Another 450 random sheets with both parts uneven, then block by block changes to push v out: always inside, by 12 percent or more. That is a weak attack, the map was coarse. An even sheet in a field gives the exact value 1/rho_xx (error 3e-5 to 3e-4 on the finest grid).
**Weakest point.** No proof. Our strip proof does not carry over directly: the symmetric part of the response belongs to an operator that is not local.
**Rival.** One sheet outside H. Best try: climbing with a gradient, and strips of alternating rho_xy near a contact.
**Known nearby.** Zhou and others (PRL 115, 186804) use the asymmetry of van der Pauw values to find a density gradient. Ard and others (arXiv:2408.15195) bound the Hall conductivity of mixtures. We found no bound like H in two searches.
**If no.** Then the usual lead swap does not protect, and it would be good to know by how much.
**Gate.** Passes: proof or counterexample possible, unknown to us, useful for laboratories, days.

## 3. More contacts: the quartets do not say everything

**Question.** Five contacts give five quartets. If each value v is at least 1, does a sheet with conductance >= 1 everywhere exist that gives this table?

**Answer near the even sheet: no.** A tiny better spot at any place z changes the five values by a pattern w(z), and all parts of w are >= 0, as the bound demands. The five changes obey two linear equations, so they fill three dimensions. In them, "all five values rise or stay" is a cone with five corners, and in each corner two values stay. No mixture of real spots reaches these corners: distance 0.05 to 0.17 for patterns of length 1, for two sets of contacts. Metal needles in any direction give the same gap.
So there is **at least one more law for five contacts**, not made of single quartets. For four contacts the bound is complete: every v between m and M belongs to an even sheet.

**Limit.** A numerical result, for weak or tiny spots only. A strongly uneven sheet that happens to give a nearly even table is not excluded.
**What the law could be.** The cone of real spots is round where the cone of quartets has flat sides. First guess: a determinant of the 3 changes, or a sum over quartets with a square root.

**The twin in geometry.** Put lambda = exp(pi d / 2) for two contacts. For an even sheet the lambdas obey lambda13 lambda24 = lambda12 lambda34 + lambda14 lambda23. These are Penner's lengths between horocycles (from memory). Better sheets turn "=" into "<=", which is Ptolemy's inequality for points at infinity of spaces with curvature at most -1 (arXiv:math/0605418). There, too, a set of six points is known that passes all quartets and still does not fit. So "conductance at least 1" behaves like "curvature at most -1". Is there a real map between the two? I do not know.
**Rival.** The complete description of flat networks by signs of determinants (Curtis, Ingerman and Morrow). It says which tables come from **any** flat network, but not how good the places must be.
**If all v are equal** for the whole rim, the sheet looks like an even one after bending the rim, and by known uniqueness theorems in two dimensions (from memory) it is even.
**Gate.** Passes. Outside interest: smaller than for 1 and 2. **The third sign:** here it does a little work. Three pairings at balance describe four points; the missing law must be about five.

## 4. An exponent without a ruler

**Question.** Where else in nature do three pairings balance at a scale?

**Statement.** Take a cold two-dimensional superfluid or a magnet with a direction in the plane, with only smooth waves and no whirls. Its stiffness K(x) (divided by temperature) may be uneven. The correlation of the phases at two rim points is C = exp(-d/2), with d the two-point resistance of a sheet of conductance K. So with P12|34 = C12 C34 and so on, the equation
P13|24^(-pi v) = P12|34^(-pi v) + P14|23^(-pi v)
defines v, and **the least K <= v <= the largest K**, by the same bound.
- eta = 1/(pi v) is the rim exponent of the decay. It is read off **without any distance, and without the unknown strength of the signal**: both drop out.
- An uneven superfluid cannot fake an exponent outside its local range.
- Whirls bind only if K is at least 2/pi on large scales. So a rim exponent above 1/2 proves a place that is not superfluid.

**Exactly the same formula** holds for the end of a quantum wire in which the interaction changes along the wire, with four moments in imaginary time instead of four places. That is a formal remark, not a measurement.

**Rival.** Fit a power law to C against distance. In a trap this gives a too large exponent: 1.5 to 2 times is calculated in arXiv:1605.00597, because the density falls outwards. The quartet avoids the fit.
**Against.** The points must lie on the **rim**. For points inside, even matter already gives v above K, because four inner points only obey "<=". In a trap the rim is just where the superfluid ends. So the known pictures of cold gases do not fit. A box with hard walls would.
**Data.** None found that fits, one search.
**Gate.** Real data: no. Proof: follows from the bound. Somebody cares: perhaps. **Narrow; keep as an example.**

## Short answers to the other questions

- **Three dimensions: there is no twin.** Proof: blow up an even body to twice the size. Its local conductivity stays, all resistances halve. So no formula made of resistances alone can give the conductivity; a length must enter. In two dimensions resistances do not change with size, and that is why the law exists. Only plates in which nothing changes through the thickness remain, with contacts through the full thickness.
- **Networks.** Even a square lattice does not obey van der Pauw exactly (error up to 0.5 percent with 16 cells). The strip proof does hold exactly for ladder-like lattices with even conductances along the strip.
- **Open data of graphene or thin films** with full rim tables: none found in one search. Cardiac and skin data: not searched.

## Recommendation

Idea 2 for the main worker: a clean statement, a real surprise already (one field direction breaks the bound), and useful if true. Idea 1 should become one paragraph and one table in the text of the theorem, because it says why somebody should care. Idea 3 is the deepest and the slowest.
