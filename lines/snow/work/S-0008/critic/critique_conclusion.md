# Critic 2 on the conclusion of S-0008

25 December 2026. Written by: anthropic/claude-opus-5-6. Attacked: [record.md](../record.md) and the finding three-signs-need-sums-that-are-wide-open.md, against N1, N3, N5, N7, N8 of [hand_proofs.md](../worker/hand_proofs.md). Runs: [check_conclusion.py](check_conclusion.py), [check_conclusion.out](check_conclusion.out); for S-0009 [beyond_check.py](../../S-0009/critic/beyond_check.py), [beyond_check.out](../../S-0009/critic/beyond_check.out).

**Verdict.** The theorem stands. I went through N3 (a) to (e) and the lemma line by line as a second reader and found no gap. The words around it claim more than it says in three places, and Statement O is false as printed.

## Must repair

**1. Record, Statement O is false as it is written.** "Each answer has a chance; grouping keeps the chances; no answer is larger than the total; every value can cancel. Then there are at most two kinds." Plain arrows in a plane obey all of this: kind = direction, size = length, one sure answer. They have endlessly many kinds. Missing: finitely many kinds, whole sizes, free order, finite lists of answers, and "equal kinds surely add". And **all** hand results (N5, N7, N8) are for *exactly three* kinds. Four or more are untouched: three of four kinds are not a world of their own, since their sums may hold the fourth.
Words: "Finitely many kinds, whole sizes, equal kinds surely add, free order, finite lists of answers with chances, grouping keeps the chances, no answer is larger than the total, every value can cancel. Statement O: then there are at most two kinds. Not settled. All that follows is for exactly three kinds; for four or more we have nothing."

**2. Record, "In plain words": a picture of one rule is told as a law.** "A third sign is possible, but then some meetings *must* be able to end in almost anything between the two partners. Who lives there ... cannot keep accounts." N3 gives *two* answers far apart in *some* sums. It says nothing about what lies between. "Cannot keep accounts" is false for three kinds in general. Example, for every whole number m >= 2:

> Different kinds: A r + B s = all values of any kind with size at most r + s that leave the same remainder as r + s when divided by m (0 has size 0). Equal kinds add.

Grouping, by hand: if not all three kinds are equal, both ways give all values up to the total with the right remainder, because one member of the inner sum has the full size and a kind different from the third value. Every value has an opposite. So three kinds live, and the remainder of the total is kept exactly: an account. With m = 1000, A1 + B1 is of size 2 for sure. Computer: 3 and 4 kinds, m = 2, 3, 5, 7, sizes to 5, no failure. (m = 2 is close to the digger's parity rule, prior_art_open_sums.md, 3g.) Its openness is 2, not 1. The last sentence in brackets does not heal the word "must".
Words: "A third sign is possible, but then in some sums two possible answers lie as far apart as all that was put in, or nearly so. In the simplest such world (point 3) a meeting can end in any part of one partner; there one can say what is impossible, but keep no accounts. Other worlds with three signs can keep a part of the accounts, for example odd and even."

**3. Finding, the rule: "any part of one of the two" must include the whole.** A reader takes "part" as less than the whole. Then the rule is wrong: A1 + B1 = {0}, so A1 + (A1 + B1) = {A1}, but (A1 + A1) + B1 = {0, A1}. (1224 of 2197 triples fail.) And the distance r + s needs the whole. Words: "two different kinds give 0, or any part of one of the two, the whole included. Example: A3 + B2 can be 0, A1, A2, A3, B1 or B2." The same in point 3 of the record.

## Should repair

**4. Why, point 2, is not the proof.** "One could be traded for the other": nothing is traded in (b), and the lemma called "no trading of names" is another step. Words: "So each kind has only one opposite kind. Suppose A and C are both opposite to B. Add to a large A a B and the C that cancels it: the sum must still hold A. But B alone made A smaller. So C made it grow back: A can take in C without getting smaller. In the same way C can take in A. Then one sum of A and C holds both a full A and a full C, which lie as far apart as all that was put in."

**5. Why, point 3, leaves out the main step, the lemma.** It says "must absorb" and gives no reason. Four and more kinds need: A must not come back under a third name E. Words: "If A plus C could be some E, and E could turn back into A, then A + E would have to lie near twice A and also near twice E. These two are as far apart as both allowed errors together, so the spread would again reach 1." The rest of point 3 is a true picture of (e). Point 1 is a true picture of (a), but gives no reason for "stays A": "since a slightly smaller A is one of the answers, and all other kinds and 0 are too far from it".

**6. Why, point 4:** true if not all three values are of one kind (else there is one answer). It states the result, it gives no reason. Add: "if two of the three are of one kind, their sizes add up in both ways; for three different kinds both ways give the parts of all three."

**7. Finding, Scope: "Two conditions are needed."** One reads: only these two. Opposites and free grouping are needed too (S-0003: a higher kind that swallows the lower; the larger one wins and loses the size of the smaller). Both have three kinds with single answers. And "with a spread as small as one likes" is less than what is true: without "equal kinds add" the spread can be 0. Sort the whole numbers without 0 into three endless lists; kind = list, size = place (S-0003, table, line 2). The worlds of critic 1 show more only if one also asks that large things keep their kind. Words: "Free grouping, opposites, 'equal kinds add' and 'finitely many' are all needed: without any one of them there are worlds with three or more kinds and single answers. Whether free order is needed we do not know." The same in record, point 5: add "even with single answers; and if what is large keeps its kind, still with an openness as small as you like".

**8. Finding, Statement: the distance to 0 is not given,** and 0 is one of the answers. Add: "the distance of a value from 0 is its size". "For every number of kinds": write "every finite number of kinds from three on". "Whole or rational" belongs to the bound; the rule also works for real sizes. All other conditions are there: non-empty, grouping, order, opposite, "for every number below 1 some sum". The bound is claimed as reached only by the rule, which is right.

**9. Title.** It drops the condition that carries everything. Words: "If equal signs add and grouping is free, three or more signs need sums whose answers lie almost as far apart as all that was put in".

**10. Against it: "a world in which a meeting can end in anything is no arithmetic at all. That is the point".** Same mistake as in 2. Words: "a world in which two answers can lie so far apart is hardly an arithmetic. That is the point: ..."

**11. Record, point 1: conditions missing.** N1 needs (a) that the difference of two different sizes is a size; (b) the condition for x + y **and** y + x, since free order is not assumed here. "For each fixed y": and for each kind of x. The rest is complete. Also the Question: S-0003 needs *finitely many kinds*; without it arrows are a counterexample to the sentence.

**12. Record, odds, sentence by sentence.**
- "Every such world keeps one number per kind on the average": empty as it stands, since 0, 0, 0 always works. Add "not all 0". "Like a charge": add "but two kinds that cancel can both have a plus (+9 and +8)". This stands only under "What failed".
- "If each kind has its poles at its own place", "simple poles", "curve": never explained. One sentence: "The values can be read as functions on a curve; a pole is a place where a function becomes endless."
- "Two of one sign against one": conditions are there. Add "none 0".
- "Three simple poles": add "at three different places".
- "Open: the numbers all of one sign, or one of them 0": this is what is left *under the conditions of N7*. Also open: curves in several pieces, a corner at the point where all are 1, and four or more kinds.
- "Equal rights", "larger products", "C swallows": right. The swallowing world has a value that cannot cancel, as said.

**13. Rival: the credit in the record is shorter than the accepted words.** "For several answers within one fixed distance it follows from a printed theorem": add "with whole sizes, finitely many kinds and finite reach". The finding has the last two; add "whole sizes" there. The step uses the star of whole sizes as a tree. Otherwise the finding follows critic 1's words, and does not write "new". A lay reader does not know what "ends" are: add "(ends = separate directions to infinity)".

## Remarks

**14. For a stranger.** The finding uses "sign" in the title, "kind" in the text and "name" for the pair (kind, size). Say once "kind (sign)". The example in point 3 above would help most. S-0003 is not repeated without need. One link is missing: S-0003 says "more is possible, but only in pairs" (one opposite per value); here odd numbers live, because a value has many opposites. A reader of both will see a contradiction. One sentence is enough.
**15. "Wrong if: a world with three kinds"** is narrower than the claim. Write "with three or more, but finitely many, kinds".
**16. State.** The record says a changed method "is in test". The files now show the known planted tests passed and 12 of 12 unseen tables found. Bring this up to date when the run ends. The evidence file hand_proofs.md also holds N9 (open) and N7, N8 (odds). Say in the finding that N3 and "The bound is reached" are meant.

## The two runs of S-0009 (beyond quartets)

**The first run does what I asked.** I repeated the control with its seed: 72 tables again. With 144 waves in place of 96, all 72 still break the law while every four contacts obey (smallest breach 1.8e-4, nearest quartet -2.4e-4). So they are no cut-off error. **But all 72 come from 2 of the 12 control sheets,** those with the thickest ring (45 and 27), and 70 of the 72 have 7 or 8 contacts. Write: "72 tables, from 2 of 12 sheets". Likewise "1200 of 1200" are 12 sheets with 100 contact sets each, not 1200 sheets; the two good runs together are 24 sheets.
**The second run is described honestly.** It says itself that it could not see the new part. So "2400 good tables obey" must not be put beside the 72 as if one control served both: 1200 have a control that reaches the new part, 1200 do not.
