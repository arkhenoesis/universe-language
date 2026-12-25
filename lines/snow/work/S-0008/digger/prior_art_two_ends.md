# S-0008, digger: is "exactly two kinds" already known? Second, deeper search

Marks: [full] read in full, [part] read the parts named, [extract] only what a search showed, [memory] not looked up, [mine] own derivation, **not attacked**, [program] checked by a script in `scripts/`. The search used arXiv (abstracts and titles) and the open web. "Not found" means not found there.

## Answer

1. **(a) for single answers and whole sizes is known.** It is a case of the theorem on ends of groups. Do not call that part new.
2. **(a) for sums that are sets: partly covered.** With finitely many kinds, whole sizes, free order, finite reach, **and a spread of answers below one fixed number for all sums**, it follows from a general theorem of Alvarez Lopez and Candel on spaces that look alike from everywhere (section 1b, the last step is mine). Not found: the case in which the spread grows with what is added, endlessly many kinds, and (K) without a ruler. It is also not simply "the ends theorem for sums that are sets". That wider sentence is false: section 2 gives a world with any number of kinds, free grouping, opposites and (K). There equal kinds do not add. So "equal kinds add" carries the theorem.
3. **(b): not found**, neither the bound 1 nor the rest rule under any name.
4. **sinh(d): not found as a sentence, but it follows in two lines from a theorem in print** (Belton, Guillot, Khare, Putinar, arXiv:2608.22568, September 2026). Cite it, claim nothing.

Suggested wording: *"For groups this is the old theorem that a group with finitely many ends has at most two (Freudenthal, Hopf). A theorem of Alvarez Lopez and Candel also covers several answers, as long as they stay within one fixed distance of each other. For answers that spread more and more we found no source. There the adding of equal kinds is needed."*

## 1. Ends of groups

- **The theorem.** A path connected topological group has at most two ends (Freudenthal). For a finitely generated group the number is 0, 1, 2 or infinite (Hopf). Read in Peschke's survey "The theory of ends" [part: section 1, with the sketch of the proof].
- **The nearest form.** "Ends of large scale groups", arXiv:2109.10280 [part: abstract, the section on the number of ends]. Two statements matter:
  - Theorem: if the number of ends is finite, it is at most 2.
  - Lemma `ActingOnThreeEnds`: of three disjoint "ends pieces", the group can leave at most one in place. In our words: with three kinds, they cannot all keep what is large. This needs no finite number of ends.
- **Translation [mine].** Whole sizes, single answers. The values are a group. (K) says: kind A, moved by any fixed y, changes only at finitely many places. So each kind is one "ends piece", and all moves leave it in place. Three kinds contradict the lemma. So here (a) is a corollary, also for endlessly many kinds (take the group made by A1, B1 and C1 of three kinds). For rational or real sizes I did not check the translation (which sets count as small?).
- **How the usual proof goes.** Take x far out in the third end. Moving by x leaves ends 1 and 2 in place. A path from end 1 to the middle is moved to a path from end 1 to x, so it passes the middle. The same for end 2. Now **undo x**: the middle goes to one place, which would lie in end 1 and in end 2.
- **Where it breaks for sets [mine].** The path part survives if the reach is finite. "Undo x" does not: adding an opposite of x gives back the old value *among others*. N1 closes this gap in another way, with A r' in A r + C s only for r' < r. That lemma uses that equal kinds add. So N1 is a different proof, not a copy.

## 1b. The most dangerous source: spaces that look alike from everywhere

**Theorem (Alvarez Lopez and Candel, "Generic coarse geometry of leaves", arXiv:1406.1746,** theorem on coarse ends [part: the definitions, the theorem, the first half of its proof]). Cordes, Hartnick, Tonic, arXiv:2012.15303 [part] quote it as Thm. 6.39 of the book and use it for approximate groups. *If a space can be moved onto itself, up to fixed errors, so that any point goes to any other, then it has at most two ends or a Cantor set of ends.* (Exact conditions: coarsely quasi-symmetric, coarsely quasi-convex, coarse bounded geometry.) No group is needed. So a star with three or more, finitely many, rays is never such a space.

**What it gives for us [mine].** Take finitely many kinds, whole sizes, free order, finite reach f, and let all members of any x + y lie within one fixed distance D of each other. For each y choose one member of x + y and call it m(x).
- m sends 0 to y.
- Neighbours stay near: A(r+1) + y = A1 + (A r + y). So m(A(r+1)) and m(A r) are at most 2D + f(A1) apart.
- It can be undone up to a fixed error: let y' be opposite to y. Then y + y' holds 0 and has spread at most D, so it lies in the ball of size D around 0. There are finitely many values in it, so x + (y + y') stays within a fixed distance of x.

No constant depends on y. So the star looks alike from everywhere, and there are at most two rays. This is (a) for this case, and with finite reach it also rules out the case "spread below a fixed number" of (b).

**What is left for us:** a spread that grows with y. There the constants depend on y and the theorem says nothing. It cannot say anything, as section 2 shows. (b) lives there too: it allows a spread up to a fixed *share* of what was put in.

## 2. Without "equal kinds add" the theorem is false

**World "the larger one wins" [mine, program `larger_wins`].** Values 0 and (kind, size), any number of kinds from two on, any ordered sizes.
- Different sizes: the larger value alone.
- Same kind, same size: that value.
- Different kinds, same size r: 0, both partners, and every value of size below r.

*Grouping.* Only the values of largest size r matter. Let L be 0 and everything below r.
- One largest value: both ways give it.
- Two largest x, y and a smaller z: if x = y, both ways give x. If not, one way gives x + y. The other gives x, y and L + z, and L + z = L, because L holds partners of z of another kind.
- Three largest: if all are equal, that value. If not, both ways give L and all kinds that are present.

Order is free, 0 changes nothing, every value has opposites. (K) holds: A r + y = A r as soon as r is larger than y. With the ruler of hand_proofs.md nothing moves farther than twice the size of y. [program] 2 to 5 kinds, sizes up to 4 or 5: no failure in up to 9261 triples; the reach is exactly twice.

So this is a world with exactly three ends in which every move leaves the ends in place. For groups that is impossible.

**The same thing is in print, with endlessly many kinds.** Bowler and Su, arXiv:2003.03751 [part: definitions and examples]: the "wedge sum" of hypergroups, and the tropical complex hyperfield (from Viro). Its values are 0 and (direction, size). The larger one wins. Equal values give themselves. Opposite directions of the same size r give 0 and everything up to size r. Other directions of the same size give the shorter arc between them, ends included. It groups freely, each value has exactly one opposite, and (K) holds, since A r + y = A r for r larger than y [the last step is mine]. So a world with (K) and more than two kinds was known. Ours above only shows that any number from two on is possible, also three. Its layer (a + a = a, a + b = {0, a, b}, several opposites) I did not find. [program `names_only`] The layer alone groups freely for 2 to 5 kinds.

**For the finding:** name "equal kinds add" as a condition that is needed, next to (K). This world is a good test case for critics.

## 3. Other names that were asked for

| Name | What I found | Touches (a) or (b)? |
| --- | --- | --- |
| Multivalued groups (Buchstaber, Novikov, Rees) | arXiv:2505.18804 [abstract; word search in the text]: growth of such groups. The word "ends" does not occur. arXiv:2508.04454, 2410.04341 [extract]: order 3 only | no. The number of answers is fixed there, counted with repeats |
| Ends of hypergroups | nothing in arXiv abstracts or on the web | not found |
| Coarse groups (Leitner, Vigolo, arXiv:2203.08591) | [word search only] groups up to a bounded error. No statement on trees or stars seen | bounded error again, so the growing case is outside |
| Approximate groups (Cordes, Hartnick, Tonic, arXiv:2012.15303) | [part] their corollary: 0, 1, 2 or uncountably many ends (finitely generated case) | the theorem for groups up to a bounded error; see 1b |
| Canonical and join hypergroups (Massouros, Mittas, "Fortified join hypergroups", 1996) | [part: sections 1 and 2] | no. One opposite each, by definition. Their "attractive" values have 0 in 0 + x, ours do not |
| Join spaces (Prenowitz) | [extract] sum = segment between two points | the rest rule for *different* kinds is the segment between two points of a star. For equal kinds it is not. This mix was not found |
| Sign and tropical signs (Viro; Bowler, Su) | see section 2 | (K) can hold there, equal kinds do not add |
| Topological hypergroups on a star, medians, signed intervals | one web search each at most, nothing fitting | not found, weakly searched |
| Trees with a continuous group law | arXiv:1910.04589, already in S-0003 | single answers only |

## 4. One line on inner_contacts.md: sinh(d)

**Source.** Belton, Guillot, Khare, Putinar, "Distance preservers for Lobachevsky space", arXiv:2608.22568 [part: introduction, additive representation with its proof]. They describe *all* functions f with f(1) = 1 that, used entry by entry, keep tables of t = cosh d of this kind (diagonal 1, one positive eigenvalue). Theorem `babyadditive`: f(t) = C t^a - (sum of n_s t^(-s)), with a from 0 to 1, all n_s >= 0, C = 1 + sum of n_s.

**From it to sinh d [mine].** sqrt(t^2 - 1) = t - (c1/t + c2/t^3 + ...), all c > 0, sum 1. So f(t) = t + L sqrt(t^2 - 1) = (1 + L) t - L(c1/t + ...) is in their class for every L > 0. Divide by L and let L grow: sinh d has at most one positive eigenvalue. The diagonal is 0, so exactly one.

- Their proof is the same as ours: t^a has one positive eigenvalue, each t^(-s) has no negative one (Bapat and Micchelli).
- sinh d itself is not named there, since f(1) = 1 is asked. I found no other place that names it.
- Their work also covers Monod and Py (powers of cosh d) as a special case.
- [program `sinh_check`] 300 random tables: never more than one positive eigenvalue.
- Not searched: whether anybody used it for contacts on a sheet.

## 5. What I did not do

- Freudenthal's and Hopf's papers were not opened, only the survey and the large scale paper. The number 6.39 is from the quotation, not checked in the printed book.
- MathSciNet and zbMATH were not searched. Older hypergroup papers (Mittas, Corsini, Jantosciak) are badly covered by open search. A known name for the rest rule could hide there.
- Please attack: the translation in section 1, the three steps in section 1b, the grouping proof in section 2, the limit in section 4.
