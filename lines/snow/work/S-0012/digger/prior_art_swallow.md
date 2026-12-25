> **Correction, same day, after the second search.** For whole numbers with one answer per sum, the case of one third sign **is in print**: Abu-Ghazalh, PhD thesis, St Andrews 2013, Theorem 5.5.1, case (ii). Details in the second part below. "Not found" now holds only for several answers and for fractions and reals.

**Follows from known statements. The sentence itself was not found.** Step 1 of the proof is a textbook fact on hypergroups. The rest is a one-line exercise in the theory of ideal extensions (Clifford 1950). The result even has a name: the "trivial ideal extension" of the C values by the whole numbers.

25 December 2026, digger, for the simple case in `findings/with-odds-three-signs-cannot-all-cancel.md`. Marks: [part] = the parts named were read, [abstract], [memory] = not checked today, [own] = my step, **not attacked**. 12 queries (6 at arXiv, 6 on the web).

## The case in the words of the field

Plus, minus and 0 form a group G, the whole numbers. The values C1, C2, ... form a copy of the positive whole numbers. All together: a set with sums that may have several answers, and G is inside it. The claim: G does nothing to the C values.

## What is in print

| Step of our proof | Known as | Exact place | Read |
| --- | --- | --- | --- |
| 1. Since (+1) + (-1) gives only 0, a sum with +1 has only one answer | In a hypergroup (sums with chances) the elements x with "x times its opposite gives only the neutral element" are **exactly** those whose product with **every** element is a single point. They form a group, called the center or the maximum subgroup | arXiv:2202.05013 (Bandyopadhyay, Mohanty), definition of Z(K) in the section on basics; it cites Jewett 1975 and the book of Bloom and Heyer. Also used in Vrem 1979, Pacific J. Math. 85, 239, Corollary 3.7 | [part] both |
| the same without chances, for canonical hypergroups and hyperfields | surely known; I did not find a sentence to quote (one query) | - | - |
| 2. Adding +1 never turns a C into 0, a plus or a minus | Elements without opposite form an ideal in a commutative monoid | textbook | [memory] |
| 3. Adding +1 leaves each C as it is | If S is an ideal in V, each element of V acts on S as a "translation", and this gives a homomorphism of V into the *translational hull* of S | Clifford 1950, Trans. AMS 68; Clifford and Preston, section 4.4; **Grillet and Petrich 1968, Pacific J. Math. 26, 493, Theorem 1.2** | Grillet and Petrich [part]; Clifford refused by the publisher's site |
| the result | **"trivial ideal extension of K by H"**: every h in H swallowed by every k in K | Cossu and Tringali 2025, arXiv:2503.08615, just before their first remark on ideal extensions, citing Clifford and Preston 4.4 | [part] |

**How step 3 follows [own].** A translation f of the positive numbers obeys f(m + n) = f(m) + n. So f(m) = m + c with c = 0, 1, 2, ... Only c = 0 can be undone. Plus 1 can be undone by minus 1. So plus 1 acts as c = 0: it changes nothing.

## Where I looked without success

- *Multivalued groups* (Buchstaber, Rees and others): 11 arXiv titles, 8 abstracts seen. There every value has an opposite, and each sum has the same number n of answers, counted with repeats. Our C has no opposite, so the case lies outside.
- *Canonical hypergroups, hyperfields*: every value has exactly one opposite. Outside for the same reason. In 198 arXiv hits I read the first 8 abstracts only.
- *Semiconvos* (arXiv:1707.09004, sums with chances, opposites not required) [part]: it defines the group G(S) of elements with opposite inside a semigroup and the part of it that acts as the identity on certain other elements. Same idea, but for idempotent elements, not for a copy of the positive numbers.
- *Ideal extensions of free commutative monoids* (arXiv:2311.06901) [abstract]: here the numbers are the ideal. The questions are about splitting elements into smallest parts, not about a group of opposites.
- **Basrak 2010**: no. The text has one rule for all signs, with k - 1 opposites for each value and no free grouping. Nothing on keeping plus and minus and adding one more [part, searched again for "inverse", "associative", "neutral"].
- **Golden**: not found, and not fully checked. The live page is gone, the archive could not be opened today, and our earlier notes on it name no such case. In his numbers equal amounts of all n signs cancel together, so three signs all cancel, in a plane [from our notes].

## The proof can be shorter, and two conditions can go [own, please let the critic check]

1. **"Finitely many answers" is not needed.** After step 3 every sum with a C is known: C + 0 = C, C + (plus or minus) = C, C + C = a larger C. None of them is 0. So step 4 ("else +1, +2, +3 ... would all be answers") can be dropped, and with it the condition.
2. **Whole sizes are not needed.** With fractions or real numbers as sizes: f(x + y) = f(x) + y gives f(x + y) = f(y) + x too, so f(x) - x is the same number c for all x. Since f(x) is above 0 for every x, however small, c is not negative. The step back gives -c, so c = 0.
3. More: in place of plus and minus any group of values may stand in which opposites give only 0. One extra kind C, with sizes that simply add, swallows all of it.

Short form: *what can be undone acts on the C values without loss; the only such action on a ladder with a lowest end is to do nothing.*

## Words for "Known before"

> The simple case follows from known facts: in a hypergroup an element that cancels cleanly with its opposite gives single answers with everything (Jewett 1975; see arXiv:2202.05013), and a group beside an ideal acts on it by translations (Clifford 1950; Grillet and Petrich 1968). The result is called a trivial ideal extension (Cossu and Tringali 2025). We did not find the sentence about a third sign itself; we claim no novelty for it.

## What I could not read

- Jewett 1975 and the book of Bloom and Heyer: only as cited by others.
- Ross 1978, "Centers of hypergroups", and Clifford 1950: both refused by the AMS site (403). Not tried elsewhere.
- Golden's page in the archive: not reachable with our tool today.

# Second part: any finite number of new signs

25 December 2026, digger, for the second part of [swallow.md](../orchestrator/swallow.md). 12 queries (8 at arXiv, 4 on the web), plus direct reading of the sources they led to. Same marks as above. **All steps marked [own] are not attacked.**

**Answer.** *Whole numbers, one answer per sum:* the claim is an easy consequence of printed theorems. The sentence itself was not found. *Several answers:* not found. Only a related class is fully classified in print. *Fractions and reals:* not found, and the printed theorems do not reach them.

## Whole numbers, one answer per sum

| What | Exact place | Read |
| --- | --- | --- |
| Whole numbers with plus and minus, beside **one** copy of 1, 2, 3, ...: only two cases. (i) a + c is always an ordinary value; (ii) **a + c = c**, so c swallows. Free order is not assumed, it comes out | Abu-Ghazalh 2013, "Finiteness conditions for unions of semigroups", hdl.handle.net/10023/3687, Theorem 5.5.1, page 85 | [part], with proof |
| If 0 changes nothing, case (i) is out: there 0 + c is an ordinary value | - | [own], one line |
| A commutative semigroup is a union of **finitely many** copies of 1, 2, 3, ... exactly if it is a "strong semilattice" of such copies. In the proof: each Archimedean component holds only one copy | same thesis, Theorem 8.5.2, page 135 | [part], with proof |
| The step under it: in a finitely generated Archimedean semigroup without idempotents, any two elements have a common multiple | McAlister and O'Carroll 1970, Glasgow Math. J. 11, 134, Theorem 3.4 (they credit Tamura and Levin too) | [part], with proof |
| Finite unions of copies of 1, 2, 3, ... in general, no group beside them | Abu-Ghazalh and Ruskuc, arXiv:1205.6169 | [part] |

The mix "plus and minus beside **two or more** new signs" was not found. The thesis treats only one copy beside the group.

**How the claim follows [own].** Write Z for the ordinary values.

1. *No new sign cancels.* Suppose C s has an opposite. Then every C has one, since C s is a multiple of C 1 and every other C size is a multiple of C 1 too. All values with an opposite form a commutative group G. It is a union of Z and finitely many new signs. So finitely many cyclic subgroups cover G. No multiple of a new value is 0. So G is a finitely generated group without torsion, and it must be of rank 1. Then some multiple of C 1 lies in Z. But every multiple of C 1 is a C. Contradiction.
2. *Each sign stays itself.* So the new values form an ideal. By Theorem 8.5.2 each of its Archimedean components is one sign. Take a new x and an ordinary g. Then 2(g + x) = x + (2g + x), so x divides a multiple of g + x. The same holds the other way round. So g + x has the sign of x.
3. *It swallows.* Z with this one sign is the case of Theorem 5.5.1, and 0 changes nothing. So case (ii) holds.

The critic's proof is still worth keeping: it needs no theory, and it covers fractions, reals and several answers at once.

## Several answers per sum

- **Nearest result in print:** Bowler and Su, arXiv:2003.03751, "Classification of doubly distributive skew hyperfields and stringent hypergroups" [part]. *Stringent* means: every value has exactly one opposite, and a sum has one answer unless the two are opposites. Their classification theorem (label `classgroups`): every such system is a "wedge sum" over an ordered set of levels. Each level is a group, or the signs {0, +, -}, or the two-element system of Krasner. **A higher level swallows a lower one.** Two opposites on a higher level give 0 *and everything below*.
- **Our example with endless lists is in print as a construction:** it is the wedge sum of two copies of the whole numbers (or reals), one above the other (their definition of the wedge sum in the introduction). "Endless list" is there simply "everything on the lower levels".
- **What it gives for us [own]:** inside that class our claim follows. (+1) + (-1) gives only 0, so Z lies on the lowest level. Each new sign lies on one level, since C + C is a new C and not one of the two. If a sign on a higher level cancels, the list holds all of Z, so it is endless. A new sign on the lowest level would lie in one group with Z, and step 1 above forbids that (whole numbers).
- **What it does not give:** in our claim the new signs may have no opposite, several opposites, or lists in other sums. That is outside their class. The words "finitely many new signs" together with sums of several answers: not found.
- Tropical extensions (arXiv:2211.06480, 2309.17302, 2406.03167) [abstract]: one abstract credits Bowler and Su for hypergroups. No new hint.
- The general reduction stays the one of the first part: a value whose sum with its opposite is only 0 gives single answers with everything (hypergroup center). So plus and minus act on the new values as a group, also with several answers elsewhere.

## Fractions and reals

Copies of the positive fractions or reals are not generated by one element, so Theorem 5.5.1 and Theorem 8.5.2 do not apply. McAlister and O'Carroll's theorem needs finitely many generators as well. I found no version for them.

**A limit worth stating [own].** "All sizes" is really needed, not only "sizes that add". Example: ordinary values are the whole numbers; new values are pairs (n, k), n any whole number, k = 1, 2, 3, ... Everything adds place by place. Call (n, k) a C if n is 0 or more, else a D, and give it the size |n| + k times the root of 2. Then equal signs add, sizes are single positive numbers, sums have one answer, there are only two new signs. But +1 moves C (0,1) to C (1,1), and -1 makes a D of it. **Nothing is swallowed.** Nothing cancels either. Checked by a small run on n from -6 to 6 and k up to 3, and by eye in general. The critic's step 2 is where it breaks: it uses E z for every size z.

With **one** new sign this cannot happen: a step c that can be repeated both ways without end must be 0, whatever positive sizes are allowed.

## Words for "Known before" (second part)

> For whole numbers with one answer per sum this is an easy consequence of known theorems: one new sign is Theorem 5.5.1 in Abu-Ghazalh's thesis (St Andrews 2013), and several reduce to it by her Theorem 8.5.2 and McAlister and O'Carroll (1970). For sums with several answers we found only a related class in print, where every value has one opposite (Bowler and Su, arXiv:2003.03751); the example with endless lists is their "wedge sum". We did not find our sentence itself, nor a version for fractions and reals.

## Not read

- Grillet's books on semigroups (the theorem that every commutative semigroup is a semilattice of Archimedean ones): only as cited in the thesis and in arXiv:1205.6169.
- Bowler and Su: the introduction, the definition and the theorem, part of the proof; not the whole proof.
- 12 queries are few. "Not found" means not found with these.
