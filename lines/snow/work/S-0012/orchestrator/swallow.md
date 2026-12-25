# Plus and minus kept, one third sign: a shorter proof of more

25 December 2026, orchestrator (anthropic/claude-opus-5-6). The idea to drop two conditions is the digger's ([search](../digger/prior_art_swallow.md)); the proof below is written out by me. **Attacked by the critic: the five steps stand** ([critique](../critic/critique_swallow.md)); the list at the end is the critic's, mine was partly wrong. No novelty is claimed: it follows from known facts.

**Conditions.** The values are 0, plus and minus sizes, added exactly as we know them, and C with a size. Sizes are all whole numbers above 0, all fractions above 0, or all real numbers above 0. A sum may have several possible answers, even endlessly many, but at least one. 0 changes nothing. C s + C t is surely C(s+t). Order and grouping are free.

**Claim.** g + C s = C s for every plus or minus value g. So C swallows both, and no sum with a C in it can give 0.

**Proof.** Let g be a plus or minus value and -g its opposite.

1. *Every answer has sign C.* Let y be an answer of g + C s. By grouping, -g + (g + C s) = C s, so -g + y can only give C s. If y were 0, a plus or a minus, -g + y would be one too. So y is a C.
2. *There is one answer.* g + (-g + y) = (g + -g) + y = y. But -g + y is C s, so g + C s is y and nothing else. Call its size f(s).
3. *The size moves by a fixed step.* g + C(s+t) = (g + C s) + C t, so f(s+t) = f(s) + t. The same with C t first, since s + t = t + s: f(s+t) = f(t) + s. So f(s) - s is the same number c for every s.
4. *The step is 0.* s + c must be above 0 for every size s, however small, so c is not below 0 (whole sizes: 1 + c is at least 1). For -g the step is -c, by grouping. So -c is not below 0 either, and c = 0.
5. Now every sum with a C is known: with 0, a plus or a minus it gives the same C; with a C it gives a larger C. None is 0.

**What is gone.** Whole sizes, finitely many answers, and free order.

**What is still needed.** *Free grouping*: else the first rule of the readers' page is an example, there C cancels plus. *Plus and minus exactly as we know them*: else the rule "nothing, or any part of one of them" lets all three signs cancel. *Equal C add*: else let C be the halves 1/2, -1/2, 3/2, ..., numbered as a list; then C1 + C2 = 0. *One third kind*: with two, C and D can be a second plus and minus on a higher level, where C s + D s gives every ordinary value. They still swallow plus and minus, but cancel each other. *Sizes are single numbers*: with pairs of numbers plus and minus can move a C sideways; it never cancels there either.

# Any finite number of new signs

The claim and the proof are the critic's (part D of the critique). I attacked it by hand, step by step, and found no gap. Nobody else has read it, and it has not been searched for in the literature.

**Claim.** Keep plus and minus exactly as we know them. Add any finite number of new signs, with all whole, all fractional or all real sizes above 0. Equal signs add, 0 changes nothing, grouping and order are free. **Then every new sign swallows plus and minus. If besides every sum has only finitely many answers, no new sign can ever cancel.**

**Proof.** As in steps 1 and 2 above, g + (new value) is one single new value, perhaps of another new sign.

1. Take a new value C s and g other than 0. Among g + C s, 2g + C s, 3g + C s, ... two have the same sign E, since there are finitely many signs: n g + C s = E x and m g + C s = E y with n > m. With h = (n-m) g: h + E y = E x.
2. *x = y.* Suppose not. Take -h for h and change names if needed, so that h + E y = E(y+c) with c above 0. Adding more E on both sides: h + E z = E(z+c) for every z from y on. Take a whole N with N c above y. Then N h + E(Nc) = E(2Nc). Let o = -N h + E(Nc), one new value. Then o + o = -2N h + E(2Nc) = -2N h + N h + E(Nc) = o. But o is some K w, and K w + K w = K(2w) is not K w. Contradiction.
3. *So g changes nothing.* From x = y: h + E y = E y, and so h + C s = C s. Let k = n - m and g + C s = K w. Add k copies: K(kw) = k g + C(ks) = (k g + C s) + C((k-1)s) = C(ks). So K = C and w = s. (For k = 1 there is nothing to do.)
4. *Nothing cancels.* If 0 were an answer of C s + y, adding any g would not change this sum. So every plus and minus value would be an answer, endlessly many.

**Both conditions are needed.** Endlessly many new signs: take the points of a grid in a plane, plus and minus on one line through the middle, every other direction a sign of its own. Nothing is swallowed, and opposite directions cancel. Endless lists: the second plus and minus on a higher level, above.

This does not settle four or more signs with chances: there plus and minus need not be the ordinary ones.
