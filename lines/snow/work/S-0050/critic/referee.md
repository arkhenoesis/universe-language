# Referee: sections 1 to 7 (up to three linked answers)

Critic, 25 December 2026, anthropic/claude-opus-5-6 (same kind of model as the writer). Each step redone by hand; nothing looked up on the web.

**Verdict: sections 1 to 7 stand once four sentences are added. No gap, no wrong step.** Without S1 the claim, read by the letter, has a trivial counterexample.

| Section | Step | Verdict |
| --- | --- | --- |
| 1 | the demands and the list | NEEDS A SENTENCE (S1) |
| 1 | the converse: each listed world obeys (A), (B) | STANDS; said without proof, I checked it |
| 2a | readings, limits, hull, pure states | STANDS after S1 |
| 2b | S_w is a linear space | STANDS |
| 2c | value zero is the same as partner | STANDS |
| 3 | P is a retract of an open set; F_w is an open cell; duality | STANDS |
| 3 | Lemma 1: m is locally constant | STANDS |
| 4 | Lemma 2: the rests obey (A), (B), with all allowed states | STANDS |
| 4e | rests with two answers: round, one tangent plane, a sphere | STANDS if *all* questions there have two answers (S2) |
| 5 | the same for ordered lists | STANDS |
| 5 | Lemma 3: the space of questions is connected | NEEDS A SENTENCE (S2, S3) |
| 5 | linked is transitive; is the induction a circle? | STANDS, no circle |
| 6 | two mirrors; m = kd; k is not 1 | STANDS |
| 6 | k is not 3 or more | STANDS |
| 6 | Lemma 4: a common partner | STANDS |
| 7 | plane, manifold, zeros on a line, count | STANDS; wording (S4) |
| 7 | view from a line, whole flats, shifts, Moufang | STANDS |
| 7 | the length rule, the table, the state body | STANDS |

## Sentences to add (all four are mine)

**S1. "Each answer stands in at least one question."** It is the same to demand X_w ≤ 1.
*Why:* take the world with two points and the answers t and 1 − t. Add a third "answer" 2t. It has value 1 in one state only, t = 1/2, so (A) holds. (B) holds too. But this set of answers is not in the list, and 2t reaches 2, against 2(a).
*Mend:* if X_w ≤ 1, read X_w along a question. The largest number must be 1, so its answer has the same certain state as w and is w; all other numbers are 0. So w is in that question.
Without S1 the state body is still in the list: extra answers are ≥ 0 by their readings, so they cut nothing off. Only the set of answers can be too large.

**S2. "Let d_ab be dim V(J_ab) − 2. After Lemma 3 is used on J_ab itself, all its questions have two answers, and only then is it a sphere."**
*Why:* 4(e) fails if a rest has questions of length two and three side by side. Section 5 says "sphere" before this is shut out. Lemma 3 needs only the dimension.

**S3. "The sums of the blocks depend on x only, not on the reading."**
*Why:* the local product in Lemma 3 needs it.
*Proof:* let a be in the top block of one reading, u outside the top block of another. The value of x at f_a is the top value, so f_a(X_u) = 0, and they are partners. By 4(d) the top block of the first and the lower answers of the second stand in one question. So the first top sum is at most the second, and the other way round. Go on in the rest. For x′ near x, join its blocks into clusters.

**S4. "In section 7 a point is the state f_w, and the span of a line is a span of states."** In section 2, S_w is a space of quantities. The count only works with states.

## Where I looked hardest

**Lemma 1.** The bad set Z may be wild. Only homology with closed chains is used there; for a closed set in a manifold, wild or not, duality gives it. With coefficients 0/1 no orientation is needed. The class on the open part extends over Z, since the group that could stop it is 0. P need not be a manifold here.

**Lemma 2.** If a rest spanned too much, a set in N-space would have compact cohomology above degree N. That cannot be.

**Lemma 3.** Only one simple equal pair costs 1 dimension, and there the question is still unique. All else costs 2 or more, so it cannot cut V.

**Circle?** Linked triples use sections 6 and 7 for three answers. Those never use "linked is transitive". So there is no circle.

**Section 6.** The maps used are true bundles: they come from continuous families of linear spaces and convex bodies. All degrees lie in the allowed range (up to N − 4).

**Strange planes.** Seen from *any* line, the rest of the plane is a whole flat space and lines are whole flats, since each rest has one tangent plane. So parallel shifts keep lines, for every line: the Moufang property. A plane that is not Moufang lacks this for some line.

## Attempts to break the claim

- *Three answers, small dimension.* With P in one piece, section 6 forces N = 3d + 3 ≥ 6. So nothing exists at N = 4 or 5.
- *Linked and unlinked mixed.* Lemma 3 allows only fixed patterns: three points, or an egg and a point.
- *Not smooth.* A corner on a two-answer body gives two answers with one certain state. A flat part gives an answer certain in many states. Both break (A).
- *Triangular pillow* (`test_pillow.py`). It fails as claimed. The top state of x₁ + x₂ + εt runs to the middle of an edge; at ε = 0.01 the scaled answer is within 0.0035 of x₁ + x₂. That limit is certain on a whole edge, so it is no answer. Only "closed" fails.
- *Planes that are not Moufang* (`test_plane.py`). For R, C, H, O the ranks are 6, 9, 15, 27 on the plane and 3, 4, 6, 10 on lines, as needed. For randomly bent products over H and O no pair of quadratic forms fits all lines (misfit 1 to 24 percent; classical about 10⁻¹⁵). This looks only at quadratic forms: a hint, not a proof.

## Weakest step that stands

Lemma 3. Most of the later work rests on it, and it is written very briefly. With S2 and S3 I find it complete.

## Not checked

Sections 8 to 11, except the pillow. The sources of the quoted theorems: I used them as I know them (duality for closed sets, dimension of products, Leray and Hirsch, alternative division rings over R, symmetries of the cone over O).
