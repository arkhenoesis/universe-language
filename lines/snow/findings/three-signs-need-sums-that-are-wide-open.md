---
title: "If equal signs add and grouping is free, three or more, but finitely many, signs that can all cancel need sums whose answers lie almost as far apart as all that was put in"
type: "argument"
result: "positive"
ready: false
assumes: []
depends: []
corrects: []
answers: []
evidence: ["work/S-0008/worker/hand_proofs.md", "work/S-0008/record.md", "work/S-0008/critic/critique.md", "work/S-0008/critic/critique_new.md", "work/S-0008/critic/critique_two_ends.md", "work/S-0008/critic/critique_digger.md", "work/S-0008/critic/critique_conclusion.md", "work/S-0008/orchestrator/own_check.md", "work/S-0008/orchestrator/rest_rule.py", "work/S-0008/orchestrator/rest_rule.txt", "work/S-0008/digger/prior_art_open_sums.md", "work/S-0008/digger/prior_art_two_ends.md", "work/S-0032/critic/own_findings.md", "work/S-0032/orchestrator/repeat.txt"]
plan: null
work: [{"part": "proofs", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "question, own checks, writing", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "critics, repairs, worlds without adding", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "search of the literature", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}]
---

## Statement

Every value is 0 or has a kind (a sign) and a size. There are finitely many kinds, and the sizes are whole or rational numbers. A sum is a set of answers, not empty. Equal kinds add their sizes to one answer, grouping and order are free, 0 changes nothing, and every value has an opposite, that is, a value whose sum with it contains 0. The distance of a value from 0 is its size; the distance of two values is the sum of their sizes if the kinds differ, and the difference if they are equal.

If there are three or more kinds, then for every number below 1 some sum x + y has two answers whose distance is larger than this share of |x| + |y|. This bound 1 is reached, for every finite number of kinds from three on, by the rule: two different kinds give 0, or any part of one of the two, the whole included. Example: A3 + B2 can be 0, A1, A2, A3, B1 or B2. With two kinds single answers are enough: the ordinary signs.

## Scope

Pure mathematics about a list of conditions; it does not say that nature has such sums. Real sizes are open for the bound. Free grouping, opposites, "equal kinds add" and "finitely many" are all needed: without any one of them there are worlds with three or more kinds and single answers. Whether free order is needed we do not know. The bound speaks about the widest sums, not about each sum, and it says nothing about what lies between the two far answers. Some worlds with three signs keep a part of the accounts, for example odd and even. Proved by hand (N3 and "The bound is reached" in hand_proofs.md; the other sections are about other questions); not yet read by an outside expert.

## Why

Suppose every spread stays below a share w < 1 of what was put in. Write A, C, E for kinds.

1. Add to a large A one of its opposites. A slightly smaller A is one of the answers, and all other kinds and 0 are too far from it. So all answers are A, and all are smaller. If one were as large as before, one could add the opposite again and again, and the spread would come near to 1.
2. So each kind has only one opposite kind. Suppose A and C are both opposite to B. Add to a large A a B and the C that cancels it: the sum must still hold A. But B alone made A smaller. So C made it grow back: A can take in C without getting smaller. In the same way C can take in A. Then one sum of A and C holds both a full A and a full C, which lie as far apart as all that was put in. So three kinds are excluded, and every odd number.
3. For four and more kinds: if A plus C could be some third E, and E could turn back into A, then A + E would have to lie near twice A and also near twice E. These two are as far apart as both allowed errors together, so the spread would again reach 1. So A must take in some of another pair without getting smaller. Repeating this makes sums that hold a fixed value many times over, and also values that grow much faster. The spread would have no bound.
4. The rule that reaches the bound groups freely. If two of three values are of one kind, their sizes add up in both ways; for three different kinds both ways give 0 and the parts of all three.

Wrong if: a world with three or more, but finitely many, kinds obeys all conditions and all its spreads stay below a share smaller than 1.

Our finding on sizes with differences says: with single answers there are exactly two kinds; with several answers, but exactly one opposite for each value, kinds come only in pairs. Here a value may have many opposites, so odd numbers of kinds are possible too.

## Known before

For single answers and whole sizes, "at most two kinds" follows from B. H. Neumann 1954 (see our finding on sizes). If what is large keeps its kind, it is also a case of the old theorem on ends of groups (ends = separate directions to infinity; Freudenthal, Hopf; in the form used here arXiv:2109.10280, Lemma 9.8, read in part). For several answers within one fixed distance, with whole sizes, finitely many kinds and limited reach, it follows with a short step of ours from a theorem of Álvarez López and Candel (arXiv:1406.1746, Theorem 6.39, read in part). Worlds with many kinds in which the larger one wins are known (Viro, arXiv:1006.3034; Bowler and Su, arXiv:2003.03751; both read in part); there equal kinds do not add. We found no source for a spread that grows with what is added, for the bound 1, or for the rule that reaches it. We searched open pages only; older papers on hypergroups are badly covered.

## Against it

Openness 1 is a worst case, and it depends on the chosen distance. For sizes alone, without kinds, we have it only in some cases. One may also say: a world in which two answers can lie so far apart is hardly an arithmetic. That is the point: this is the price of a third sign if one insists on free grouping and on equal kinds that add.
