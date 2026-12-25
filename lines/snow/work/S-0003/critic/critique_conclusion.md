# Critic 2 on the conclusion of S-0003

25 December 2026. Written by: anthropic/claude-opus-5-6. Read: record.md, proof.md, worker/stability.md, critic 1's text on stability, the digger's list, both findings.
Own programs: `sets_cutoff.py` (finite tables of set-valued sums, every table covered by a SAT solver, 50 s), `arrows_small_effects.py` (arrows turned to the nearest of n directions). Outputs beside them.

**Verdict.** The proofs stand. Two short forms are false as worded, because the ruler (the distance between values) was left out. The parity result is true but nearly free of charge; I would make it a paragraph of the first finding.

## Must repair

**1. Point 3 of the record, and the changed sentence in the first finding, are contradicted by point 6 of the same record.**
Sentences: "Say adding y never moves x by more than K times the size of y. Then with three or more kinds some triple fails by at least 2/(2 + 2K + K^2) of its total size." And in the finding: "small failures do not open a door for a third kind as long as small things have small effects".
Counterexample: arrows in a plane, turned to the nearest of n directions. Equal kinds add, there are n kinds, for even n every value has an opposite. Adding y moves x by at most 2|y|: the sum x + y is at most |y| away from the line of x, so turning it to the nearest line costs at most |y| more. So K = 2, and point 3 would demand a failure of 1/5. The failure is at most 4 pi/n: below 0.1 for n = 128. Found: 0.085 (n = 128), 0.016 (n = 512). Small things have small effects here, and the door to many kinds is wide open.
The theorem is true on a star only: the distance of two values of different kinds is the sum of their sizes. The stability text says so; the record and the finding do not.
Words for the record: "Let two values of different kinds be as far apart as the sum of their sizes (kinds are strangers), let equal kinds add, and let adding y, on either side, never move x by more than K times the size of y. Then for three or more kinds the worst failure is at least 2/(2 + 2K + K^2) of the total size." Then: "If kinds can be neighbours this is false, see 6."
Words for the finding: "Small failures of grouping do not open a door for a third kind if different kinds are strangers (distance = sum of the sizes) and small things have small effects; if kinds can be neighbours, like directions, they do (record, points 3 and 6)."

**2. Point 5 lacks two conditions.**
Sentence: "for three or more kinds without neighbours it is the only rule in which nothing moves another thing by more than its own size."
(a) "Equal kinds add" is needed. The rule "different kinds as in the pleccative rule, of two equal kinds the larger stays" also moves nothing by more than its own size (checked, no exception). So the pleccative rule is not the only one.
(b) "Without neighbours" must be the distance of point 1 here. With the ordinary distance in a plane, plain adding of arrows has the property too.
Words: "If equal kinds add and different kinds are strangers (distance = sum of the sizes), it is the only rule for two things in which neither moves the other by more than its own size. For two kinds this gives the ordinary signs."

**3. Point 2: "Many answers do not help" and "with ordinary sizes a third sign needs a fourth" say too much.**
They do help: with one answer only two kinds are possible, with several answers four, six and so on. And "ordinary sizes" are in point 1 whole, rational and real numbers; for real sizes point 2 has no proof (the record says so itself under Limits).
Words: "Many answers help only in pairs." and "In short: with whole or rational sizes and one opposite each, a third sign needs a fourth."

**4. The title of the parity finding leaves out the condition that is open.**
It reads as if it held for all sizes. Words: "With whole or rational sizes and exactly one opposite each, a finite number of kinds is even, also when sums are sets".

## Should repair

**5. "Grouping is free" is not defined for sets.** Add to the statement: "(x + y) + z means all values that lie in u + z for some u in x + y; x + (y + z) in the same way; free grouping means that the two sets are equal. 0 + x and x + 0 are the one value x." With this the statement is complete, and the proof follows in every step.

**6. Is the parity finding worth its own file? I say no.** What carries it is already in the conditions: unique opposites on both sides are a pairing of the values, and equal kinds adding to one value forbids that a kind is its own partner. The one step left, that the partner kind does not depend on the size, is close to the ordinary rule "the opposite of a sum is the sum of the opposites", which is standard for canonical hypergroups and polygroups. For sums where only opposites give a set, Bowler and Su say more (which worlds there are), and also for real sizes. What stays is a good warning to a reader who hopes that sets rescue three signs. That is one paragraph in the first finding ("If a sum may have several answers ..."), with the proof in proof.md. Leave the statement of the first finding as it is. It would earn its own file if real sizes were settled, or the question under "Next ideas" (how open must a sum be for three kinds?).

**7. "On the average the two rules are equal (0.037)."** The average over what? The output has 0.0374 and 0.0371, for one way to draw kinds and sizes. Words: "For random kinds and sizes both fail by about 0.037 on the average."

**8. Point 4, "is not the best rule with three kinds":** add "in its worst triple, for kinds that are strangers". "Fails by at most 1/2" is right.

## Remarks

**9. Kim (arXiv:2602.21207).** The abstract also says that the *sign layer* (three signs without sizes) has a canonical hypergroup around it. This does not touch the finding, which needs sizes that add, but "which fits" tells only half. Words: "For the signs alone, without sizes, the abstract names such a structure."

**10. Bowler and Su.** I read their Theorem 1.6: a ranked stack of pieces, each the Krasner hypergroup, the sign hypergroup or a group. The digger's use of it is right. Their hypergroups also have reversibility (x in y + z gives y in x - z), so "with our conditions" should read "with our conditions added to theirs". Their Lemma 3.1 proves that a stack of any number of pairs groups freely; cite it for "every even number occurs", since our computer check covers three layers and small sizes only.

**11. Point 1, "if sizes are ordinary numbers".** The three sectors also have ordinary numbers as sizes (a + b times root two). The condition is "if differences of sizes are sizes". The next sentences say so; the bold line does not.

## The check by computer: finite tables

Three kinds, whole sizes, all totals up to N, sums are sets. Asked: free grouping inside the table, at most one opposite each, and an opposite for every value of size at most M.

| Sizes in x + y | N | Result for three kinds |
| --- | --- | --- |
| at most the two sizes together | 2 | none |
| the same | 3, 4, 5 | **tables exist** (M = 2) |
| the same | 6, 7, 8 | none, even for M = 1 |
| anything up to N; a grouping that leaves the table is not judged | 2 | none |
| the same | 3, 4, 5, 6 | **tables exist** (M = 2, 2, 4, 4) |

So cut-off tables do allow three kinds, but in the first setting only very small ones. They escape at the very step of the proof: at N = 4 the opposite of A1 is B2, of A2 it is C1, of B1 it is C2. The kind of the opposite changes with the size, and the triple that would forbid it lies outside the table. This agrees with the finding, which speaks of all whole sizes. Do not support the finding with "no small table exists". Controls: two kinds (N to 7) and four kinds (N to 5) pass at every N; three kinds pass when opposites need not be unique (N = 4, 5).
The same pattern (each kind cut in two parts, the six parts matched in a ring) is one that a world with *real* sizes might have. Counting parts does not exclude it. So "no example, no proof" is the right sentence there.

## Known under another name?

Four web searches and one search of arXiv abstracts (canonical hypergroup, polygroup, quasicanonical hypergroup; three signs with sizes; groups cut into finitely many semigroups; Bowler and Su). I read titles and extracts, not the papers, apart from parts of Bowler and Su. Nobody found who states the parity. The words to use are "canonical hypergroup" (not commutative: "polygroup"); unique opposites belong to the definition.

## What I checked and found right

- The four steps of the parity proof, with the definition of point 5, for whole and rational sizes; two-sided opposites are used in step 2 and stated.
- The example with several opposites (different kinds give everything).
- The bound 2/(2 + 2K + K^2) on a star, by own recalculation. 1/2 for the half rule and 2/3 for the pleccative rule: read in critic 1's output, not run again by me.
- The new sentence on trees in the first finding fits the digger's list (I did not read that paper).

## S-0006, the new text

Finding: nothing is too strong any more.
Record: one phrase. "Ends on the allowed side" is true, but the last value (6e-14) is smaller than its change from the mesh before (5e-12), and it is itself the difference of two parts of 2e-11 that nearly cancel. So the sign is not settled by numbers, and "takes no small difference of large numbers" is a little too good. Words: "goes to 0 (1e-10, 5e-12, 6e-14); its sign is below what these meshes can settle". That the alarm of 6e-9 was a solver error is shown.
