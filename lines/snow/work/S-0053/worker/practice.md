# S-0053, practice: the finders give too few events. Stopped before the test years

26 December 2026, main worker (anthropic/claude-opus-5-6). Opened: the format page and 1997, 2002, 2009. **No test year was fetched.** Size was not looked at against supply; only events, gaps and pairs were counted.

| Step | Finder A: 1997, 2002, 2009 | mean a year | Finder B: 1997, 2002, 2009 | mean a year | Inside 1,000 to 2,500? |
| --- | --- | --- | --- | --- | --- |
| **100 nT (locked)** | 1073, 1345, 406 | **941** | 1093, 1320, 509 | **974** | **no, both** |
| 90 | 1206, 1492, 475 | 1058 | 1169, 1409, 557 | 1045 | yes, barely |
| **80 (proposed)** | 1349, 1666, 549 | **1188** | 1260, 1496, 610 | **1122** | yes |
| 60 | 1743, 2128, 768 | 1546 | 1472, 1718, 759 | 1316 | yes |

All steps: `step_counts.txt`.

## Proposed change, the one the plan allows

**80 nT in place of 100 nT, in both finders.** In A the second condition goes down with it, as in the code: still 64 nT down (0.8 of the step). Chosen by counts only: the largest round step (in tens) with both finders at least 10 percent above 1,000.

Two readings of the plan are mine; the lead must agree or correct them:

1. "Events a year" is the mean over the years, as in the critic's program. Year by year, 2009 (very quiet) fails at every step I tried, down to 50 nT.
2. "The step of 100 nT" is the number in both finders. If it means finder A only, B stays at 974 and the rule cannot be met.

## Gaps

| | 1997 | 2002 | 2009 |
| --- | --- | --- | --- |
| Supply missing | 7.1 % | 5.8 % | 8.7 % |
| AL missing | 0 | 0 | 0 |

The share is like in the invented worlds (about 10 percent), **but the gaps are many and short:** 5,176 in three years, 64 percent of them one single step of 5 minutes. So they hit many more pairs. At 80 nT, 58 percent (A) and 61 percent (B) of the pairs of the 2-hour cut are lost. Used: 74 (A) and 128 (B) a year.

Only for information: at 100 nT, filling single missing steps would raise the pairs from 62 to 108 (A) and from 124 to 206 (B) a year. The plan does not allow it, and I did not do it.

## Invented worlds again

21 years, 12 cases for each of 28 worlds, fresh numbers, the true pattern of gaps. Share of cases, both finders. (With the critic's gaps nearly the same: `worlds_again.txt`, `worlds_matched.txt`.)

| Truth | Cases | 80 nT: first forecast says | then second passed | As many events as on Earth: first forecast | then second passed |
| --- | --- | --- | --- | --- | --- |
| No memory, no store | 36 | floor 0, ceiling 0 | 0 | 0, 0 | 0 |
| Memory, no store | 144 | floor 0.15 | 0.01 | floor 0.21 | 0.02 |
| Share released | 36 | floor 0.33 | 0.31 | floor 0 | 0 |
| Both ends loose | 12 | floor 0.17 | 0.17 | floor 0 | 0 |
| Clock | 12 | ceiling 0.92 | 0.25 | ceiling 0.92 | 0.17 |
| **Ceiling** | 48 | ceiling 0.77 | 0.67 | ceiling 0.92 | 0.60 |
| **Floor** | 48 | floor 0.81 | 0.81 | **floor 0.60** | **0.27** |

Ceiling and floor were never confused; the finders never gave opposite names.

**Why the last two columns.** The invented worlds are livelier than the Earth: at 80 nT they mostly show 1,700 to 3,000 events a year, the Earth about 1,150. So I ran them once more with a step for each world that gives the Earth's number. Then only the larger events are found, the "last event" is often not the true last one, and a true floor is missed more often. If the Earth too has many small events that the finders miss, **"no steadier end seen" is weak against a floor**: 40 percent of true floors end there. This was not in the plan and should be known before the test.

## Program

- `omni.py` reads the files. Supply = V B² sin⁴(θ/2), field in GSM, as in `worlds.py`. Five invented lines: right (`check_reader.py`). Three printed lines (1997 lines 50000 and 80000, 2009 line 30000) worked out with a separate calculator: 10831.4, 61.10 and 4682.4, the same as the reader.
- `run.py` imports finders, forecasts, BACK and AHEAD from the critic's files. On two invented worlds all 40 numbers are the same (`prove.txt`).
- The whole test mode was run once on an invented world with the calendar of the test. It works.

## Fixed now, before the test

- Any missing value of supply or AL is a gap. AL is bridged by a straight line only so that the finders can run.
- 2002 and 2009 are one long gap each; no pair crosses them.
- Odd, even, quiet and active years: all other years are set to gap.
- Quiet and active (a look, not a test): the 10 years with the smallest and the 10 with the largest mean depth of AL; the middle one is left out.
- Errors of the first forecast: groups of 10 days drawn again 400 times; also groups of 30 days.
- "Opposite signs beyond 0.12": one sum above +0.12 and the other below -0.12.

## To go on

The lead agrees to the step, writes it down and pushes. Then: fetch the 21 years, `python3 run.py test OUT.npz`, once.
