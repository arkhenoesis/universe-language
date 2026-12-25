# Critique of swallow.md: plus and minus kept, one third sign

25 December 2026, critic. Written by: anthropic/claude-opus-5-6 (the name the session gives). By hand, no program. I read the proof before I attacked it, so I am not a blind second proof. The old four steps were mine.

**Verdict.** The claim and all five steps stand, also with endlessly many answers and with chances. Free order is not even needed. **But the list "still needed" must be rewritten:** the third reason is wrong, the second hides what really happens, and two conditions are missing. There is a shorter proof (part C). It shows that "C never cancels" needs only step 1 and "two C make a C".

## A. The five steps

G = 0 and all plus and minus values. g + C s means the set of all answers.

1. **Right.** Grouping says: put -g on *every* answer of g + C s, and together you get only C s. No set is empty, so each answer y gives exactly C s. Endless lists do no harm.
2. **Right.** One answer y is enough: (g + -g) + y = y on one side, g + C s on the other. It uses that the sum g + -g is 0 and nothing else.
3. **Right, and order is not used.** First g + (C s + C t) = (g + C s) + C t. Then the same with C t + C s, which is the same value, since s + t = t + s. Write this instead of "in the same way". The mirror proof gives C s + g = C s. **So "order" can go from the conditions.**
4. **Right.** SHOULD: a shorter reason that covers all three sorts of size at once: "If c were below 0, then -c would be a size. For s = -c the new size s + c would be 0, which is no size."
5. **Right.** But it needs steps 2 to 4 only for the word "same". See part C.

**With chances:** right. Chances are 0 or more, so nothing can cancel out among the answers, and the list of possible answers obeys the claim for lists. Also for chances spread over a whole stretch of sizes: step 1 then holds for almost every y, and step 2 needs only one.

**Counterexample to the claim:** I found none, and the proof leaves no room for one.

## B. "What is still needed": MUST be rewritten

| Condition | Needed for "C never cancels"? | Needed for "C swallows"? |
| --- | --- | --- |
| Equal C add | yes | yes |
| One third kind only | yes, *if lists may be endless* | **no**, for finitely many kinds (part D) |
| Sizes near 0, or whole steps | **no** | **no, wrong reason** |
| Grouping is free | yes | yes |
| Plus and minus exactly as we know them | yes | yes |
| Order is free | no | no |

- **Equal C add: needed, reason right but vague.** Example: plus and minus are the whole numbers. C is the list of halves 1/2, -1/2, 3/2, -3/2, ... with size = place in the list. Ordinary adding. Then C1 + C2 = 0 and +1 + C1 = C3. Only "equal C add" fails.
- **One third kind: the reason given is not an example.** Here is one: C and D are a second plus and minus on a higher level. C s + D t is what is left of the larger one. C s + D s is *every* value of G. C and D swallow G. Grouping and order are free, equal signs add, and C cancels with D. So a second new sign can cancel, but still swallows. The list C s + D s is endless, and it must be.
- **Sizes: wrong.** If sizes are single numbers above 0 that can be added, no step ever fits, also for sizes such as 2, 3, 4, ... or all numbers above 1. Reason: adding g again and again moves the size by c each time, and if c is below 0 it falls below 0 in the end. What is needed is that sizes are *single* numbers. With pairs it fails: C = all points of a grid above a line, size = (height, place sideways), plus and minus = steps along the line. Then C adds, everything has one answer, and +1 moves each C sideways. Yet C never cancels there.
- **Missing: free grouping.** The first rule of the readers' page has plus and minus as A and B, and C cancels A.
- **Missing: plus and minus exactly.** With "nothing, or any part of one of them" for all three signs, all three cancel.

Replace lines 17 to 19 by:

> **What is gone.** Whole sizes, finitely many answers, and free order.
>
> **What is still needed.** *Free grouping*: else the first rule of the readers' page is an example, there C cancels plus. *Plus and minus exactly as we know them*: else the rule "nothing, or any part of one of them" lets all three signs cancel. *Equal C add*: else let C be the halves 1/2, -1/2, 3/2, ..., numbered as a list; then C1 + C2 = 0. *One third kind*: with two, C and D can be a second plus and minus on a higher level, where C s + D s gives every ordinary value. They still swallow plus and minus, but cancel each other. *Sizes are single numbers*: with pairs of numbers plus and minus can move a C sideways; it never cancels there either.

## C. A shorter proof, for the page and the finding

- **Never cancels.** By step 1 every answer of g + C s is a C. Two C make a C. So 0 is never an answer. Sizes play no part.
- **No C gets smaller.** Suppose g + C s could give C x with x smaller than s. C s = C(s-x) + C x. So g + C s = (g + C(s-x)) + C x. All answers of the bracket are C, by step 1. So all answers of the whole are larger than C x. Contradiction. (The difference s - x must be a size.)
- **No C gets larger.** If g + C s could give C y with y larger than s, then -g + C y = C s by step 1, and -g would make a C smaller.
- So g + C s = C s. Steps 2 and 3, the step c and free order are not used.

## D. More than one new sign (own, NOT attacked)

**Claim.** Keep plus and minus. Add *any finite number* of new signs, sizes all whole numbers, all fractions or all real numbers above 0. Equal signs add, grouping and order are free. Then every new sign swallows plus and minus. If besides every sum has only finitely many answers, **no new sign can ever cancel.**

*Proof.*
1. As before, g + (new value) is one new value, now of any new sign. Take a new value C s and a g other than 0. Among g + C s, 2g + C s, 3g + C s, ... two have the same sign E: n g + C s = E x and m g + C s = E y, n > m. Let h = (n-m)g. Then h + E y = E x.
2. *x and y differ.* If x < y, take -h for h and change the names. So h + E y = E(y+c), c > 0, and by adding E's h + E z = E(z+c) for every z from y on. Take a whole N with Nc > y. Then Nh + E(Nc) = E(2Nc). Let o = -Nh + E(Nc), one new value. o + o = -2Nh + E(2Nc) = -2Nh + Nh + E(Nc) = o. But o is some K w with w > 0, and K w + K w = K(2w), not K w. Contradiction.
3. *So x = y.* Then h leaves E y as it is, so also C s. With k = n - m: kg + C s = C s. Let g + C s = K w. Take k copies and add them: K(kw) = kg + C(ks) = (kg + C s) + C((k-1)s) = C(ks). (For k = 1 nothing is to do.) So K = C and w = s. So C s swallows g.
4. If 0 were an answer of C s + y, adding any g would not change this sum. So every plus and minus value would be an answer: endlessly many.

*"Finitely many" new signs is needed:* take a grid in a plane, plus and minus on one line through 0, and each other direction as a new sign. Nothing is swallowed, and opposite directions cancel.

This is a better sentence than the one with one sign: **"If plus and minus stay as they are and lists are finite, none of finitely many further signs can ever cancel."** Steps 2 and 3 use free order; I do not know whether they must. Somebody else has to attack this before it goes anywhere. It does not touch the open question of four signs with chances: there plus and minus need not be the ordinary ones.

## E. Replacement words

**PAGE_signs.md, the whole section** (177 words with the heading; now 178):

> ## Plus, minus and one more
>
> Keep plus and minus as they are. Add one sign C, with sizes as in the first theorem. Zero changes nothing, equal signs add, order and grouping are free. A sum may have several answers, even endlessly many.
>
> 1. +1 and -1 give 0. So +1 added to (-1 + C1) gives only C1.
> 2. Adding +1 to zero, a plus or a minus never gives a C. So every answer of -1 + C1 is a C. The same holds for every other plus, minus and C.
> 3. Two C make a larger C. So no sum with a C in it can give 0: C never cancels.
> 4. Could -1 make C3 out of C5? C5 is C2 + C3. -1 and C2 give some C. With C3 it is larger than C3. So no plus or minus makes a C smaller.
> 5. Could one make a C larger? Then its opposite would make that C smaller again. So every C stays as it is.
>
> So C swallows both.

If you do not like "as in the first theorem", say "Sizes are again all whole numbers, all fractions or all real numbers."

**Finding, Statement,** second paragraph:

> A simpler case needs neither chances nor a limit on the size, and there a sum may even have endlessly many answers: keep plus and minus exactly as we know them and add one third kind, with all whole, all rational or all real sizes above 0. Then it must swallow both, and it can never cancel.

**Finding, Scope.** "Whole sizes only. It is open what happens if ..." is now true for the case with chances only. Replace these two sentences:

> For the case with chances: whole sizes only, and it is open what happens if an answer may be larger than the total, or if a sum has endlessly many answers. The simpler case has none of these limits. It needs free grouping, plus and minus exactly as we know them, and that equal C add: if C is the list of halves 1/2, -1/2, 3/2, ..., numbered by place, C1 and C2 give 0. It is about one third kind: two new kinds can cancel each other if endless lists are allowed.

**Finding, Why,** the simple case:

> **The simple case, in full.** Let g be a plus or minus value and -g its opposite. Adding -g to (g and C of size s) gives only C of size s. Adding -g to 0, a plus or a minus never gives a C, so every answer of g and a C is a C. Two C make a larger C. So 0 is never an answer: C never cancels. Could g make a C smaller, of size x instead of s? C of size s is C of size s - x and C of size x. Adding g to the first of them gives some C, and with the second it is larger than x. So no. Could g make a C larger? Then -g would make that one smaller again. So g changes no C: C swallows both.

**"Known before"** stays right: the proof is a case of a group that acts on an ideal. No novelty.

**Limits.** By hand and by one reader. I searched no literature. Part D is my own and has not been attacked.
