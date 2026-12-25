# Critique of orchestrator/inner_contacts.md

25 December 2026. Critic 1. Written by: anthropic/claude-opus-5-6. Check: [check_inner.py](check_inner.py), [check_inner.out](check_inner.out).

**Verdict: complete.** Every line was redone by hand. Four small additions, then one line gives more than the text claims.

| Line | Verdict |
| --- | --- |
| G = source + mirror source | right. An inner source needs a sink spread over the disc; it adds (|z|^2+|w|^2)/(4 pi), which is a part of one contact alone. Say it |
| P = |z-w| |1 - z w*| | right; on the rim it becomes |z-w|^2, the old case |
| sinh(d/2), cosh(d/2), P = sinh(d)/2 | right for curvature -1, after division by (1-|z|^2)(1-|w|^2) |
| t = X0 Y0 - x.y has one positive eigenvalue | right (one plus, two minus) |
| sinh d = t - sum of c_k t^(1-2k) | right. c = 1/2, 1/8, 1/16, ...; they add up to 1, so the series also holds on the diagonal t = 1 and gives P_ii = 0 there. **This is needed. Say it** |
| 1/t^p has no negative eigenvalue | right, since |x.y| < X0 Y0. Products of such kernels entry by entry stay such (Schur); name it |
| one positive minus non-negative | right (at most one) |
| at least one | needs at least two different contacts |
| rim contacts as limits | right, if the limit is taken in P itself, not in sinh(d): the divided factors blow up at the rim, P does not |

"Even sheet without holes ... Map the sheet to the unit disc": fine for one-piece sheets without holes.

## Two free extensions

1. **Every constant conductance s >= 1.** The table is then P^(1/s) entry by entry. A table with zero diagonal, positive entries and one positive eigenvalue is, up to one factor per contact, |X_i - X_j|^2 for points X on a sphere. Its powers between 0 and 1 are again such tables (Schoenberg). So the law holds for s >= 1. Checked for s = 1 to 20: no break in 60 tables each. For s = 0.95 and 0.6 it breaks.
2. **"Open: the same for uneven sheets": one inner contact is not open.** Take conductance >= 1 as in Theorem K, any rim contacts and **one** inner contact o. In the proof of K the coordinates start at an inner point; choose this o. A source at o with the sink spread evenly in w has the whole rim at one level. So, with the normalisation of the proof, G(o,x) is the same for all rim points x, and the row of o in P is constant, c > 0. For weights a_0 on o and a_x on the rim the form is
   2 c a_0 (sum a_x) + sum a_x a_y P_xy.
   On all weights with sum a_x = 0 it is <= 0, by the proof of K. These weights miss only one dimension. So there is at most one positive eigenvalue. QED
   *Limit:* written for smooth conductance, constant near o. For rough sheets one must add that G between an inner point and the rim converges too; S-0006 speaks of rim contacts.
   **Open is: two or more inner contacts on an uneven sheet.** Correct the last lines of the note.

## Words I would accept

"On a sheet of constant conductance at least 1, without holes, the table has exactly one positive eigenvalue for any two or more different point contacts, inside or on the rim. For uneven smooth sheets with conductance at least 1 it holds for rim contacts and at most one inner contact." The proof is short and uses only known facts; do not call it new without a search.
