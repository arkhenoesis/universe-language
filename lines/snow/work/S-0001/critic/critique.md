# Critic 2 on S-0001

25 December 2026. Under attack: `record.md`, `line.md`, and the proofs in `worker/audit.md`. Own programs: `break_ab.py`, `border_and_bound.py`, `cuts.py` with their `.out`.

**In short.** Theorems A, B, E, F and the bound in point 4 stood. The words around them did not all stand: four sentences are wrong or claim too much newness, and must be repaired.

## Must repair

**1. The border for random items is stated wrongly.**
Sentence: "without one it stays bounded; two equal kinds are the border, where it grows like a square root (Basrak, Theorem 1)".
- Basrak, Theorem 1(ii), has the border at mu_1 = mu_2 + mu_3: *one kind has exactly half*. Two equal kinds are the border only if there is no third.
- Own run, mean rest after 400, 1600, 6400 items: shares (.4, .4, .2) give 2.3, 2.2, 2.3 (no growth). Shares (.5, .25, .25) give 15, 31, 63 (square root).
- "Stays bounded" is also too strong. Basrak says "tight in distribution". The largest rest met so far keeps growing: 9.5, 12.8, 16.2 for (.4, .4, .2).

**2. Point 3 on the known total lacks its condition, and is false for two kinds.**
Sentence: "A known total halves the needed push for exactly three kinds and does not help for more (audit, F)."
- Theorem F says this for *balanced* states only. For all states of three kinds the push stays S. Brute force on whole numbers, n = 3, S = 8: balanced states are told apart from B = 3 on, all states only from B = 7 on.
- For two kinds a known total helps most of all: from "never" to "no push needed" (audit, F, first line). The audit's own closing line "helps only for exactly three signs" has the same fault.

**3. The inequality of point 4 is published. The record presents it as an own step and does not say so.**
Sentence: "In one step: if the whole is mixed, 1 minus its largest eigenvalue is at least Q(v)."
- X. Shi, arXiv:2205.13043, Theorem 3: for a pure state of parts of any size, 1 minus the largest eigenvalue of one part is at most the sum of the same number over the others. Eq. (13) there defines exactly this v. Add the partner that makes the whole pure, and it is the record's inequality.
- `S-0002/creative/ideas2.md` already names this paper. The record does not. "Known" stands only before the qubit theorem of 2003.

**4. Point 1 gives away too little. Both bounds are known, not only the lower one.**
Sentence: "The lower bound is known (mergeable summaries); we found no earlier work for the exact set".
- Agarwal et al., Lemma 2.1 (kept under merging by Theorem 2.2), with one counter: f^ <= f <= f^ + (S - r)/2. For the winner this gives r <= v_i and r >= 2v_i - S. For every other kind j, where f^ = 0, it gives r <= S - 2v_j. These are all three bounds.
- So only "every value of the right parity is reached" is left. That is one line: pair x units among the others and cancel the rest against i; then r = 2v_i - S + 2x, with x from 0 to the largest matching of the others. The largest matching between unequal kinds is min(floor(T/2), T - M), T the total and M the largest of the others. I believe this is standard (Sitton 1996, complete multipartite graphs), but I could not open that paper.
- Say: "bounds known; that they are filled is a short remark for which we found no source".

## Should repair

**5. "631, 368 and 378 crowds" sounds like much more than it is.**
Up to names and absent kinds they are 53, 44 and 41 different crowds. With three or more kinds present: 33, 25 and 27, and these overlap. All three programs also use the same recursion (split the count vector in two). My program merges any two members of a list instead, with and without a zero item, and with one-pass orders apart: 350 cases, no difference. The theorem rests on its proof, not on these counts.

**6. "No false numbered proposition" does not fit "one condition missing" (twice).**
As worded, stage 4 R4 divides by zero for the full pattern, and stage 7 section 2 can give negative amounts. A statement that fails without a condition is false as worded. Say: "none that a small added condition does not repair".

**7. In the stage 7 row the missing condition sits on the wrong statement.**
Sentence: "hidden state and unknown sensor found together | proved, one condition missing (patterns not negative)".
The condition is missing in section 2 (two pairs can look the same). The joint reconstruction (section 4) is complete and allows signed sensors. It needs "not all columns equal" and holds only up to a common scale; the archive says both, the record neither.

**8. The best part of stage 7 for this programme is left out.**
Section 3 proves that controls which keep both the total and the uniform state can *never* separate state from sensor, however many are used. One control that keeps only the total can. The digger calls this a classical example of clm-qd9bwk8k, clm-6f8rmqpu and others. The record cites those claims but not this theorem, and calls point 4 the closest.

**9. Stage 1 is judged unfairly: "the first two yes, the last no".**
- "n strong pushes give v back" is false for two kinds. So by the table's own question it does need at least three.
- The archive draws a consequence that the record drops: if all strong pushes must stay predictable, no smaller memory than the full list of n amounts will do. For two kinds one number is enough. That is the exact price of repairing the lost order-freedom. The proof is easy (rank of J - 2I), but the jump from one number to n is real. The digger says so in its section 5.
- It also contradicts "One thing needs it".

**10. The first rival is worded wrongly.**
Sentence: "A vector of ordinary counts says everything that the remembering version says, and more."
The remembering version *is* that vector plus a readout, and by stage 1 pushes show all of it for n >= 3. "And more" is true only of the readout Q alone.

**11. "For three or more kinds the end depends on the order" (`line.md`; the same in the short answer).**
It *can* depend. With amounts (1,1,1,1) every order ends at zero. With a majority the winner is fixed and only the size may change.

**12. "merging is that of Misra and Gries".**
The summary is theirs; the merging is Agarwal et al. 2012. The digger has it right.

## Remarks

**13.** Stage 6: "The archive names another paper". It gives the theorem numbers 2.22 and 2.23 to Jaming and Kolountzakis, but it also lists the right paper. Section 2 of math/0207051 ends at 2.9, so the correction itself is right.

**14.** The row "Stages 4, 5 ... one condition missing": it is missing in stage 4 R4 only.

**15.** An error in the archive that the audit missed, small: stage 4 R3 says that rational inputs allow no robust inverse because rationals are dense. For p = 3 this is wrong: with known total the phase fixes even real v, stably (its own kernel dimension p - 3 is 0).

**16.** Point 3, "no map into a group": the constant map is one too. The proof gives more than is said: any associative target will do, because the image is then a group.

**17.** "Within 1 in 10,000 of the bound" is a difference, not a ratio. The climbing test adds little, since a proof exists. The record should point to that proof (`creative/ideas.md`, idea 2). It also leaves out that for two-state parts the bound is reached.

**18.** The four-part counterexample had no saved output and a search stopped by the clock. Repeated with a fixed seed: cuts 0.235 and 0.269, combined 0.667. The claim stands.

## What I tried to break and could not

- **A.** Line by line, all three bounds, the matching with blocks no longer than c, and the parity. No gap. Program: item 5; amounts cut into halves, 5 of 5.
- **B.** Before they meet, each big item has met only sign 1, with sum at most A < K. So it never reaches zero and never changes sign. They always meet, at the latest in the last step. If they leave zero (p = q), the end is zero only if nothing is left, so p = A/2. One-pass orders suffice for "yes", and "no" covers all trees. 329 lists, 80 with a partition: trees, one-pass orders and partition agree. K > A is really needed: with K <= A the reduction fails in 27 cases.
- **E.** Holds.
- **F.** Holds as stated in its theorem. Only the summaries of it are wrong (item 2).
- **Point 4.** Proof: take the top state of the whole, weight 1 - g. Projecting the other parts on their top states loses at most the sum of the other v_j. What is left of part 1 is one definite state, so v_1 <= g + sum of the others. This holds for parts of any size. 24,958 other states (2 to 4 parts, up to 5 levels, classical, near-product and random), 8,173 with a rest above zero: none crossed the bound beyond rounding (3e-15).
- **"Something unseen takes part, or the whole is a mixture"**: right, for exact numbers from one and the same state.
- **v_i <= 1/2** need not be added for two-state parts: 1 minus the largest eigenvalue cannot exceed 1/2 there.
- **The archive.** I checked the formulas and examples of all seven reports by hand and ran all seven checkers. Stages 2 to 7 gave their recorded files byte for byte; stage 1 has no such file, but its counts agree with its text. 119,630 is right.

## Literature opened at the source

| Statement | Result |
| --- | --- |
| Basrak 2010, eq. (4), not associative, k - 1 inverses | right, p. 1139 |
| Basrak, Theorem 1 | reported wrongly, item 1 |
| Keleti and Kolountzakis, Cor. 1.1, Thms 2.22, 2.23 | right |
| Higuchi, Sudbery, Szulc (abstract only) | right |
| Mergeable Summaries, Lemma 2.1, Theorem 2.2 | gives more than the record admits, item 4 |
| Shi, arXiv:2205.13043, Theorem 3 | missing in the record, item 3 |
