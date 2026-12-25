# S-0009 One law for any number of contacts

25 December 2026. Mathematics; all data are invented by our programs. Proof: [proof.md](proof.md). Attacked by critic 1 ([direct attack](critic/attackK.md), [proof](critic/critique_proof.md), [outside facts](critic/critique_sources.md)) and in parts by [critic 2](critic/critique_digger_K.md).

**State of this text: complete. Critic 2 attacked the conclusion ([critique](critic/critique_conclusion.md)); it is repaired. The blind rebuild found no break.**

**Question.** S-0006 says: four contacts on the rim of an uneven sheet give a value v between the worst and the best local conductance. With more contacts one can take every four of them. Is that all, or do many contacts know more together?

## Result

1. **Theorem K.** A flat sheet without holes has local conductance at least 1 everywhere (bounded, jumps allowed). Take n >= 2 different point contacts, on the rim or inside (ideal wide ones that do not touch are covered too: they count as metal in the sheet; critic 2); d_ij is the resistance between two of them. Then the table exp(pi d_ij), with 0 on the diagonal, has exactly one positive eigenvalue; the others are negative or 0. "Everywhere" means up to sets of zero area, and the conductance is the same in all directions. (For true points d_ij is infinite, but the infinite part belongs to each contact alone and does not change the signs.) For a least conductance m in place of 1: the table exp(pi m d_ij).
   Proved by hand: for the rim in [proof.md](proof.md), read by critics 1 and 2; for contacts anywhere in [inner_uneven.md](creative/inner_uneven.md), read by critic 2 and repaired. Not read by an outside expert. For four contacts on the rim it is v >= m of S-0006. For four contacts with some inside there is no fixed order; the law is the triangle inequality for the three products sqrt(L_ij L_kl).
2. **It says more than all quartets together.** Example of critic 2, checked by me at 50 digits ([ring_of_five.txt](orchestrator/ring_of_five.txt)): five resistors 0.3, 0.3, 30, 30, 0.3 in a ring, contacts at the corners. Read as measurements on a sheet, the quartets prove only a spot of at most 1.036. K proves a spot of at most 0.951. Such a sheet exists as nearly as we like: put the ring into a disc and fill the rest with very poor material. Its true worst spot is then near 0, so both numbers are far from the truth, K a little less.
3. **What it adds, as a picture** (creative researcher, by hand). Send one contact to infinity. Then a quartet gives a triangle. For five contacts K says that three triangles at one corner close: their angles must themselves form a triangle on a sphere. So quartets give sizes, and K asks if the pieces fit together. That three angles must close in this way is as old as Euclid (XI.20 to 23); for the six lengths of a tetrahedron see Wirth and Dreiding, Elem. Math. 64, 160 (2009). The use for sheets we found in no source in a few searches.
   *One formula for all n* (digger; checked by me by hand, ordinary linear algebra): with L = exp(pi m d) and any two contacts a, b, put C_kl = (L_ak L_bl + L_bk L_al - L_ab L_kl) / (2 sqrt(L_ak L_bk L_al L_bl)) for k, l among the other n - 2 contacts, so C_kk = 1. K holds exactly if C has no negative eigenvalue; one pair a, b is enough. If all quartets with a and b obey their law, the entries are the cosines of the angles at corner b, with a sent to infinity. What belongs to one contact alone drops out, also a lead or contact resistance that is the same in every reading.
4. **It is one-sided and not sharp for the inside.** Conductance at least 1 is enough, not necessary: in a round sheet of 2, a middle spot of 0.5 breaks the law, for suitable contacts, only from a radius of about 0.53. At the rim it is needed: where the conductance is smooth and below 1 at the rim, four close contacts already break the law. So this part is S-0006. An upper bound (conductance at most M) gives no such law here; we did not study it.
5. **Near an even sheet the condition is known to first order** (creative researcher, by hand; derived a second way by critic 2): the mean of ln(conductance), weighted with |f|^2 (Im z)^2, is >= 0 for every analytic pattern f. For four contacts there is one pattern. In known words: the Toeplitz operator with symbol ln(conductance) on the Bergman space with weight (Im z)^2 has no negative value. For patterns close to the rim the first order can mislead ([prior_art_Q.md](digger/prior_art_Q.md)).
6. **For a laboratory the gain is small** ([angles_page.md](creative/angles_page.md)). On an invented square with a poor disc, strip or crack, the law lowers the proved value "some spot is at most ..." by 0 to 0.016 against quartets. In no case did it find a fault that quartets missed. More contacts help much more than the law does. Its worth is to show what four contacts cannot see.
7. **Contacts inside make the law a weaker test of a sheet.** An even sheet of conductance 1 lies on the border only through its rim contacts (four or more). With at most three of them on the rim it obeys with room to spare (on an even sheet the table is sinh of the hyperbolic distance, [inner_contacts.md](orchestrator/inner_contacts.md)).

## Tests

- **Blind rebuild** ([rebuild.md](rebuilder/rebuild.md)), from the statement for rim contacts alone, own solver and closed formulas: 1500 sheets with conductance at least 1, 4 to 12 contacts, contrast up to 10^6: 1446 obey, 54 unresolved (nearly all with one small good spot), **none breaks the law**. Control with a part below 1: 224 of 335 broken, 4 of these although every four contacts look good. Its first control crashed and was written anew. The nearest approach falls with the contrast, without a sign of a crossing. By hand it found the first order for small contrast again. An even sheet with a hole breaks the law.

- **Beyond quartets** ([beyond_quartets.txt](orchestrator/beyond_quartets.txt)): 5 to 8 contacts, nearly evenly spread, on a sheet with an even middle and an uneven better ring. Control with middle 0.50: of 1200 tables 1000 break the law, and in **72 of them every four contacts look good** (all from 2 of the 12 control sheets, those with the thickest ring; critic 2 repeated them with finer waves). So this test can see what is new in K. Good sheets (middle 1.02, ring 1.4 to 2.6): 1200 of 1200 obey (12 sheets, 100 sets of contacts each). They stay well away from the border (nearest value -0.014).
- **The same nearer to the border** ([beyond_quartets_near.txt](orchestrator/beyond_quartets_near.txt)): middle 1.01, ring 1.05 to 1.30: 1200 of 1200 obey, nearest value -0.00075. Its control (middle 0.90) breaks 1200 of 1200, but never with all quartets good. So this run alone does not show that it could see a breach of the new part.
- **Contacts at the poorest piece of rim** ([aimed.txt](orchestrator/aimed.txt)): six good sheets, 1190 of 1200 obey, 10 unresolved. Control: 454 violations, in 453 of them four of the contacts already break the law. So this test confirms the four-contact part near a poor rim, not more.
- **Critic 1**: one spot on the rim, all orders, 400 cases and 500 climbing steps at 250 digits; small inner spots by hand; contacts crowded at a jump, 1500 cases (sign of the determinant only). None breaks the law.
- **Critic 2**: the central formula of the proof on uneven sheets, own program: zero within about 2e-5 of the largest term.
- **Contacts inside** ([check_inner_uneven.out](critic/check_inner_uneven.out), critic 2, own method): 1468 tables on 12 good sheets, none broken. Control: 113 of 718 broken, 17 of them with at most three contacts on the rim. The creative researcher's search for a break (thousands of cases, climbs) ended on even sheets, the known border.
- **Ring sheets** ([rings.txt](orchestrator/rings.txt)): 150 with conductance at least 1 obey (no positive value above rounding), 60 of 60 poor ones break it.

## Rival

(a) One sheet that breaks it: not found, see above. (b) "It is only S-0006 for each quartet": wrong, point 2. (c) "It is a known theorem": the digger found it nowhere in about 25 searches, neither proved nor disproved. The language is known and very recent (Lorentzian polynomials and triangular hyperfields, Baker, Huh, Kummer, Lorscheid, arXiv:2607.15375, read in part). With printed theorems and S-0006 one gets a weaker law: for five contacts from conductance 1.262 on.

## What has it to do with the pleccative idea?

The border Q = 0 is the border of a triangle: the largest is the sum of the others. For four contacts the law is this triangle; for five it is a triangle again, of angles. As in S-0006 this is a likeness of form. The theorem owes nothing to a third sign.

## What failed

- **Two of my own tests were worth little.** With 24 contacts the true value was near 0 and drowned in the cut-off error; some wrong signs stayed ([grow_conv.txt](orchestrator/grow_conv.txt)). With 5 to 8 contacts anywhere, 6394 of 6400 cases obeyed, but the control found no violation on partly poor sheets either ([few_control.txt](orchestrator/few_control.txt)). A test that cannot fail proves nothing.
- My climbs on ring sheets all ran into the trivial corner of very high conductance.
- The first program of critic 1 "broke" the law in 484 of 3000 cases: rounding.
- **The control of the aimed test reached only the quartets.** Critic 2 repeated it: in 453 of the 454 violations four of the contacts alone already break the law. So the test said almost nothing about what is new in K. The tests "beyond quartets" were made after this; critic 2 repeated the first.
- **"The law belongs to the rim, because all contacts must sit on one circle":** wrong. Only one point of the growth formula runs along the rim; inner contacts are carried along as fixed points.
- **Guess Q is false:** "1/v is at most a weighted mean of 1/conductance". It passed more than 2600 random cases. Then its author found two thin poor lines near two sides of a square: the mean goes to 0, 1/v stays at 2.266 ([ideas10.md](creative/ideas10.md)). Random sheets almost never have long thin lines.
- The first plan of the proof ("the first moment at which the law breaks") had an open step. Following the least value itself made it unnecessary.

## Limits

No holes, no magnetic field, no least conductance below the m that is used. Conductance that depends on direction was checked for rim contacts only. **Reading errors matter:** an even sheet lies on the border of the law. Example with conductance 1.05 and five contacts: an error of 0.01 in each resistance (even sheet of about 1) breaks 74 percent of the tables, 0.001 still 11 percent. The angles suffer most, since errors move them by their square root. The proof uses textbook facts on operators on the circle, and for sheets with jumps the limit of S-0006. All roles are the same model. An outside expert should read Lemma B and step 6. "New" is not claimed: of the three papers named in S-0006 only the abstracts were read.

## Next ideas

What does an upper bound on the conductance give? The link to hyperfields: S-0008 and S-0009 both touch sums that are sets.
