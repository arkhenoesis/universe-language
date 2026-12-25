# S-0006 Does the measured value of an uneven sheet lie between its worst and its best spot?

25 December 2026. Mathematics; all data are invented by our programs. Proof: [theorem.md](theorem.md). Attacked twice by critic 1 ([first](critic/critique.md), [second](critic/critique_v2.md)); the conclusion attacked by [critic 2](critic/critique_conclusion.md). All repaired.

**Question.** Four things pair in three ways. The pleccative border Q = 0 says: the largest pairing is just balanced by the other two. Van der Pauw's equation, with which laboratories measure how well a thin sheet conducts, has this form (as every equation a = b + c has). It is exact for an even sheet. What does it give for an uneven one?

## Result

1. **For a flat sheet without holes and four point contacts on the rim, the value v always lies between the least and the largest local conductance.** Shape, contacts and jumps do not matter. If the conductance has a direction, the root of the determinant counts.
2. **Holes and islands.** With insulating holes v is still at most the best conductance of the material. With metal islands off the rim v is still at least the worst conductance of the rest. One hole was proved in 2021; several holes and islands were named as open in 2022.
3. **A proof of a bad spot without the shape.** From 1: some spot conducts at most as well as the lowest measured v, some spot at least as well as the highest. Only the order of the contacts is needed. A hole counts as a spot that does not conduct. With wide contacts the second half can fail: in an even sheet they gave v up to 1.17. A poor layer under a contact is not covered. Honest but weak. Even square, 16 contacts, one disc in the middle ([table](../S-0007/creative/scripts/certificate.txt); noise: one random draw, independent errors, kept is what stands by 4 errors; with 1820 readings this still allows a few false alarms in 100):

| Disc: radius, conductance (sheet = 1) | proved without noise | with 3 percent noise |
| --- | --- | --- |
| 0.2, 0.01 | a spot of at most 0.56 | 0.59 |
| 0.1, 0.01 | at most 0.84 | 0.89 |
| 0.1, 0.5 | at most 0.95 | 0.98 |
| 0.05, 0.5 | at most 0.99 | nothing |
| 0.1, metal (100) | a spot of at least 1.23 | 1.20 |

4. **Two surprises that limit it.** In an uneven sheet a better spot can *lower* v (critic 1, a sheet of 4 x 4 blocks, stable on five grids). In a magnetic field with one direction the bound fails (v from 0.58 to 1.47 where the local resistance along the current is 1 everywhere and only the Hall part varies; creative researcher, numbers only).

## What pleccative ideas have to do with it

They led to the question. The equation is their border for three pairings. But every equation "one positive number is the sum of two others" can be written as Q = 0. The theorem owes nothing to a third sign. That is an honest limit of this result for our subject.

## Rival

The rival was one sheet outside the bounds. It was looked for in 10 million exact quartets on five sheets of one kind, 360 sheets and 80 climbs (creative), 420 rough strips and squares (critic 1), 450 strips (orchestrator), 120 sheets (critic 2), and by a [blind rebuild](rebuilder/rebuild.md): from the statement alone, with an own solver and choices written down first, 420 varied sheets and 25,999 discs with closed formulas. None was found. In 15 of the 420 the distance to the bound was on the allowed side but too small for the solver. The test can fail: the same solver reports single resistances outside the bounds in 95 of the 420, and an even sheet with a hole far below m.

The rebuild also gives the first order by hand: for a nearly even sheet v is a mean of the local values with a weight that is never negative. For strong unevenness this is no longer so: making one cell better lowered v for 8 to 36 percent of the cells. So "better spots, larger v" is no proof.

**One false alarm.** The rebuild flagged one sheet by its own frozen rule: a strip with one poor cell far from the contacts, v above M by 6e-9 of the range, 29 times its error estimate. I computed the same sheet with a formula that takes far smaller differences, and with the exact even strip ([flagged_sheet.py](orchestrator/flagged_sheet.py)). On three meshes the distance to M goes to 0 (1e-10, 5e-12, 6e-14); its sign is below what these meshes can settle. The rebuilder found the cause without knowing this: round-off, which its error estimate did not contain. It added a term for it and ran everything again. So the alarm was an error of the solver, larger than its estimate. Such far cells hardly matter, so numbers cannot decide them; the proof does.
 A second rival, "it is trivial, v is a mean", fails by point 4.

## What failed

- My own first road (scattering in a strip) reached only half of the statement ([route.md](orchestrator/route.md)). The creative researcher's coordinates did all of it.
- The first text had an infinite integral, and the adjoint equation was said to obey a maximum principle, which it does not. The lemma on sources and sinks replaced this step.
- The rebuild planned 8 random runs and finished 6; its searches at contrast 10 and 1000 had not come to rest.
- "Islands may not join contacts" was not enough: a metal bar from rim to rim makes the measured value meaningless. Critic 1 found the error, also in its own first text.
- In my check one column had the wrong sign of a difference. It was seen because the check failed, and corrected.

## Limits

Not covered: wide contacts, inner contacts, thick samples, magnetic fields. The proof for jumps uses known estimates (De Giorgi, Nash, Moser; in the form needed here Nittka 2011, read in part, see theorem.md). That the constant is the same for all approximations is read from the proof there, and rests on a theorem in a book we did not open. Two papers of Koon and others (2013, 2014) and one of Tang (2026) were read only as abstracts (Tang treats constant conductance only); before the full texts are read nobody may call the result new. All roles are the same model, so their agreement is worth less than that of different people.

## Next ideas

The bound in a magnetic field after swapping the leads (S-0007). More than four contacts: single quartets do not say everything. Written as finding [the-measured-value-lies-between-worst-and-best-spot](../../findings/the-measured-value-lies-between-worst-and-best-spot.md), `ready: false`.
