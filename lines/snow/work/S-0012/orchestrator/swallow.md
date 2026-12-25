# Plus and minus kept, one third sign: a shorter proof of more

25 December 2026, orchestrator (anthropic/claude-opus-5-6). The idea to drop two conditions is the digger's ([search](../digger/prior_art_swallow.md)); the proof below is written out by me. **Not yet attacked by the critic.** No novelty is claimed: it follows from known facts.

**Conditions.** The values are 0, plus and minus sizes, added exactly as we know them, and C with a size. Sizes are all whole numbers above 0, all fractions above 0, or all real numbers above 0. A sum may have several possible answers, even endlessly many, but at least one. 0 changes nothing. C s + C t is surely C(s+t). Order and grouping are free.

**Claim.** g + C s = C s for every plus or minus value g. So C swallows both, and no sum with a C in it can give 0.

**Proof.** Let g be a plus or minus value and -g its opposite.

1. *Every answer has sign C.* Let y be an answer of g + C s. By grouping, -g + (g + C s) = C s, so -g + y can only give C s. If y were 0, a plus or a minus, -g + y would be one too. So y is a C.
2. *There is one answer.* g + (-g + y) = (g + -g) + y = y. But -g + y is C s, so g + C s is y and nothing else. Call its size f(s).
3. *The size moves by a fixed step.* g + C(s+t) = (g + C s) + C t, so f(s+t) = f(s) + t. In the same way f(s+t) = f(t) + s. So f(s) - s is the same number c for every s.
4. *The step is 0.* s + c must be above 0 for every size s, however small, so c is not below 0 (whole sizes: 1 + c is at least 1). For -g the step is -c, by grouping. So -c is not below 0 either, and c = 0.
5. Now every sum with a C is known: with 0, a plus or a minus it gives the same C; with a C it gives a larger C. None is 0.

**What is gone.** The old proof asked for whole sizes and for finitely many answers. Neither is needed.

**What is still needed.** *Equal C add*: else C could be a second copy of something that moves. *One third kind only*: with C and D, step 1 says only that y is a C or a D. *Sizes that come as near to 0 as one likes, or have a smallest one with whole steps*: else a step might fit.
