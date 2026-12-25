# Critic 2 on S-0008/digger/prior_art_open_sums.md

25 December 2026. Written by: anthropic/claude-opus-5-6. Attacked: 1 (Kim), 3a, 3e, 3f with `smallest_open_sum.py`, and whether digger and worker contradict each other. Not attacked: section 2, the worker's Theorems 1 and 2.
Own program: `check_digger.py`, output `check_digger.out` (45 s; own encoding of the search, Kim's rule typed in again from the paper).

| Part | Verdict |
| --- | --- |
| 1, Kim | **right**, number and rule. One detail of the source is wrong ("version 2") |
| 3a, complex numbers | **right**, but the headline in "Answer 2" is wider than the proof. A shorter reason covers all fields |
| 3e, equal sizes only | **complete** as stated. One condition can go, and then more follows by hand |
| 3f, search | **encoding right**, results repeated. "Impossible" carries over to whole worlds, under conditions the text does not all name |
| Digger against worker | **no contradiction** |

## Must repair

**1. Answer 4 leaves out the conditions.**
Sentence: "with three interchangeable kinds and whole sizes, all sizes of equal parity must be able to cancel, tested up to total 8."
The program also demands (a) that no answer is larger than the total, and (b) that any two different kinds of equal size can cancel. Section 3f says so; the answer, which will be quoted, does not. (a) is not harmless: in the step that forces unequal cancelling, the size of the helper is limited only by (a). Whether (3,1) is forced without (a) is open, and a cut-off table cannot decide it.
Words: "With three interchangeable kinds, whole sizes, free order, no answer larger than the total, and cancelling at equal sizes, every pair of sizes of equal parity must be able to cancel (computer, totals up to 8)."

## Should repair

**2. Answer 2: "Quotients of the plane do not give three kinds with ordinary sizes".**
3a proves it only if kinds and sizes also fit the *multiplication*: the quotient without 0 must be, as a group, (finite set of kinds) x (positive numbers). Say so: "if kinds and sizes multiply".
The proof is right: a quotient of a divisible group is divisible, and a finite divisible group has one element. It is enough that the sizes form a subgroup with finitely many cosets; a direct product is not needed.

**3. A shorter reason for 3a that is not tied to the complex numbers.** Divide any field by a subgroup of its multiplication. Let the kinds form a group with an odd number of members and the sizes be the positive numbers. The class of -1 has square 1. An odd group has no such kind but the neutral one, and the positive numbers have no such size but 1. So the class of -1 is 1, and each value is its own opposite. Then 0 is in x + x, and equal kinds do not add to one value. So no field gives three kinds (or 5, 7, ...) of our sort in this way. For the complex numbers 3a says more: there not even two kinds occur.

**4. 3e: the condition "opposition is a relation between kinds" is not needed, also for real sizes.** As it stands, a reader may think that real sizes escape by changing partners with the size (that was the open point in S-0003). They do not. Proof with only: three kinds, equal kinds add, free grouping and order, every value has an opposite, opposites have equal sizes.
> Fix a size r. At this size one kind c has two opposites a and b (three kinds, each has a partner of another kind). By adding, 0 is in a_nr + c_nr for every whole n. As in 3e there is x in a_r + c_r with a_r in x + b_r, and x is not 0. x is not b_t, since b_t + b_r is b_(t+r). Choose n with nr > t and put s = nr - t.
> If x = a_t: add a_s. Then a_nr is in a_(r+s) + c_r. Add c_nr: 0 is in a_(r+s) + c_(r+nr).
> If x = c_t: add c_s. Then c_nr is in a_r + c_(r+s). Add a_nr: 0 is in a_(r+nr) + c_(r+s).
> In both the sizes differ by t. Contradiction.

**5. This gives more than the tables, by hand.** Suppose sizes that cancel never differ by more than some D. If 0 is in a_r + b_s, then 0 is in a_nr + b_ns, so n|r - s| <= D for every n, so r = s, and point 4 applies. So: **with three kinds the difference of cancelling sizes has no bound**, for whole, rational and real sizes, and without the condition on the total. The program's "difference at most 1", "at most 2" are special cases. (The text of 3f may then drop them.) For a bound on the *ratio* this trick says nothing: there the tables remain (at most 2: impossible at total 4; at most 3: impossible at total 6 for interchangeable kinds, open for kinds that differ).

**6. "For four or more kinds ... that case is open" is too wide.**
- Four kinds with equal sizes only are *possible*: two pairs, one stacked on the other (S-0003).
- If one of four kinds has two opposite kinds, it is impossible for whole sizes with no answer above the total: every way to choose partners contains a star or a path of four, and both fail at total 4 (own search).
- Five kinds, a-c, b-c, d-e: a table exists up to total 4. This says nothing about a whole world.
Words: "For four kinds two separate pairs work. Whether a kind can have two opposite kinds is open from five kinds on, and for four kinds without the condition on the total."

## Remarks

**7. Kim.** I read the abstract, Definitions 2.10, 2.12 and 3.14, sections 4.1 and 4.2, and Theorem 6.21. The digger's rule is the paper's, word for word. My own program: 6859 triples, 2268 differ, 864 have nothing in common; the same numbers for six sizes that are not whole. So the counts do not depend on the grid.
- To say beside it: 6859 includes triples with 0. Without 0 it is 2268 of 5832.
- "Failing types: +-L" hides the order: + with L in the middle and - never fails; + - L always fails. The paper contradicts itself here: its Lemma 4.2 says that grouping at a triple does not depend on the order, section 4.2 says that it does. Section 4.2 is right.
- arXiv shows version 1 only (4 January 2026). "Version 2" should go.
- The theorem on the helper is given rightly (Theorem 6.21).

**8. "Fewest answers"** in `smallest_open_sum.txt` counts classes of answers under change of kinds and order, not answers. Say so in the output or do not quote "fewest".

**9. 3d, "ratio between 1/2 and 2":** the output shows 0.714 to 2.000, because sizes stop at 8 on one side. The limits 1/2 and 2 are right by hand.

## The search: what is really asserted

- For every three values with total at most N, and every answer w up to that total, w is in the one grouping exactly if it is in the other. No grouping is skipped.
- With "no answer above the total" every value in between is inside the table. So nothing at the cut is left unjudged. This is the good setting of my S-0003 check, not the wide one.
- Any whole world of this sort gives such a table when it is cut at N. So **"impossible" carries over to whole worlds**, if these hold: whole sizes, equal kinds add to one value, every sum non-empty, no answer above the total, the named kinds cancel at equal sizes, and (where used) interchangeable kinds. For fractions it does not carry over, since answers may lie off the grid; the text says this for real sizes, and it is true for rational sizes too.
- "Possible" says only "up to N". The text says so.
- Free order is built in. It is not needed for the results on differences: without it I get the same totals (4, 4 and 6).
- The short cut (x, y, z) or (z, y, x) is allowed because order is free. "0 at equal sizes" is asked only where the total fits; this is weaker, so "impossible" stays safe.
- Test of the digger's program: three of its "yes" tables were checked by brute force (270 to 540 triples): no failure, no empty sum. An empty condition gives "no", as it must.
- Repeated with my own encoding: differences 0, 1, 2 for "a-c and b-c" and for "all pairs"; forced (3,1), (4,2), (5,1); not forced (2,1), (4,1), (3,2) up to total 6. Not repeated: total 8.

## Digger against worker

No contradiction found.
- Worker, Theorem 2, also starts from one kind with two opposite kinds, and uses the same helper as 3e. The worker allows any ratio of cancelling sizes and gets openness at least 1; the digger fixes the ratio 1 and gets "impossible". The second is a special case where more is true.
- "A rest of one partner" lets all sizes cancel, so it obeys the digger's forced pairs and point 5. The parity rule and "every value up to the total" have openness 2 for equal sizes, above the worker's least value 1. Different aims (fewest cancelling pairs, or smallest spread), not different facts.
- One sentence sounds like a clash. Digger: "they cancel then says almost nothing about the sizes". Worker: "This sum still says something: never a third kind, never more than was put in of a kind." Both are right: the first speaks of 0 among the answers, the second of the other answers. Put them side by side.
- Kinds: the worker's Theorem 2 and the digger's 3e and 3f are for *exactly* three kinds. Do not write "three or more" there. Theorem 1 is for any number.
- Both need "no answer above the total" for their tables, and neither needs it for the hand proofs.
