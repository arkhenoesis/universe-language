# Critic 2 on the conclusion of S-0009

25 December 2026. Written by: anthropic/claude-opus-5-6. Attacked: record.md and the finding many-contacts-on-a-sheet-obey-one-law.md. Read as a second reader: proof.md, steps 5 and 6 and Lemma B.
Own programs: `scope_check.py` (what breaks the law on an even sheet), `aimed_quartets.py` (the aimed test again with the same seeds, one count added). Outputs beside them.
The blind rebuild was running; I did not look at its results.

**Verdict.** The theorem and the reading of the ring stand. No line in step 6 or Lemma B fails. Two things must change: the list of what a broken table proves, and the weight given to the aimed test, which could not see the new part of the law.

## Must repair

**1. The aimed test has no control for what is new.**
Sentences: "Control: 454 violations on five sheets with a rim partly below 1" and "Only the aimed test counts."
I repeated the run (all numbers come out the same) and asked for each violation whether four of its contacts alone already break the law. **They do in 453 of 454.** 138 of the violations have only four contacts anyway. The one case left was judged without an error estimate. So the control shows that the program sees a breach of S-0006. It does not show that it would see a breach of K where all quartets are good. By the record's own rule ("A test that cannot fail proves nothing") the test says little about five and more contacts beyond quartets.
Also: about a third of the sets have four contacts, where K is S-0006.
Words: "Control: 454 violations; in 453 of them four of the contacts already break the law. So this test confirms the four-contact part near a poor rim. A test aimed at tables whose quartets are all good is still missing." And in "What failed": "The aimed test is better, but its control reaches only the quartets."
A fair control would be a sheet like the ring of five: strips with a poor filling. There the program must find a violation with good quartets.

**2. The list in the Scope of the finding is not right.**
Sentence: "a table that breaks it proves a spot below m, or a hole, or contacts that are not small or not on the rim."
- *Wide contacts on the rim cannot break it.* An ideal wide contact is a piece of metal at the rim. The sheet with this piece is again a sheet without holes with conductance at least m, and the lead is a point on its rim. So the law holds for it, by the theorem and a limit. Checked: even sheet, 1800 tables with 4 to 6 wide contacts covering up to 99 percent of the rim, none broken. So "not small" should go, and the law is better than the text says: ideal contacts on the rim may be wide. (A contact that touches over a wide stretch through a poor layer is not covered.)
- *A hole does break it:* even sheet of conductance 1 with a round hole of radius 0.1, 0.3 or 0.6: all 4500 tables broken. Right.
- *Contacts inside:* on an even sheet none of 12,000 tables broke. For uneven sheets we have neither proof nor example. So say "not covered", not that they are a cause.
- *Missing, and the most common cause: reading errors.* On an even sheet of 1.05, five contacts, an error of 0.01/m in each resistance breaks 74 percent of the tables; an error of 0.001/m still 11 percent. For a sheet of 1.2 it is 26 and 2 percent.
- *Also missing:* a magnetic field, a thick sample or two layers, contacts or a sheet that do not obey Ohm's law.
Words: "A table that breaks it by more than the reading errors shows that at least one condition fails: some spot is below m, or there is a hole, or the sheet is not one thin layer, or there is a magnetic field, or a contact is not an ideal one on the rim. Reading errors matter: near the border small ones are enough to break the table. Ideal contacts on the rim may also be wide: they count as metal in the sheet."
Then the Statement may stay with point contacts, and the Scope adds the wide ones.

## Should repair

**3. "Stronger than all quartets together": honest, but say why it is about sheets.**
Two halves are needed. (a) K for n contacts contains K for each four: a part of a table with one positive eigenvalue has at most one. (b) There is a *sheet*, not only a table, where all quartets pass and K fails: put the ring of five into a disc and fill the rest with very poor material. With a poor enough filling its tables come as near to the ring as we like. Such a sheet has spots far below 1, so nothing contradicts K.
Then add the honest size: in this sheet the filling conducts almost nothing, so the true worst spot is near 0. The quartets say "at most 1.036", K says "at most 0.951". Both are far from the truth; K is a little nearer.
Words for the finding, after "together": "(there are sheets whose quartets all pass for m = 1 and whose five-contact table does not)".

**4. "At the rim it is needed: a piece of smooth rim below 1 always breaks the law for some close contacts."** True. Four close, equally spaced contacts are enough: the table is like |i-j|^(2k) with k > 1, and 4^k > 3^k + 1. So here already a quartet breaks it, and K adds nothing. Add: "already four close contacts, so this is S-0006". Say "conductance smooth and below 1 there". And for the inner spot: "breaks the law, for suitable contacts, only from a radius of about 0.53".

**5. "Proved": what must stand beside it.** The record has "by hand, read by one critic, not by an outside expert". In the finding this comes only under "Against it", and one support is missing. The step to jumps and to conductance exactly m uses S-0006 ("Rough sigma"), our own result, which nobody outside has read. "Follow by a limit" hides it.
Words for the end of Why 5: "follow by a limit that is proved in our finding on four contacts." And one line under the Statement: "Proved by hand; not yet read by an outside expert."

**6. Why, point 3.** It says what the proof does. One link is missing: why the sum helps. Words: "An exact formula gives its rate of change: the least value itself, plus a sum of the same form taken at new weights, plus a term proportional to the least value. The form at any weights is not below the least value times their size. So a negative least value can fall at most at a rate proportional to itself. It starts at 0 or above, so it never gets below 0."
Point 4: write "In this proof the least value exists only if ...". That the inside needs conductance above 1 is a need of the proof, not of the law (record, point 4).
Point 1: the sheet is first made smooth and even near one inner point. Say "after smoothing".

**7. Result 5, "Near an even sheet the exact condition is known".** It is the condition to *first order*. The creative researcher's own second-order result (ideas10) shows that near the rim the second order is not small against the first. Words: "To first order in the unevenness the condition is known ... For patterns close to the rim the first order can mislead."

**8. Critic 1's 1500 cases at a jump** test only the sign of the determinant, that is, whether the number of positive eigenvalues is odd or even. Critic 1 says so. The record says "None breaks the law". Add "(sign of the determinant only)".

## Remarks

**9. Numbers against the files.** Right: 1190, 10, 454, five sheets; 6394 of 6400 and the control with 0; 400, 500, 1500, 484 of 3000; 150 and 60 of 60; 0.53; 2.266; more than 2600 (419 + 2200); 2e-5; 1.036 and 0.951. For the 150 ring sheets the nearest value is 2e-16, at the level of rounding; "obey" means "no positive value above rounding".

**10. The likeness to the pleccative border** is said modestly enough. "The theorem owes nothing to a third sign" is the right sentence and must stay. Weaker is the last line of "Next ideas": "S-0008 and S-0009 meet in the same family of sums that are sets". The rule that S-0008 found ("a rest of one partner") is not one of the triangle sums. Words: "both touch sums that are sets".

**11. For a user:** a constant resistance in a lead or a contact drops out if it is the same in every reading. This is worth a sentence, because d_ij as measured always contains it.

## Second reading: steps 5, 6 and Lemma B

I followed each line by hand. **None fails.**
- *Lemma B (i).* With Q = P*(N - B*B)P the difference is B*QB up to smoothing; Q has negative order; (1/4 + 1/4)||Ba||^2 is taken off, one half stays. ||Ba||_{-7/2} <= C||a||_{-4}, because B has order below -1/2. ||a||_{-3/2} <= C||Ba|| + ..., because the parametrix has order below 3/2. Right.
- *(ii) and the smooth minimiser.* a in H^-4 gives the right side of (4) in H^4, so a in H^1, then the right side in H^9, so a in H^6. Lam is bounded, so the constants are uniform. Right.
- *Signs in step 6.* From (3) with N = -P the last term is +2 times the integral of T c (Pa)', and (4) makes it -2 Lam times the integral. Since Lam < 0, <b,Nb> >= Lam ||b||^2 gives a lower bound with max T. Right.
- *Lipschitz, touching from above, Gronwall:* right. The minimiser may be taken at each level on its own.
- *Two small wordings.* "2 pi Lam max T . 2 pi C": C bounds the *square* of the norm; say so. Step 3: from "H^-m into L2" and "L2 into H^m" interpolation gives H^(-m/2) into H^(m/2); since m is free, the claim holds.
My reading does not count as an outside one: same model.

## Added later: the two new pieces in results 3 and 5

Files: [pair_formula.py](pair_formula.py), [pair_formula.out](pair_formula.out), [pair_noise.py](pair_noise.py), [pair_noise.out](pair_noise.out).

**The formula is right.** Taking the block of a and b out of L leaves -(2/L_ab) D C D with positive D; the block itself has one positive and one negative eigenvalue. So L has one positive eigenvalue exactly if C has no negative one, for every n >= 4 and for every single pair a, b. No division by zero can happen, since all L_ij with i, j different are positive. A factor that belongs to one contact cancels. Computer: 1920 tables with K among about 6000 with 4 to 9 contacts, 116,874 pairs, no disagreement. Ring of five at 50 digits: angles 77.92, 154.61, 154.61 (contact 3 at infinity, corner 5) and 37.03, 37.03, 77.92 (contact 1, corner 2); least eigenvalue of C -0.177 and -0.029. Both agree with ideas9.

**12. Should repair: the formula in the record is not complete.** It does not say what k and l are, nor what the angles are if a quartet is broken. Words: "for k, l among the other n - 2 contacts (so C_kk = 1). ... K holds exactly if C has no negative eigenvalue; one pair a, b is enough. If all quartets with a and b obey their law, the entries lie between -1 and 1 and are the cosines of the angles at corner b, with a sent to infinity." For a least conductance m: L = exp(pi m d).

**13. Should repair: the credit is too young.** "That three angles must close in this way is known (Wirth and Dreiding 2009)" reads as if it were a result of 2009. That three plane angles form a corner exactly if any two exceed the third and the sum is below 360 degrees is Euclid, Elements XI, 20, 21 and 23. Wirth and Dreiding use it for six edge lengths of a tetrahedron, and they themselves point to Menger. I saw only their abstract and introduction; the lemma I know from the digger. Words: "That three angles must close in this way is as old as Euclid (XI.20-23); for six lengths of a tetrahedron see Wirth and Dreiding 2009." In the flat border case the sum may be 360 and two angles may equal the third; K allows this, the two sources ask for strict signs.

**14. Remark: do not call the angles a handy test for nearly even sheets.** On an even sheet all these angles are exactly 0 or 180 degrees: the even sheet lies on the border. Small reading errors move angles by their square root. Even sheet of resistance 1, six contacts: an error of 0.001 in each d gives angles that are off by typically 5.6 degrees, half of the entries leave -1..1, and 99.9 % of the tables break the law. So a broken C means something only beyond the reading error. This belongs with the reading errors of point 2.

**15. Result 5: the operator is named rightly, "exact" still needs "to first order" (point 7).** I derived it a second way. On an even half-plane sheet L_ij = (x_i - x_j)^2. Its table is zero on weights v with sum v = sum v x = sum v x^2 = 0 (n - 3 of them: one for four contacts, as the record says). For sigma = 1 + h the first change there is

    v' (dL) v = -(8/pi) * integral of h (Im z)^2 |F|^2 ,   F(z) = sum v_i / (z - x_i) ,

and F falls like z^-4 just because of the three sums. K needs this to be <= 0 for all v, so the integral must be >= 0. Computer, three uneven sheets, six contacts: both sides agree to 12 digits or better. This is the Toeplitz operator with symbol h = ln(conductance) (to first order the same) on the Bergman space with weight (Im z)^2. Two limits to write: (a) it is first order only; for a given sheet ">= 0" is what is left when the unevenness goes to zero, not a test for a real one; (b) "no negative value" and not "positive", since the even sheet itself gives 0. Words: "Near an even sheet the condition is known to first order: ... In known words: the Toeplitz operator with symbol ln(conductance) on the Bergman space with weight (Im z)^2 has no negative value." With point 15 "not attacked" may become "attacked by critic 2, first order only".
