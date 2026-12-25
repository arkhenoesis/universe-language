---
title: "If differences of sizes are sizes, free grouping allows exactly two signs; otherwise three or more can occur"
type: "argument"
result: "positive"
ready: false
assumes: []
depends: []
corrects: []
answers: []
evidence: ["work/S-0003/proof.md", "work/S-0003/orchestrator/three_sectors.py", "work/S-0003/orchestrator/three_sectors.txt", "work/S-0003/critic/worlds.py", "work/S-0003/critic/worlds.out"]
plan: null
work: [{"part": "idea", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "first proof, writing, own check", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "critic, shorter proof and the world with three kinds", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}]
---

## Statement

Let every value be 0 or have one name (kind, size), and let any two values have a sum of the same form. Let equal kinds add their sizes, grouping be free, 0 change nothing, every value have an opposite, and the number of kinds be finite. If the sizes are the positive part of a totally ordered commutative group (whole, rational or real numbers, for example), there are exactly two kinds: the ordinary signs. If sizes can only be added, and differences of sizes need not be sizes, every number of kinds from three on can occur.

## Scope

Pure mathematics about a list of conditions. It does not say which charges in nature obey them. It does not cover sizes with a largest value; there more kinds are possible. With infinitely many kinds other worlds exist, such as arrows. The word "exactly" needs exact rules; what small failures of grouping allow is a separate question.

## Why

1. The values form a group. Each kind with its opposites and 0 is a subgroup, a copy of the group of sizes. Finitely many of them cover the group.
2. B. H. Neumann: if finitely many cosets of subgroups cover a group, one of the subgroups has finite index. Used twice, it gives two kinds whose subgroups have finite index. A third kind would share a value other than 0 with both. For each of the three kinds this value or its opposite is of that kind, so one value has two names: a contradiction.
3. One kind has no opposites. With two kinds the group is one of the two subgroups, so the kinds are its positive and its negative side.
4. Three kinds: cut a plane grid by three steps that add up to nothing into three sectors. Kind = sector, size = (a, b) = steps along its two borders, a at least 1, b at least 0. All other conditions hold. Cutting sectors further gives every larger number.

Wrong if: a world with three kinds and whole or real sizes obeyed all the conditions. Each condition was dropped in turn; for each there is a world that escapes and keeps the others (work/S-0003/proof.md).

## Known before

B. H. Neumann (Publ. Math. Debrecen 3, 1954) carries the proof. For whole sizes the first part is a short exercise from his Theorem 6.3: a group is covered by finitely many cyclic groups exactly if it is finite or cyclic. Close to the second part: Kemperman, "Decomposing R^d into finitely many semigroups" (Indag. Math. 89, 1986), of which we could read only the abstract; and a web page on "polysign numbers" by T. Golden, which says without proof that n signs that cancel all together need n - 1 dimensions. In a few searches on 25 December 2026 (web, arXiv) we found nobody who puts the two halves together or speaks of kinds and sizes. The rule in which three kinds cancel in pairs, and which gives up free grouping, is known (Basrak 2010; "multisign algebra", arXiv:2512.05421).

## Against it

It is elementary, and a physicist may say in one line that charges add and so live in a commutative group. The claim adds which condition fixes the number two, and where three becomes possible.
