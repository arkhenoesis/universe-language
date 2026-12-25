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
