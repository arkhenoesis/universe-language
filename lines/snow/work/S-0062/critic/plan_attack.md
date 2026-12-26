# S-0062: attack on the plan. Lock, with changes

26 December 2026, critic, anthropic/claude-opus-5-6. Practice stars only, each turned round by a coin that was not stored. No arrow seen, no request sent.

## What I found

| Point | Result |
| --- | --- |
| Practice counts | Come back: 7 usable (the worker's 6 and J1110-5637), 5 "truly silent" by the old rule, error of A 0.05 to 0.13 |
| **"Truly silent" was too loose** | Pulses that are only weak give about 0.11 to 0.17 inside "silences" at low noise. 0.1 stands at the edge: at noise 0.1, 48 of 120 such stars passed. New rule: 0 of 1,493 pass, true silences pass 500 of 500. Practice: 4 stars |
| Cut pulse | A pulse with one hump gives at most about 0.03, even if every switch falls inside the pulse. Bad shape: weak early part (25 percent), gap, strong late part: 0.13. The 31 practice shapes: -0.02 to +0.02, mean 0.002 |
| Leaving out the next pulse | Cures it, but costs about 40 percent of the arrow. Better: a **cut number** from each star's own shape |
| Short bursts | A is exactly "start of burst minus end of burst". Bursts of 2 give 0; of 3, 4, 5 a third, a half, four fifths of a true arrow. They only dilute. Keep them |
| Interval by drawing stars | Too narrow: 2 to 4 false alarms in 100, not 1. Use the t interval |

## Main number: power in percent (99 percent interval)

| True mean, spread | 25 stars | 40 | 60 |
| --- | --- | --- | --- |
| 0.1, 0.2 | 31 | 56 | 79 |
| 0.2, 0.2 | 95 | 100 | 100 |
| 0.2, 0.4 | 39 | 65 | 85 |

Weighted mean: equal. Share above 0: weaker (37 instead of 65), except with a few wild stars. **Keep the plain mean.** 25 stars find only a large, common arrow.

## List

| Rule | Stars | GB | Truly silent expected |
| --- | --- | --- | --- |
| signal 12 | 263 | 3.5 | 38 |
| **signal 12, period 0.5 s or more** | **177** | **2.2 (at most 2.8)** | **39 (11 to 84)** |

The period rule rests on 4 practice stars, all slower than 0.5 s.

## Truth against word (percent of 100 trials; 40 stars, in brackets 25)

| World | Arrow at silences | Every dip | Dips open | Cut not excluded | None | Own / cannot tell |
| --- | --- | --- | --- | --- | --- | --- |
| No arrow | 0 (0) | 0 | 1 (0) | 0 | 99 (97) | 0 (3) |
| 0.1, spread 0.2 | 52 (27) | 2 (2) | 6 (5) | 0 | 1 (0) | 39 (66) |
| 0.2, spread 0.2 | 95 (87) | 5 (6) | 0 (3) | 0 | 0 | 0 (4) |
| Each its own, 0.4 | 0 | 0 | 0 | 0 | 0 | 100 (100) |
| Cut, all stars one hump, peak at 0.25 | 0 (1) | 0 | 2 (0) | 15 (2) | 83 (88) | 0 (9) |
| Cut, all stars weak early part | 1 (1) | 0 | 0 | 99 (99) | 0 | 0 |
| Arrow at every dip | 0 (0) | 100 (100) | 0 | 0 | 0 | 0 |
| Interference, sudden start, slow end | 7 (8) | 85 (55) | 8 (36) | 0 | 0 | 0 (1) |

Reverse words are counted with their mirror. Worst: interference; the quiet part must catch it (not simulated). At 40 stars the rows without cuts ran with noise under 0.15 and the silence rule without the noise term.

## Wording for the lock

1. **Stars.** Owners' list: signal 12 or more, period 0.5 s or more, name not practice (sha256), not on the digger's list: 177. First record of each.
2. **Window, energy, noise.** As in `energies.py`: total light; round the peak of the smoothed mean pulse, down to 5 percent of it. Energy: window mean minus quiet mean, divided by the star's mean pulse.
3. **Silent pulse:** energy under 0.2. **Silence:** one or more in a row, with 2 real pulses of 0.2 or more directly on each side, inside the record. Missing pulses are never silent.
4. **A** = mean over silences of (mean of first 2 after minus mean of last 2 before).
5. **Usable:** noise under 0.16, 8 silences or more.
6. **Truly silent:** mean energy of all silent pulses in the silences used, plus s·φ(0.2/s)/Φ(0.2/s) (s = noise; bell curve and its sum), lies within ±0.05. Only these stars decide.
7. **M** = plain mean of A over these stars. Error: t interval over stars, 99 percent.
8. **Cut number C** of a star: `cut2` in `extra.py`.
9. **Dip:** pulses in a row under 0.7, none under 0.3; 2 pulses of 0.7 or more on each side; no silent pulse within 5. **Q** = A at dips, stars with 5 dips or more.

**Words, the first that fits.** "Clear": M's interval leaves out 0. Rows 3 to 7 need that.

| Word | Rule |
| --- | --- |
| Worthless | quiet part: the same A there, 99 percent interval leaves out 0 |
| Too few | under 15 truly silent stars |
| Arrow, cut pulse not excluded | interval of A minus C holds 0 |
| Arrow, dips open | under 8 stars with Q |
| Arrow at every dip | Q has the same sign, 95 percent. |
| **Fade and bang** (or **reverse**) | A minus Q has the same sign, 95 percent. "In most stars" only if 60 percent or more share it |
| Arrow, dips open | the rest |
| No common arrow of 0.1 or more | interval inside ±0.1 |
| Each star its own | more stars with own p under 0.01 (t test over silences) than chance gives (p under 0.01). Common direction stays open |
| Cannot tell | the rest |

If "no common arrow" and "own" both fit, say both. "Runs down" only if A with the next pulse skipped is also clear at 99 percent; else "weaker in the last pulse". Always show: bursts of 4 or more, ranks, all usable stars. They change no word.

**Known case.** B0818-41, after the lock. A below 0 by 2 errors: stop, look for a sign fault. Not usable, or unclear: go on and say so.

**Order.** Faults on practice; lock; known case; load; test once.

**Loading.** One file at a time, 5 seconds pause, plain client name. Refused: stop. Broken: one second try. Note SHA-256. Stop at 3 GB, in the order of sha256 of the name.

## Not checked

Real interference; the quiet check on real records.
