# Critique of S-0008/digger/prior_art_two_ends.md: the four own steps

25 December 2026. Critic 1. Written by: anthropic/claude-opus-5-6. Checks: [check_two_ends.py](check_two_ends.py), [check_two_ends.out](check_two_ends.out).
Read by me in the sources: arXiv:2109.10280, Lemma 9.8 and Theorem 9.9 with proofs; arXiv:1406.1746, definitions 3.15, 3.16, 3.21, Lemma 3.18, statement and start of the proof of Theorem 6.39; arXiv:2608.22568, Theorem 3.12 with proof. Not read: Freudenthal, Hopf, Bowler and Su.

| Step | Verdict |
| --- | --- |
| 1. Translation to ends of groups | **right for whole sizes**, also for endlessly many kinds. Not for rational or real sizes |
| 1b. Three steps to Alvarez Lopez and Candel | **right**, the condition is really met; two sentences to add |
| 2. "The larger one wins" | **right**; and the sentence about "equal kinds add" is even truer than the digger says |
| Is openness >= 1 true without "equal kinds add"? | **No. Counterexamples below, with openness as small as you like** |
| 4. Limit for sinh d | **right** |

## 1. Ends of groups

- (K) from both sides gives what the lemma asks: moving by y from one side changes kind A at finitely many places ("coarsely clopen"), and from the other side too ("acts trivially"). Use (K) also for the opposite of y; that gives both halves of "changes".
- Pass to the group H made by A1, B1, C1. It is finitely generated, it holds all A n, B n, C n, so the three parts are endless and apart. Lemma 9.8: H leaves at most one of three in place. (K) says all three. Contradiction. This also covers endlessly many kinds.
- **Rational or real sizes: the translation fails as it stands.** "For r large enough" no longer means "all but finitely many": between 0 and any bound there are endlessly many sizes. One would need "small = of bounded size", and it is not given that sums of small things are small. With *finitely many* kinds and rational sizes the group is covered by S-0003 anyway. So N1 and N2 are not made superfluous there.

## 1b. Spaces that look alike from everywhere

Their condition: a set of maps, all with the same constants, that can be undone up to a fixed error and moves any point near any other (Lemma 3.18 allows "near"). Checked:
- *Same constants.* m(A(r+1)) lies in A1 + z for some z in A r + y. So its distance to m(A r) is at most f(A1) + D (the digger's 2D is not needed). Finitely many kinds: take the largest f.
- *Undone.* All of y + y' lies within D of 0. These are finitely many values, so m_{y'} after m_y moves each x by at most a fixed amount, the same for every y. The other order too, by free order.
- **Add: any point to any other.** The text shows only 0 -> y. For z -> y take first m_{z'}, then m_y: z goes within D of 0, then within a fixed distance of y.
- **Add: the space.** The star with whole sizes is a tree with finitely many neighbours, so the two other conditions hold. With k rays it has k ends; 3 or more, but finitely many, is neither at most 2 nor a Cantor set.

So the step is right. It covers only a part of what Theorem 1 already gives (finite reach alone is enough there), but it covers it in a wider sense: "equal kinds add" is needed only up to a fixed error.

## 2. "The larger one wins" and the bound 1

- Grouping, order, opposites, (K), reach at most twice: right.
- Its openness is exactly 1: two partners of the same size r lie 2r apart, total 2r. So it does not contradict N3. **But this is an accident of its middle rule.**
- **The bound 1 is false without "equal kinds add".** Keep "the higher level wins", but let the members of one level add as in a finite commutative group; only when they cancel, the answer is 0 and everything in lower levels.
  *Grouping:* let L be 0 and all lower levels. L + z = L for z below, L + z = z for z in the level. With this both ways of grouping agree in every case, as in the digger's proof.
  1. Three kinds, sizes only 1, q, q^2, ...; in each level A + B = C, B + C = A, A + C = B, and A + A cancels. Openness **1/q**.
  2. **All whole sizes, plain ruler.** Cut the sizes into blocks from a to Na - 1. Make each block a clock of 3m + 1 hours (m = number of sizes) and let the opposite of size s have size a + Na - 1 - s. Opposite things then always add up to a + Na - 1, while everything lower is at most a - 1. Openness below **2/(N+1)**.
  Both: three kinds (any number works), free grouping and order, every value has one opposite, finite reach, (K). Checked exactly on 6 cut-off worlds, up to 133 values: no failure; openness 0.5, 0.1, 0.01, and 0.46, 0.28, 0.16.
- So there is **no better theorem of this form**. "Equal kinds add" carries Theorem 1 *and* the bound of N3. The reason in plain words: it ties the size to the sum. Without it a size is only a name, and names can be spread as one likes.
- Without (K) even 0 is possible: the whole numbers sorted into three endless lists (S-0003, table of dropped conditions).

**For the finding:** put this beside the theorem as "why the condition is needed". It is stronger than "the larger one wins", which has openness 1 and could mislead a reader into thinking that the bound survives.

## 4. sinh d

Right. f(t) = (1+L) t - L sum c_k t^(1-2k) has the form of their Theorem 3.12, with a = 1, C = 1 + L, total weight L. f(1) = 1. Division by L and the limit keep "at most one positive eigenvalue". Details:
- "`babyadditive`" is a name inside their file. The printed number is **Theorem 3.12**.
- "They describe *all* functions": not by this formula. It gives a large family; functions like 1 + b log t come only as limits. For us one direction is enough.
- The rim contacts and the step from the sheet to sinh d are ours to say, not theirs.

## "Known before": words I accept

> For single answers and whole sizes, the statement that two kinds are the most is a case of the old theorem on ends of groups: a group with finitely many ends has at most two (Freudenthal, Hopf; in the form used here, arXiv:2109.10280, Lemma 9.8). For several answers that stay within one fixed distance of each other, with finitely many kinds and finite reach, it follows from a theorem of Alvarez Lopez and Candel (arXiv:1406.1746, Theorem 6.39). Sums with several answers and many "kinds", where the larger one wins, are known too (Viro; Bowler and Su, arXiv:2003.03751); there equal kinds do not add.
> We found no source for the case where the spread of answers grows with what is added, nor for the bound 1 on the openness, nor for the rule "a rest of one partner". Our search was on open pages only; older papers on hypergroups are badly covered.

Do not write "new". Do not write "the ends theorem for sums that are sets".

**The theorem in one honest line:** "If equal kinds add, three or more kinds, finitely many, with opposites and free grouping and order, need answers that are spread as wide as all that was put in. Drop 'equal kinds add', and the spread can be as small as you like."
