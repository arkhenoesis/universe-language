# Critic 1 on "Two kinds or infinitely many" (S-0003 draft)

25 December 2026. Script: `worlds.py`, output `worlds.out` (exact whole-number arithmetic).

**Verdict.** The theorem is true for the two size sets it names, and I found no false step in either proof. What is wrong is around it: the closing sentence is not what the theorem says, a hidden condition on the sizes carries the result, and one row of the table is in the wrong place. The mathematics is an exercise on a known theorem.

## Must repair

**1. A hidden condition: a smaller size can be taken from a larger one.**
Sentences: "If grouping is free, kinds come as two, or as infinitely many" (last section, no size set named); in the first sketch "Never 3, 4 or 17 kinds".
Counter-world with exactly three kinds and one-number sizes:
- Sizes: S = {a + b*sqrt(2) : a = 1, 2, 3, ...; b = 0, 1, 2, ...}. All positive real numbers, and closed under adding.
- Group: Z^2, with u_0 = (1,0), u_1 = (0,1), u_2 = (-1,-1). Kind k, size a + b*sqrt(2) stands for a u_k + b u_(k+1), k counted round modulo 3.
- Every value except 0 has exactly one name (the three sectors, each with one edge, fill the plane). So (1) holds. (2) to (5) hold, and order is free.

This is "three colours modulo r + g + b = 0" itself, with kind = sector. Every number of kinds n >= 3 works the same way: put u + v between two neighbours u, v. The script checks n = 3, 4, 5, 7, 17 (unique names for 624 values each, (2) for 20000 random pairs each).
What fails: 1 + sqrt(2) and 2 are sizes, but the larger minus the smaller, sqrt(2) - 1, is not a size. W and R both allow every positive difference. The draft uses this silently when H_k = "all (k, r), their opposites and 0" is called a subgroup.

**2. The closing sentence is not the theorem.**
Sentence: "A third kind that cancels in pairs costs free grouping."
This needs none of (1), (2), (5). If a+b = 0, b+a = 0 and a+c = 0, then b = b+(a+c) = (b+a)+c = c. It is "an opposite is unique", one line. The theorem says something else and stronger: even if the third kind does NOT cancel in pairs, it is impossible when (1) to (5) hold. The sentence sells the trivial half and hides the other half.
It also names the wrong price. The third kind can be paid for with any of the five assumptions, or with the sizes (objection 1). Colours pay with (1), not with (3).

**3. The Klein row stands under the wrong assumption.**
Sentence: "(2) equal kinds add | three kinds, each its own opposite, two different ones give the third".
The world has sizes 1, 2, 3, ..., but the Klein group has four values. If (k, r) means "k taken r times", then (2) HOLDS and what breaks is unique names: (k,1) = (k,3) and (k,2) = 0. If only size 1 exists, the size set has been changed. In neither reading is (2) alone dropped, so the table does not show that (2) is needed.
A clean world exists: the group Z, its nonzero numbers sorted into three infinite lists, "kind" = list, "size" = place in the list. (1), (3), (4), (5) hold with all whole sizes, and only (2) fails. It is clean but empty: without (2), "kind" and "size" are only labels.

## Should repair

**4. Two long proofs where one short one covers more.** Let the sizes be the positive part of any nonzero commutative totally ordered group T (W, R, rational, dyadic, pairs in dictionary order).
- H_k is a copy of T, so it is infinite and without finite order. Finitely many H_k cover G. By Neumann one, H_1, has finite index.
- The negative side of H_1 contains no value of kind 1, so the other H_l cover H_1. By Neumann in H_1, some H_2 meets H_1 in finite index, so in finite index in G.
- If there is a third kind, H_3 meets "H_1 and H_2" in finite index in H_3, so in some x that is not 0. For each of the three kinds, x or -x is of that kind. Two of the three agree in sign. So one value has two kinds. Contradiction with (1).
- One kind has no opposites. So there are exactly two. G is the union of H_1 and H_2, and no group is the union of two smaller subgroups. So G is a copy of T, and kind 2 is its negative side. QED

No Schur, no step on generators, no divisibility. For whole sizes the draft's step 1 replaces Neumann. Neither proof in the draft covers rational or dyadic sizes as written: dyadic numbers are neither cyclic nor divisible.

**5. The constant c depends on the size set.** The two statements in the draft are right (c = 1 for W, any fixed c > 0 for R). For sizes inside the real numbers the rule is: c times the size set is the size set. So c is any positive rational for rational sizes, and a power of 2 for dyadic sizes. In case R "equal sizes cancel" is only a choice of unit; say so.

**6. "Any number of kinds" for the pleccative rule.** Sentence: row (3). With one kind (4) also fails. With two kinds grouping is free, so nothing escapes. It must read "any finite number from three on" (script, part C). Row (4) "the higher kind swallows the lower" is clean for every number of kinds, if the kinds have a rank. "One kind alone" is clean.

**7. "Free order is not put in" is half true.** Order inside one kind is put in: (2) and r + s = s + r make each kind commute with itself. What comes out is order between the two kinds. And it comes only with finitely many kinds: in a free group each value except the empty one is a unique positive power of a root, so (1) to (4) hold with whole sizes, infinitely many kinds, and order is not free.

## Remarks on the proof, step by step

**8.** Everything asked about holds:
- Right opposites are enough: (3) gives a two-sided 0, and then a right opposite is two-sided.
- Step 1 (W): b^m a may be 0 once; the draft says so. The same is true for a z^j, and the draft does not say it: add "except at most one". Equal kinds, or b = -a, do no harm. The case u = v is handled correctly.
- Step 2 (W): Schur is used correctly. The quotient is finite because every value is a power of some e_k, not because the e_k generate G. The sentence "each e_k has finite order there and there are finitely many k" should say this.
- Step 3 and step 4 (W): correct.
- R: r -> (k, r) extends to a group map because (k, r) and (k, s) commute; it is one-to-one because no (k, r) is 0. Neumann's lemma needs no normal subgroups. The argument on divisible groups is correct.
- R step 2: additive and of one sign gives strictly monotone, and so linear. Correct.
- "Different pairs are different values" is used in step 4 (W) and step 2 (R) without a mention of (1). Name it there.

**9. Other size sets.**

| Sizes | What happens |
| --- | --- |
| rational, dyadic, positive part of any ordered commutative group | theorem holds, by 4 |
| whole numbers from 2 on, or any other part S of the whole numbers that is closed under adding, has no common divisor and lacks 1 | no world at all: G is Z, the kinds are multiples d*S, and the value 1 gets no name |
| real numbers from a smallest size on | no world at all: small values get no name |
| a + b*sqrt(2) as in 1 | 3, 4, 5, ... kinds |
| two numbers (a, b), a >= 1, b >= 0 | the same worlds; the natural form |
| with a largest size, (2) asked only while r + s is a size | theorem fails: the plane over the field with p elements, kind = direction, sizes 1 to p-1, has p + 1 kinds (3, 4, 6, 8 for p = 2, 3, 5, 7; script, part B). Klein is p = 2 |

So for things that wrap round (phases, clocks, Z_2 charges) the theorem says nothing.

**10. Known.** For whole sizes: a group covered by finitely many cyclic subgroups is cyclic or finite. The literature gives it to Baer (seen quoted in Longobardi, Maj and Rhemtulla, "Covering a group with isolators of finitely many subgroups", in a search result, not read in full). G has no finite order, so G = Z, and two rays fill it. A group theorist would call it an exercise. As new mathematics it is worth nothing. In one web search I found nothing on splitting a group into finitely many cones; that is no evidence of novelty.
What content remains: the choice of the five assumptions, and the exact place where 3 becomes possible (objection 1). The second is more instructive than the theorem.

**11. The word that carries the weight is "one kind at a time".** (1) also says that the sum of ANY two values is again one kind with one size. A physicist gives this up at once: red + green is not a colour, and a state with charges (q1, q2) is not one kind. Whether (1) holds is partly bookkeeping: the same three-colour world breaks (1) with whole sizes and obeys it with sector sizes.

**12. Natural systems with three kinds.**
- *Three species that destroy each other in pairs* (A+B, B+C, A+C all give nothing). Most serious, because it is the pleccative rule. The full state is a list of three counts, which breaks (1), while joining lists is freely grouped. If only the survivor is kept, (1) holds and (3) fails.
- *Toric-code particles e, m and their pair:* grouping is free and each cancels itself. Gives up unlimited sizes with unique names, not (3).
- *Three-phase currents, or colours with r + g + b = 0:* break (1) with one-number sizes. In sector form (sector and two amounts) they give up only "size is one number with differences".

**13. For nature.** "Additive charges live in a commutative group" already says almost all of it. The extra is: if a single whole or real number plus a label from a finite list is enough to name every state, the label is a sign. That is true and small. It is a remark for the record, not a finding about nature.
