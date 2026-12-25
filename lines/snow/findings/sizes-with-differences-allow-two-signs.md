---
title: "Finitely many signs that add, group freely and can all cancel are exactly two if differences of sizes are sizes; for some other sizes three or more can occur"
type: "argument"
result: "positive"
ready: false
assumes: []
depends: []
corrects: []
answers: []
evidence: ["work/S-0003/proof.md", "work/S-0003/orchestrator/three_sectors.py", "work/S-0003/orchestrator/three_sectors.txt", "work/S-0003/critic/worlds.py", "work/S-0003/critic/worlds.out", "work/S-0003/record.md", "work/S-0003/worker/stability.md", "work/S-0003/critic/critique_stability.md", "work/S-0003/critic/critique_conclusion.md", "work/S-0008/digger/prior_art_two_ends.md", "work/S-0032/critic/own_findings.md", "work/S-0032/orchestrator/repeat.txt"]
plan: null
work: [{"part": "idea", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "first proof, writing, own check", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "critic, shorter proof and the world with three kinds", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}]
---

## Statement

Let every value be 0 or have one name (kind, size), and let any two values have a sum of the same form. Let equal kinds add their sizes, grouping be free, 0 change nothing, every value have an opposite, and the number of kinds be finite. If the sizes are the positive part of a totally ordered commutative group (whole, rational or real numbers, for example), there are exactly two kinds: the ordinary signs. If sizes can only be added, and differences of sizes need not be sizes, every number of kinds from three on can occur for some such sizes (pairs of whole numbers), but not for all: with the sizes 2, 3, 4, ... no such world exists.

## Scope

Pure mathematics about a list of conditions. It does not say which charges in nature obey them. It does not cover sizes with a largest value; there more kinds are possible. With infinitely many kinds other worlds exist, such as arrows. The word "exactly" needs exact rules; small failures do not open a door for a third kind if different kinds are strangers (distance = sum of the sizes) and small things have small effects; if kinds can be neighbours, like directions, they do (work/S-0003/record.md, points 3 and 6).

If a sum may have several answers, more is possible, but only in pairs: with whole or rational sizes, equal kinds adding to one value and exactly one opposite for each value, a finite number of kinds is even (work/S-0003/proof.md, "Sums with several answers"). Real sizes are open there.

## Why

1. The values form a group. Each kind with its opposites and 0 is a subgroup, a copy of the group of sizes. Finitely many of them cover the group.
2. B. H. Neumann: if finitely many cosets of subgroups cover a group, one of the subgroups has finite index. Used twice, it gives two kinds whose subgroups have finite index. A third kind would share a value other than 0 with both. For each of the three kinds this value or its opposite is of that kind, so one value has two names: a contradiction.
3. One kind has no opposites. With two kinds the group is one of the two subgroups, so the kinds are its positive and its negative side.
4. Three kinds: cut a plane grid by three steps that add up to nothing into three sectors. Kind = sector, size = (a, b) = steps along its two borders, a at least 1, b at least 0. All other conditions hold. Cutting sectors further gives every larger number.
5. Sizes 2, 3, 4, ...: in the group each kind consists of the multiples 2g, 3g, ... of one step g. The step itself must have a name, so it is a multiple (2 or more) of the step of another kind, and so on. With finitely many kinds this comes back to the start: g is a larger multiple of itself, so two sizes of one kind would be the same value. A contradiction.

Wrong if: a world with three kinds and whole or real sizes obeyed all the conditions. That equal kinds add is needed: if instead the larger value simply wins, any number of kinds from two on is possible when sums may have several answers (work/S-0008/digger/prior_art_two_ends.md, section 2). Each condition was dropped in turn; for each there is a world that escapes and keeps the others (work/S-0003/proof.md).

## Known before

A lemma of B. H. Neumann carries the proof (J. London Math. Soc. 29, 236, 1954; known to us as quoted in his Publ. Math. Debrecen 3, 227, 1954). For whole sizes the first part is a short exercise from Theorem 6.3 of the second paper: a group is covered by finitely many cyclic groups exactly if it is finite or cyclic. The same picture is behind an old theorem on the ends of groups (Freudenthal, Hopf; in a wide form in arXiv:2109.10280, read in part): a group with finitely many "ends", directions to infinity, has at most two. For sums that are sets: Bowler and Su, arXiv:2003.03751 (read in part), classify the case where only opposites give a set. Close to the second part: Kemperman, "Decomposing R^d into finitely many semigroups" (Indag. Math. 89, 1986), of which we could read only the abstract; and a web page on "polysign numbers" by T. Golden (read in an archived copy of 11 April 2021), which says without proof that two signs give a line and that n signs that cancel all together need n - 1 dimensions. In a few searches on 25 December 2026 (web, arXiv) we found nobody who proves the two halves together or speaks of kinds and sizes. A tree with a continuous group law is a line (arXiv:1910.04589, read in part), which is near to the first part for real sizes. The rule in which three kinds cancel in pairs, and which gives up free grouping, is known (Basrak 2010; "multisign algebra", arXiv:2512.05421).

## Against it

It is elementary, and a physicist may say in one line that charges add and so live in a commutative group. The claim adds which condition fixes the number two, and where three becomes possible.
