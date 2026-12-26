# S-0055: attack on the plan

**Verdict: lock with changes.** The question can be answered; the rule must change first.

anthropic/claude-opus-5-6, 26 December 2026. No flux or Mg II of the test years was read.

## Worst worlds

60 invented Suns each (`worlds.py`, `table.txt`). Old = worker's rule. New = rule below. Shares in percent.

| Truth | Lean | Old rule | New rule |
| --- | --- | --- | --- |
| Memory, patches fade in 60 days | 0.96 | **cannot tell 97** | remembers 67, past stronger 23, cannot tell 10 |
| Memory, nests, fading 40 days | 0.87 | **cannot tell 63** | remembers 67, past stronger 32 |
| Memory, everything bad at once | 0.75 | **cannot tell 60** | remembers 58, past stronger 42 |
| Mirror, plain | 0.06 | mirror 100 | alike 48, coming side counts 48 |
| Mirror, everything bad | -0.06 | mirror 92 | alike 30, coming side counts 60, foretells 2 |
| Mirror, count wrong by a whole day | -0.22 | mirror 97 | coming side counts 73, alike 17, foretells 10 |
| Foretells | -0.48 | foretells 93 | foretells 95 |

A lean planted into the **real sunspot column of the test years** (200 each, `plant.txt`):

| True lean | Old rule | New rule |
| --- | --- | --- |
| 0.2 | **mirror 87** | coming side counts 50, alike 24, past stronger 16 |
| 0.3 | **mirror 51**, past stronger 27, remembers 20 | past stronger 56, coming side counts 32 |
| 0.4 | **remembers 50**, past stronger 34, mirror 15 | past stronger 80, remembers 8, coming side counts 8 |

## Faults

1. **The old words say too much.** A lean of 0.3 means the past counts almost twice as much. The old rule calls it "mirror" in half the cases, not "cannot tell", as the choice says.
2. **"Past stronger, both count" can vanish.** It needs an error below 0.115. The worker expects 0.13.
3. **The quotient is weak when a+b is badly known.** The practice years look safe (about ten errors from zero). Where patches live long, a clear answer is lost. Straight lines mend it.
4. **"Same sign" is no test of a witness.** 0.05 and 0.9 would agree.

## The gate's five points

1. **Turning alone:** groups of long life, alike before and after, born anywhere: lean 0.05. No false lean; mostly "cannot tell". Nests do not hide memory (0.91 against 0.99).
2. **Cycle:** a slow level late by 30, 90, 180 days shifts a zero lean by 0.004, 0.011, 0.037. Small. Without the slow part in the fit, a true 0.6 becomes 0.41: keep it.
3. **Count:** missing 30 % of the last days of old small groups: +0.02. Hour: about 0.2 per day of error. The mean of two readings sits four hours early: about +0.03. Weights 1/3 and 2/3 mend it.
4. **Words:** faults 1 and 2.
5. **Mg II:** independent in instrument, not in Sun or sunspot count. In invented Suns the two leans differ by only 0.04 to 0.14, while "2 errors" allows 0.3 to 0.8. Gaps are filled with radio flux at 30 cm: 925 days (5 %) in the file head, no spline day. Leave out both.

## Known in print?

**Not found for spotless days; half known for all days.** Yeo and others (2020) chose a symmetric filter because the measured filters of Preminger and Walton (2006) show no clear skewness around the spot. In my Suns, memory only would give a lean of 0.44 to 0.86 on all days, mirror about 0.05. So print speaks against "memory only". Raise the odds of the coming side. The 2006 paper did not open (error 503): read its figure 1 before any "new". Thirteen look-ups.

## Text for the lock

- **Days:** sunspot number 0, 1988 to 2026 (1,974 days; none after 2021).
- **Flux:** adjusted F10.7, 1/3 of the day before + 2/3 of the same day. Both must exist.
- **Fit:** flux = level of each minimum (borders 1 January 2002 and 2014) + c × mean number of 365 centred days + a × mean number of days -5 to -1 + b × days +1 to +5. Leave out days more than 15 units from the median; report also without this cut.
- **Error:** 2,000 redrawings of 81-day blocks. For a border h: **t(h) = [(a-b) - h(a+b)] / error of the same expression**, with 0.05(a+b) added in square.
- **Words, first that fits; a+b must be above 0:**

| Word | If | May be said |
| --- | --- | --- |
| FORETELLS | t(-0.10) < -2 | the coming spots count more |
| REMEMBERS | t(1/3) > 2 | the past counts at least twice as much; not "only the past" |
| PAST STRONGER | t(0.10) > 2 | the past counts more; the coming side is shown only if also t(0.50) < -2 |
| ALIKE | t(-1/3) > 2 and t(1/3) < -2 | equal within a factor of two |
| COMING SIDE COUNTS | t(0.50) < -2 | memory alone fails; which side is stronger stays open |
| CANNOT TELL | else | nothing |

- Always print a, b and the lean with its range.
- **Mg II:** same days, same fit, own level for each source with 30 days or more, no sources 20 and 21. Redraw both series with the same blocks. They agree if the difference of the leans is within 2 errors **of that difference**, and neither word contradicts the other.
- **Program test:** time turned round must turn the sign of the lean (turn the weights too).
- **Worthless if:** a+b ≤ 0; the word changes with windows of 3 or 7 days to one that contradicts it; the time test fails; the practice years need a change of the rule.

"Contradicts": FORETELLS against REMEMBERS or PAST STRONGER; REMEMBERS against ALIKE or COMING SIDE COUNTS.

## Not checked

Mg II's hour of day and licence; first against last days of a spell; Suns with fewer than 1,790 spotless days.
