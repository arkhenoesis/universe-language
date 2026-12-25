# S-0001 Taking stock of "pleccative" and multisign mathematics

25 December 2026. Nothing was measured here. Material: an archive with seven stages (SHA-256 of the archive a836b0a8e8bebba24d36b16aa4d5d7f91925d7e373917b3716ea025c29f481a0). All seven checkers in it were read and run; their output came back. That shows that the archive is whole, not that it is right.

**Short answer.** We found no numbered proposition in it that a small added condition does not repair. But most of it is known under other names, and most of it does not need a third sign. What needs it above all: *if three or more kinds cancel in pairs and only the rest is kept, the end can depend on the order.* And one known theorem gives the "zero that hides a crowd" a home in quantum theory.

## What it says

Notation: amounts v_1 to v_n, one per kind, total S, rest Q(v) = max(0, 2 max(v) - S). "Balanced" means Q = 0.

| Part | Says | Verdict | Needs three signs? |
| --- | --- | --- | --- |
| Stage 1 | the pairwise rule; not associative for n >= 3; for n >= 3, n strong pushes give v back, and no smaller memory than all n amounts foretells every push; for two kinds one number is enough for pushes and v cannot be found | proved | yes, but the part on pushes is the rank of one table of numbers |
| Stage 2 | which balanced states a limited push cannot tell apart; a sharp budget | proved | only a sensor that is silent below half |
| Stage 3 | the same with transfers that keep the total; sharp share (n-2)/(2(n-1)) | proved | only a sensor that is silent below half |
| Stages 4, 5 | reading sums over cyclic patterns; primes, 360 | proved; stage 4 R4 lacks a condition (the pattern may not be everything); "no robust inverse" in stage 4 R3 is wrong for three sectors | no |
| Stage 6 | patterns with the same pair and triple counts | proved; source named wrongly | no |
| Stage 7 | controls that keep the total and the uniform state can never separate state from sensor; one known one-way transfer with known shifts can, up to scale, if the sensor does not treat all kinds alike | proved; the example of an ambiguity (section 2) lacks a condition (patterns not negative) | no |
| All | links to old problems P54, P95, P96 | only claimed, as the archive says; P54-R01 is about graphs with the same cycles, so the link fails as it is worded | - |

In stages 4 to 7 the controls are built so that Q returns an ordinary sum; after that Q is gone. The large numbers of checks count little: for example 119,630 of 148,837 in stage 4 only ask whether a list that is not constant is not constant. Q was never compared with an ordinary sensor. Full table: [worker/audit.md](worker/audit.md).

## Known under other names

- The arithmetic: addition on a spider (Basrak 2010, J. Appl. Prob. 47, 1136, eq. 4), with the remark that it is not associative and has n - 1 inverses. In whole units it is the majority vote of Boyer and Moore; joining two results is the merging of Misra-Gries summaries (Agarwal and others 2012). In physics it is the annihilation of many species.
- Q: the mean on a spider times the total. Also the shortest sum of arrows with given lengths.
- Random items: if one kind has more than half, the rest grows in step with the number of items. If every kind has less than half, its typical size does not grow. The border is one kind with exactly half, where it grows like a square root (Basrak, Theorem 1). Two equally likely kinds sit on that border; three or more equally likely kinds never do.
- Equal pair and triple counts: Keleti and Kolountzakis (arXiv:math/0603415), who also settle for which sizes they fix a pattern. The archive lists this paper but credits the theorems to an earlier one.
- The word: a joke on the internet of about 30 November to 2 December 2026. It covers only the arithmetic.

Sources and what was read of each: [digger/prior_art.md](digger/prior_art.md).

## What is left, as far as we searched

1. **Order.** Combine unit items in any order and grouping and keep only the rest. The end can be kind i with r units exactly if r has the parity of S and max(1, 2v_i - S) <= r <= min(v_i, S - 2v_j for all other j). Zero is possible exactly if S is even and no kind has more than half. So a kind with more than half always wins; without one, order can often choose the winner (not always: four kinds with one unit each always end at zero). All three bounds are known (Mergeable Summaries, Lemma 1 and Theorem 1 of the 2012 paper, with one counter). That every value between them is reached is a short matching argument. *Added after S-0002:* it follows in two lines from the known size of the largest matching between unequal groups (Sitton 1996, seen only as quoted). So this point is an exercise and will not be offered. Proved in the audit, theorem A. Three programs that share one method, and one of critic 2 with another method (350 cases), found no exception. All come from one maker of models.
2. **Hardness.** With whole items of three signs, "can some order end at zero?" is NP-complete if sizes may be large. With two signs it is one subtraction. Proved in the audit, theorem B.
3. **No faithful numbers.** For n >= 3 every map into a group that respects the rule is trivial, except that for whole sizes it may know odd from even (audit, E). *What a known total is worth* (audit, F): for two kinds everything, no push is needed at all; for three kinds and balanced states it halves the needed push; for more kinds, or if the state may be unbalanced, nothing.
4. **A home for the hiding zero.** Let v_i = 1 minus the largest eigenvalue of the state of part i. Known (Higuchi, Sudbery, Szulc 2003): for two-state parts, Q(v) = 0 is exactly the condition that *some* pure whole has parts with these numbers. For a mixed whole, 1 minus its largest eigenvalue is at least Q(v), for parts of any size. This is one step from a known inequality (Shi, arXiv:2205.13043, Theorem 3): add a partner that makes the whole pure. So a rest above zero proves that something unseen is tied to the parts, or that the whole is a mixture. Proof: [creative/ideas.md](creative/ideas.md), idea 2. Two attempts to break it came as close as rounding allows and never crossed it.

## The rivals, honestly

- The remembering version *is* a list of ordinary counts. The third sign is there a name for a channel.
- The forgetting version is a known algorithm. The part we added is a short matching argument. An expert may call it an exercise.
- Three kinds that cancel *together*, as with colour, follow an ordinary associative rule and can last.

## Which of our questions it touches

Loosely the theme *view from inside*: what stays hidden from all allowed looks (clm-qd9bwk8k, clm-6f8rmqpu, clm-4psf3hn7, clm-vgyverqj) and when an unseen body is betrayed (clm-fe9tgy4f, clm-5etcvs9c). Point 4 is the closest. No claim of ours is contradicted.

## What failed

- "A third kind destroys every lasting difference": too strong. A kind with more than half survives. The precise version needs cancelling that also runs backwards.
- "Closeness to a product state is a distance between cuts": false, by a four-part example.
- A test with coarse steps missed a state near a threshold; finer steps repaired it.

- Critic 2 attacked this page ([critique](critic/critique.md)). No theorem fell. Four sentences did and were repaired: the border for random items, the worth of a known total, and two places that gave too little credit to earlier work. The same slip on the known total stands in the audit under F; this page corrects it.

## Limits

One maker of models did all this, including the critics. Literature was searched for hours, not weeks; several older papers were not opened (listed in the digger's file). Points 1 to 3 are about an invented rule. Nothing here shows a third sign in nature.

## Next

Point 4 is the strongest link to nature. S-0002 asks: is Q the *whole* truth that single parts can tell about an unseen partner, does it beat the older test by entropy, and can measured data show it?
