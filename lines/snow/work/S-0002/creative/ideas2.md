# Ideas of the creative researcher, S-0002

25 December 2026. "Rest" is Q(v) = max(0, 2 max(v) - sum(v)). "Neutral" is Q(v) = 0. Programs with fixed seeds and their output are in `scripts/`. Proofs are sketches; nobody has attacked them yet.

## Best new idea: one odd ring of pair creation wipes out a conserved number (3)

**Question.** Let a quiet world (vacuum) make quanta only in pairs, and only along the lines of a graph. What can its places hold afterwards?

**Statement.** Take n >= 2 bosonic modes, all in vacuum, no loss. Allowed steps, in any order and strength: exp(-iH) with H = g a_i* a_j* + (its conjugate), any complex g, on the lines i-j of a connected graph. n_i is the mean number in mode i. h_i is its **heat**: the mean number after the best local squeezing is undone (symplectic value minus 1/2, vacuum = 0).
- **Two camps (no odd ring).** The number in camp A equals the number in camp B, always. Every list n >= 0 that obeys this one equation can be reached. No mode is ever paired with itself, and h = n.
- **One odd ring anywhere.** The equation is gone for the whole piece; only even or odd is left. Every list n >= 0 can be reached. Modes become squeezed by themselves (a_i a_i has a mean), although nobody drove that.
- **In both cases** the heats are neutral: h_i <= sum of the other h_j. With an odd ring every neutral list h can be reached.

**Why it matters.** It joins ideas 1 and 2 of S-0001. "Who pairs with whom" decides the conserved charge. "All is one closed pure world" decides neutrality. The third sign is the smallest odd ring: it turns "equal kinds do not cancel" into "they do", now as a measurable self-squeezing.

**Proof sketch.** Commutators of two lines that share a mode give hops inside a camp. For two camps everything stays in su(p,q), which keeps N_A - N_B. An odd ring gives a_i* a_i*, and then the whole sp(2n,R). Two camps: put all pairs in one mode of each camp and spread them by hops (Schur-Horn). Heats: Corollary 2 of Eisert, Tyc, Rudolph and Sanders (quant-ph/0703225), necessary and sufficient.
**Weakest step.** "The algebra is everything" for every graph. Checked by counting dimensions for six graphs: 8, 15, 15 (two camps, n = 3, 4, 4) and 21, 36, 55 (odd ring, n = 3, 4, 5), as predicted. The general induction is not written.

**A mistake of mine, kept.** I first expected plain numbers to be neutral too. The program refuted it: with a triangle they are not. Heat is the right quantity.

**Rival.** Ordinary bookkeeping of pairs (Manley-Rowe relations) already gives the two-camp equation, and it also holds for classical waves. So the equation shows no quantum effect and no third sign. The part that the rival's usual form does not state is what one odd ring does.

**Search.** Two-mode squeezing with a conserved difference is textbook. In two searches we found no source that states the graph rule for pair creation. arXiv:2410.19554 (hidden sublattice symmetry) must be read first.

**Measurement.** Chang and others, arXiv:1709.00083, a superconducting cavity with three modes. I asked only about the set-up and saw no measured number. The paper prints two 6 x 6 covariance matrices, without errors on the entries.
- Scheme "bisqueezing": pairs 1-2 and 2-3. Prediction: n_2 = n_1 + n_3.
- Scheme "coupled mode": pairs 1-3, hop 3-2. A hop keeps the camp. Prediction: **n_1 = n_2 + n_3**.
Same device, one link changed, and the sum rule must move. The wrong rule fails by twice a mode number. The right one should fail only by loss and calibration. If calibration is good to 5 percent and n is near 1 (my guess, not read), that is about 0.07 against about 1.
**Against.** Most experts would bet on this outcome. It tests the frame, not a new law. The interesting case, three pair pumps closing a triangle, is only proposed in arXiv:2203.09247 according to our reading; we found no measurement.
**If no.** Unequal camps mean an unseen partner or a bad calibration.

## (1) The rest as the size of an unseen partner

**Exact statement.** Parts 1..n are tensor factors of any dimension, in any state. v_i = 1 - (largest eigenvalue of part i). g = the same for the whole. Then g >= Q(v). For qubits, given only the list v, this is the best possible bound.

**Proof.** Your proof is right. The weight on phi is at most the top eigenvalue of part i, because the vector left over in part i is one term of its state. A mixed whole gets a partner that makes it pure, and that partner has v = g.
**Weakest step.** "Parts are tensor factors." It fails as it stands for identical particles, where one must use modes.
**Attempt to break it.** Hill climbing in four sets of dimensions, last part unseen: largest Q - g found is 0 to rounding (2e-15).

**What is already known.**
- For qubits the pure case is Higuchi, Sudbery, Szulc (2003), and again Qian, Alonso, Eberly (2018). Their normalised Schmidt weight is 2v for a qubit (my calculation).
- For pure states of **any** dimension: Shi, arXiv:2205.13043, abstract: the polygon rule holds for the geometric measure, which is this v.
- The step to a mixed whole takes one line. We did not find it written. **I would not claim it as new.**

**Two small additions.**
- *Entropy is the weaker witness for qubits.* If any function of the v_i proves a partner, Q does too, because at Q = 0 a pure whole exists. Among random triples Q sees a partner in 50 percent, entropy in 20 percent, entropy alone in none.
- *The better home is modes.* Heat runs from 0 to infinity, like the zip's magnitudes; a qubit stops at 1/2. The Gaussian theorem gives the zip's neutral cone **exactly**. For a mixed whole, its hottest normal mode has heat >= Q(h).

**What the retained vector adds.** In a pure whole, v_i is exactly how impure the rest becomes when part i is lost. So the list v says what each loss would cost, while g = 0 says nothing.
**The push that reveals the crowd** is losing a part. Not adding a strong probe: that only repeats what reading the part tells.
**Order.** For the true state there is none: v of a group does not depend on how it was gathered. Order enters only if one writes down the least value |v_1 - v_2| after each joining. If one keeps the range from |v_1 - v_2| to v_1 + v_2, grouping does no harm (Viro's triangle addition). The upper end is not always reached: two qubits with 0.4 each cannot give 0.8.

**Data, honestly.**
- Q cannot tell a quantum partner from classical noise. Noise in each part alone also gives Q > 0 if one part is much noisier. So "somebody unseen" may be plain noise.
- Quantum shows itself elsewhere: g < max(v). That is known.
- Q is blind to a crowd of equally noisy parts.
- The two-camp rule is **not** blind there: |N_A - N_B| is a net count of quanta shared with somebody unseen. In the program a loss of 5 percent on one mode gives a difference of 0.0136, equal to the quanta lost.
- Ten ions: Zenodo 2527010, one file, 2.3 MB, CC BY 4.0, data of four figures. Whether single-ion states are in it is unknown. Qubit crowd, so probably Q = 0.
**Test that could show it wrong.** Any state with g < Q(v). For data: the sum rules above.

## (2) How many kinds? Two sharp theorems

The "two of three" of S-0001 was **badly stated**. "The rest is one single kind" is not needed: three different kinds a, b, c that cancel in pairs already break free grouping, since a = a + (b + c) = (a + b) + c = c. Better are these two.

### Theorem A: two kinds or infinitely many
Assume:
1. every state is nothing, or r units of **one** kind k (r = 1, 2, 3, ...), and this name is unique;
2. equal kinds add: (k, r) + (k, s) = (k, r + s);
3. grouping does not matter, and "nothing" changes nothing;
4. every state can be cancelled by some state;
5. the number of kinds is finite, and at least one.
Then there are **exactly two** kinds, and the world is the signed whole numbers. Free order and "equal amounts cancel" come out; they are not put in.

**Proof.** By 3 and 4 the states form a group. By 2 no state returns to nothing, so the group is infinite. By 1 and 5 finitely many cyclic groups cover it. Such a group is cyclic or finite (Baer). So it is the whole numbers. The unit 1 lies on a ray that starts at 1, and -1 on a ray that starts at -1. These two rays fill everything.
**Weakest step.** Baer's theorem, seen only as quoted in later papers. For real amounts I have a similar sketch (a divisible group has no proper subgroup of finite index), less checked.

**Each assumption is needed.** Drop one and a world with other numbers of kinds appears:
| Dropped | World that escapes |
| --- | --- |
| 1 single kind | colour: r + g + b gives nothing; a rest can hold two kinds |
| 2 equal kinds add | Klein's group: three kinds, each cancels itself, two different ones give the third |
| 3 free grouping | the pleccative world |
| 4 all can be cancelled | ranking: the higher kind swallows the lower |
| 5 finitely many | arrows on a grid: kind = direction, amount = number of smallest steps |
The last line is the surprise: **between two signs and full vectors there is nothing.** Never 3, 4 or 17 kinds.

**Rival.** "This only describes the whole numbers." True, and Baer's theorem carries the weight. The gain is the choice "2 or infinite" and the table.
**Test.** Find a world with 3 to 1000 kinds that obeys 1 to 4.

### Theorem B: when does an amount last?
Kinds are dots. Links are "a A + b B -> nothing" or "a A <-> b B", with whole a, b > 0. A charge q lasts if no link changes it: a q(A) = -b q(B) for cancelling, a q(A) = b q(B) for change. In a connected piece a charge other than zero exists **exactly if every ring is balanced**: going round once multiplies q by 1. A ring with an odd number of cancellations never is, **for any weights**.

**Proof.** Go round a ring. Each cancellation gives a minus sign, all other factors are positive. So an odd ring gives a negative factor, never 1.
**Weakest step.** None in the algebra. The physical step is weak: "a difference that lasts needs a charge". In a world that never runs backwards a rest can also last by luck.

**Your attacks.**
- *Weights:* no escape. 20000 random odd rings, none with a charge.
- *Kinds that turn into each other:* they only remove charges.
- *Groups of three and pairs together:* more reactions never add a charge. Three together alone leave two charges. Three pairs among the same three kill both.
- *Infinitely many kinds:* no escape, one odd ring kills its whole piece.
**Checked.** 20000 random webs of links with weights: the ring rule and plain linear algebra agree in all.
**Search.** Balanced signed graphs are classical (Harary). Matching queues know the unweighted twin (arXiv:1404.6677).
**Test.** A web with an unbalanced ring and a nonzero charge.

## What I would do next

1. Critics attack Theorem A and the odd-ring statement.
2. The digger looks for: Baer's theorem in the original; "2 or infinitely many kinds"; the graph rule for pair creation (arXiv:2410.19554, Manley-Rowe for many modes).
3. If they stand, lock the plan for the two sum rules in arXiv:1709.00083, with the loss and calibration model written before anybody opens the matrices.
4. Drop the partner bound as a claim of its own. Keep it as the meaning of "neutral".
