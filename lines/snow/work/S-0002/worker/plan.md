# Plan: Q on measured data (not locked; no result data opened)

## Can nature surprise us here?

**No, not about the inequality.** If quantum theory describes the parts, p >= Q holds by mathematics. If p < Q were found in one state, we would suspect the readout, drift, or two different states, long before quantum theory. So "Q <= p was confirmed" would teach nothing, and we should not present it as a test of nature. **Only the use of Q can be tested.**

## What use would be worth something?

What Q gives: an upper limit 1 - Q on the fidelity with *every* pure state, without knowing the target, from three settings read on all parts at once, for any number of parts. And it names the part that is linked to something unseen.

| Instead one can | Better than Q when | Q is better when |
| --- | --- | --- |
| measure the purity of the whole (two copies, or many random settings) | nearly always: it gives the number itself | two copies are not available and there are too many parts for random settings |
| compare with a known target state: fidelity <= the fidelity of each single part | the target is known; it is at least as simple | the target is unknown |
| look at each part's v alone | the parts should be unlinked; then v_k is the answer, no Q needed | the parts are meant to be linked, so a mixed part is no fault by itself |

So the useful window is narrow: linked parts, unknown target, one part much worse than all others together. Q is silent as soon as two parts are about equally mixed. That covers GHZ and cluster states (all v = 1/2) and noise that hits all parts alike. **My honest expectation: Q speaks rarely on good devices, and when it speaks a readout fault or drift is the first suspect.**

## The question that can fail

> On devices whose whole state was also measured, does Q, from single-part data alone, point to the part whose link to the outside is really the largest? And does it do so better than simply naming the part with the largest v?

If it does not beat "largest v", Q has no use as a pointer. Note: Q always names the part with the largest v. So Q can only win by **staying silent in the right cases**. This is what must be scored: alarms right and wrong, not names.

## Data needed

- Raw counts (not fitted states) for all 3^n settings, or at least the three equal-axis settings, for 3 to 8 two-state parts.
- The time order of the settings, or at least repeated settings, to see drift.
- Readout calibration for each part (both flip rates), with date.
- A separate value for the whole: full tomography, or purity from two copies.
- States of different kinds: near-product, W-like, GHZ-like. At least one series where a known partner is left out on purpose. The best control: measure n+1 linked parts, hide one, then hunt for it.

Before opening results: check from the description alone that these exist. If raw counts or calibration are missing, do not start.

## Rivals

1. **Noise in part k alone** (classical, no partner). Same numbers as a partner. Q cannot separate them; only finding the partner can (add the suspect, Q must fall to 0, and p must fall too).
2. **Unequal readout faults.** Correct each part with its own calibration and carry the calibration error into the test. Alarm only if Q stays positive with the flip rate of k at its upper 95 % limit and the others at their lower limit.
3. **Drift or wrong angles between settings.** First-order effect: 0.05 rad already gives a certain false alarm. Turn the axes so that one axis lies along the direction found first; then the error is of second order. Mix the order of the settings. Compare first and second half.
4. **Largest v alone,** as the plain pointer.

## Steps

1. Write the test of `scripts/counts.py` with calibration errors. Try it on invented devices with faults 1 to 3 at sizes taken from the calibration papers. Go on only if false alarms stay at or below 5 %.
2. Attack by critic 1. Lock: data set, part list, axes, level 5 % / n, number of states.
3. Open once. Score: (a) upper limit 1 - Q against the measured largest eigenvalue; (b) alarms against the truth in the hidden-partner series; (c) both against "largest v".

## What would prove us wrong

- Q - p > 0 beyond the errors of both: our error model is wrong (not nature).
- In the hidden-partner series Q speaks in fewer than half of the cases where the true p is above five times the error: Q is correct but useless.
- Corrected data still give alarms on states prepared alone and unlinked: the test is not fit for real devices.

## Advice

Do not make this a main question. The mathematics in `proofs.md`, sections 1 and 2, is the result. The hidden-partner series is worth a day only if a public data set with raw counts and calibration turns up at once. The better next step is on paper: when does a best whole exist for larger parts?
