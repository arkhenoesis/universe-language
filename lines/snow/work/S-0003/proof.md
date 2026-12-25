# How many signs can a world have? (third version)

25 December 2026. Idea: creative researcher (S-0002). First proof: orchestrator ([kept](orchestrator/proof_v1_attacked.md)). This shorter proof and the world with three kinds: critic 1 ([critique](critic/critique.md)). Checked line by line by the orchestrator. The third version repairs the sentences around the proof after a [second attack](../S-0004/critic/critique.md).

## The world

A **set of sizes** P is given in which sizes can be added. Values are 0 and pairs (k, r): a **kind** k and a size r in P. Different pairs are different values. There is one operation +, for any two values.

- (0) **Differences are sizes.** P is the positive part of a totally ordered commutative group other than {0}. So of two different sizes one is always the other plus a size. Whole, rational, real and dyadic numbers all obey this.
- (1) **One kind at a time.** Every value, so every sum, is 0 or exactly one pair.
- (2) **Equal kinds add.** (k, r) + (k, s) = (k, r + s).
- (3) **Free grouping,** and 0 changes nothing.
- (4) **Everything can be cancelled.** For each x there is a y with x + y = 0.
- (5) **Finitely many kinds,** at least one.

**Theorem.** Then there are exactly two kinds, and the values are the ordered group of sizes with its sign: kind 1 is the positive side, kind 2 the negative side. (The unit of size for kind 2 may differ: with real sizes (2, r) can stand for -2r. With whole sizes it cannot.)

**Proof.** By (3) and (4) the values form a group G. For a kind k let H_k be all (k, r), their opposites, and 0. By (0) and (2) this is a subgroup, a copy of the group that belongs to P. It is infinite. By (1) and (5) G is the union of the finitely many H_k.

Fact used (B. H. Neumann 1954): if a group is the union of finitely many cosets of subgroups, one of these subgroups has finite index.

*At most two.* By the fact some H_1 has finite index in G. The opposites of kind 1 are not of kind 1, since (1, r) + (1, s) is never 0. So they lie in the other H_l, and with them all of H_1. By the fact, inside H_1, some H_2 meets H_1 in finite index, so H_2 has finite index in G too. Suppose there is a third kind. Then H_3 meets both H_1 and H_2 in finite index. H_3 is infinite, so there is a value x other than 0 in all three. For each of the three kinds, x or its opposite is of that kind. Three kinds, two choices: one of x and its opposite has two kinds. That contradicts (1).

*Not one,* because one kind has no opposites, against (4).

*What two look like.* G is the union of H_1 and H_2. A group is never the union of two smaller subgroups, so G is one of them, say H_1. Kind 1 is its positive side, and the rest, the negative side, is kind 2. QED

## The door for a third kind: sizes that can only be added

Condition (0) cannot be dropped. Take a grid in a plane with three steps u_0, u_1, u_2 that add up to nothing. Each point other than 0 lies in exactly one of three sectors, and is a steps along one border and b along the next, a >= 1, b >= 0. Kind = sector, size = (a, b), sizes add part by part. Conditions (1) to (5) hold, and order is free. Cutting sectors in two gives any number of kinds from three on. The size can even be written as one number, a + b times root two. But then not all differences are sizes: root two minus one is none.

So under (1) to (5): **if the difference of two sizes is always a size, there are exactly two signs. If sizes can only be added, any finite number of kinds from three on can occur.** In simple book-keeping three colours that cancel together are of the second sort.

## Each condition is needed

| Dropped | A world that escapes and keeps the others |
| --- | --- |
| (0) | the three sectors above |
| (1) | the four kinds red, anti-red, green, anti-green, where a sum may hold red and green side by side |
| (2) | the whole numbers with their nonzero members sorted into three endless lists, size = place in the list (the names then mean nothing) |
| (3) | the pleccative rule, any finite number of kinds from three on |
| (4) | one kind alone; or a higher kind that swallows the lower |
| (5) | arrows in a plane, kind = direction, size = length |

## Sums with several answers

Let x + y be a non-empty set of values. (x + y) + z means all values that lie in u + z for some u in x + y; x + (y + z) in the same way; free grouping means that the two sets are equal. x + 0 and 0 + x are the one value x. Equal kinds give the one value with the added size. Sizes are all positive whole or all positive rational numbers. Each x has exactly one y with 0 in x + y, and this is also the only one with 0 in y + x.

**Then the kinds come in pairs, so a finite number of kinds is even.** (Digger; attacked by critics 1 and 2.)

1. Let (l, t) be the opposite of (k, 1). Then (k, 2) + (l, 2t) = (k, 1) + [(k, 1) + (l, t)] + (l, t). This contains (k, 1) + 0 + (l, t), and so 0. Opposites are unique, so the opposite of (k, 2) is (l, 2t). The same for every whole size, and for rational sizes by common multiples. So l does not depend on the size. Call it k'.
2. "Opposite" is meant on both sides, so k'' = k.
3. k' is not k, because (k, r) + (k, s) is the one value (k, r + s), not 0. QED

Every even number occurs: a stack of pairs, where the higher pair wins and opposites give 0 and everything below (Bowler and Su, Lemma 3.1). If a value may have several opposites, three kinds are possible: let different kinds give the set of all values. For real sizes the kind of the opposite might change with the size; no example, no proof. In the three sectors above it does change with the size, and there three kinds live.

## What it does not say

- That a third kind cannot cancel *in pairs* under free grouping needs only one line and none of (0), (1), (2), (5): if a + b = 0 and a + c = 0 with b + a = 0, then b = b + (a + c) = (b + a) + c = c. The theorem says more: no third kind of any sort.
- It says nothing about things that wrap round, where sizes have a largest value. There p + 1 kinds are possible for any prime p.
- For whole sizes it is a short exercise from a known fact on groups covered by finitely many cyclic groups. The content is the list of conditions and the place where three becomes possible.
- About nature it says: if a size whose differences are sizes, and a label from a finite list, name every charge, any two charges join to one such charge, grouping is free and all can be cancelled, then the label is an ordinary sign. That charges behave so is an observation, not a consequence.
