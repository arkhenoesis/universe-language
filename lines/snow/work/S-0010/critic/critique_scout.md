# Critique of the scouting for S-0010 (digger/numbers.md, section 2)

25 December 2026. Critic 1. Written by: anthropic/claude-opus-5-6. Checks: [scout_checks.py](scout_checks.py), [scout_checks.out](scout_checks.out).

**Verdict: section 2 is not a question for an iteration.** The rule is in print (Dickenstein and Tobis, arXiv:0904.2600, found by the coordinator; I have not read it), its counting question is empty as worded, and the short reason covers one third of the claim.

## The short reason for clm-exavkdwc

| Question | Answer |
| --- | --- |
| Is it right? | **Yes, for real numbers.** The motions that keep three answers are signs. The three pair signs multiply to plus. Four patterns, and three averages 0 plus sum 1 fix each pattern at exactly 1/4. So at least four results, each at most 1/4 |
| Mixed operations, not only sign flips? | **Covered, but not by the short reason itself.** In exact undoing every result is, for the thing, a reversible motion with a fixed chance. That is the lemma after (U) in PROOF.md (linear on both sides, so the chance is constant). The short reason must quote it |
| More than four results? | Covered: the *total* chance of each pattern is 1/4 |
| Is it complete? | **No.** Missing: quaternions and octonions; that complex numbers need at least three (it only shows that three work; Theorem 3 gives the bound); the 8/9, which speaks of three results that do *not* undo exactly |
| Simpler than the original? | For real numbers yes: no trace needed, and it says a little more (exactly 1/4, not at most). The original handles R, H and O with one bound. Its line "Reached: the signs ..." already has the four patterns |

**The wrong lesson is "own opposite".** Quaternion phases are not their own opposites. They even contain the third roots of one. Still four results are needed. Why three fail there: a quaternion link feels the phases of both ends as difference **and** as sum. With turns 0, 1, 2 thirds the pair (1,2) has sum 3, so nothing averages out: that link keeps half of its trace, the other two vanish (computed). So "real worlds need four because a sign is its own opposite" is true, but it is not what separates complex numbers from the rest. clm-kmm94wtp says the same in its last sentence: quaternions pass its test too.

*Use:* one remark beside the claim, "for real numbers in two lines". Not a finding.

## What I had already done on the rule (short)

- "Exactly if every kind is its own opposite" needs four or more places, all linked. A square without diagonal has no trio: k = 2 has 2 worlds, trios see 1. A trio with a tail is told completely by its trio, for k = 3 and 4 too.
- For endless kinds "own opposite" is the wrong word. The right one: a trio tells something exactly if **not every kind is twice another**. Whole numbers: trios give even or odd, though only 0 is its own opposite. Sizes and circle phases: nothing.
- **"Can somebody inside count the kinds?" is empty as worded.** If the private unknowns are of the same k kinds, single readings already lie on k marks: no rounds needed. If the unknowns are any phase, trios tell nothing for any k, so also not "even or odd". Quartets then give only the group that *their own values* generate: a lower bound for the number of kinds, never the number.

## Is anything left for an iteration?

**The smallest version that is a real question:** k kinds as phases, private unknown phases on the whole circle, no direction, noise s on each link, n places. How many places are needed to count the kinds?
- By hand: multiply all readings by q. For q = k the kinds drop out and one strong pattern remains, of strength L = exp(-k^2 s^2/2) sqrt(n). It stands out when L > 1. So **n of about exp(k^2 s^2)** places are needed. Counting by quartets has the same border, since n^4 quartets carry the signal L^4.
- Small test: L = 0.7 and 1.0: never found; L = 2.5: always; L = 1.5: always with 300 places, 0 to 20 % with 50. (I lowered my first cut-off after seeing that it lay above the expected value for L = 1.5.)
- **Serious rival, and it wins:** this is known technique. Undoing a k-fold phase by the k-th power is standard in radio receivers [memory]. Limits for noisy phases between pairs, with several multiples q, are a field of its own: [Perry and others, arXiv:1609.05573](https://arxiv.org/abs/1609.05573), [Gao and Zhao, arXiv:1901.08235](https://arxiv.org/abs/1901.08235), [Kireeva and others, arXiv:2406.03424](https://arxiv.org/abs/2406.03424) (seen in search results only).
- What is left: "without direction", and k unknown. Both look like small changes to known proofs. **An exercise of a day, not an iteration.**

**With a law on the links** there is more, but we already have it: S-0009 is exactly this case. Private contact resistances drop out in quartets, and conductance >= 1 is the law that makes the quartets say something. There a named open question remains: **two inner contacts on an uneven sheet** ([critique_inner](../../S-0009/critic/critique_inner.md)). It is small, sharp, and can fail. It has a rival: the law may hold only for the rim, because the growth proof needs all contacts on one circle.

**Advice.** Do not open S-0010 on numbers or on "own opposite". Take the two inner contacts as a last step of S-0009, with a search for a counterexample first, or leave this subject. The table in section 1 of numbers.md is useful as a page of its own: it says honestly which number patterns have a reason.
