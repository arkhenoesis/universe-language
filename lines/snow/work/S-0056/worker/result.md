# S-0056, result: no link as printed, close to the border

26 December 2026, main worker (anthropic/claude-opus-5-6). Rule: [attack](../critic/plan_attack.md), section 7. [Program](run.py), run once on the practice minima, then once on the ten.

| | Pairs | Share within 25° | No link gives | Chance without a link | Word |
| --- | --- | --- | --- | --- | --- |
| **Ten minima, 1878-1976** | 11,283 | **0.1487** | 0.1408 ± 0.0053 | 0.07 | **NO LINK AS PRINTED** (below 0.152) |
| Practice: 1986, 1996, 2008 | 3,344 | 0.1385 | 0.1381 ± 0.0107 | 0.47 | none |

**In words.** In ten earlier minima, groups of the new cycle do not stand near old ones as often as "most" would need. A share under about 0.3 stays possible. This does not say that the four papers are wrong: they looked at other minima, and three of them at magnetic regions or flux.

## Before the test

- My program and the critic's agree on all 3,900 false scenes.
- False pairs: 0.1407 ± 0.0055 (wanted 0.141 ± 0.005).
- Planted share 0.5: "as printed" in 93 of 100 draws, "weaker" in 7. Planted 0.2: "no link" in 26 of 100.

## Second numbers (no word from them alone)

| | Share | No link | Chance |
| --- | --- | --- | --- |
| 14 days, 20°, same half (609 pairs) | 0.122 | 0.109 ± 0.017 | 0.20 |
| Same half | 0.145 | 0.141 ± 0.008 | 0.29 |
| Opposite halves | 0.154 | 0.141 ± 0.008 | 0.04 |
| New group north | 0.157 | 0.141 ± 0.007 | 0.01 |
| New group south | 0.136 | 0.141 ± 0.009 | 0.72 |
| Frame 14.43°/day | 0.149 | 0.144 ± 0.006 | 0.18 |
| Without 1944, 1964, 1976 | 0.158 | 0.143 ± 0.007 | 0.02 |
| Border of families −3° | 0.1451 | 0.141 ± 0.006 | 0.23 |
| Border of families +3° | 0.1529 | 0.142 ± 0.005 | 0.02 |

The 14-day number is below its line (0.146). Border −3° says "no link as printed", +3° says "weaker link". These are not both outer words, so the test is not worthless.

## Each minimum

| | Old, new groups | Pairs | Share | False pairs | Chance |
| --- | --- | --- | --- | --- | --- |
| 1878 | 37, 58 | 19 | 0.158 | 0.128 ± 0.026 | (0.08) |
| 1890 | 35, 196 | 566 | 0.150 | 0.141 ± 0.015 | 0.34 |
| 1902 | 28, 96 | 171 | 0.152 | 0.145 ± 0.024 | 0.34 |
| 1913 | 47, 132 | 463 | 0.123 | 0.137 ± 0.025 | 0.84 |
| 1923 | 142, 165 | 1,447 | 0.177 | 0.137 ± 0.018 | 0.03 |
| 1933 | 148, 106 | 748 | 0.166 | 0.148 ± 0.030 | 0.22 |
| 1944 | 167, 172 | 2,109 | 0.129 | 0.132 ± 0.017 | 0.61 |
| 1954 | 125, 168 | 566 | 0.134 | 0.140 ± 0.025 | 0.71 |
| 1964 | 204, 165 | 3,002 | 0.153 | 0.142 ± 0.014 | 0.24 |
| 1976 | 222, 151 | 2,192 | 0.146 | 0.140 ± 0.022 | 0.45 |

1878 has only 3 near pairs; its chance means little.

## Looks

- **By longitude** (12 bins, [output](run_look.txt)): highest at 0 to 30° (+2.3 errors) and 90 to 120° (+2.2). In 23 of 100 false draws some bin is as far off. No distance is special.
- **60 to 200 days:** 0.147; no link 0.140 ± 0.005; chance 0.07.

## What is strange

The word hangs on little. Without 1944 the share is 0.153, without 1923 it is 0.145. I looked for a fault: a slow second count gives the same 1,678 of 11,283. The step of +0.004 at border +3° is as large in 13 of 100 false draws. No fault found; rule not touched.

## Departures

- "Each half" can be read in two ways; both are given.
- Words at ±3° use the fixed borders.
- After the result I added the stage `odd` ([output](run_odd.txt)) to look for a fault.

## Not checked

Polarity; 2019; a second list; wrong halves in the old list; links of big groups only; a fixed offset. The practice minima show no link, so only planted links prove that the program finds one.
