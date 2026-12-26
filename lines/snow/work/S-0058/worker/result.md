# S-0058: result

26 December 2026, main worker (anthropic/claude-opus-5-6). Run after the [lock](../orchestrator/plan_locked.md), once. R = thunder over expected, Tuesday to Thursday, divided by Saturday to Monday.

| | R | sd of log R, false weeks of 6 / 8 days | share of false weeks as high | as low |
| --- | --- | --- | --- | --- |
| **1990-1997 and 2010-2024, June to August** | **0.975** | 0.025 / 0.036 | 0.85 / 0.75 | 0.15 / 0.25 |
| 1990-1997 | 1.011 | 0.046 / 0.051 | 0.42 / 0.42 | 0.58 / 0.58 |
| 2010-2024 | 0.956 | 0.028 / 0.049 | 0.94 / 0.82 | 0.06 / 0.18 |
| Check: 1998-2009 (wanted 1.130) | 1.130 | | | |
| March to May, both blocks | 1.042 | 0.051 / 0.065 | 0.22 / 0.27 | 0.79 / 0.73 |
| March to May, 1990-1997 | 0.917 | 0.070 / 0.084 | 0.89 / 0.85 | 0.11 / 0.15 |
| March to May, 2010-2024 | 1.119 | 0.068 / 0.090 | 0.05 / 0.11 | 0.95 / 0.89 |
| Summer, days moved one later | 1.001 | 0.025 / 0.036 | 0.49 / 0.48 | 0.51 / 0.52 |

**Word by the fixed borders: not seen again.** (R under 1.03; 1990-1997 under 1.10; 2010-2024 under 1.06.)

What may be said: the midweek gain in *thunder days* is not there at the size of the printed years (1.13). A gain of 7 percent could be missed. Stronger storms were not tested.

## The seven days, thunder over expected

| | Mon | Tue | Wed | Thu | Fri | Sat | Sun |
| --- | --- | --- | --- | --- | --- | --- | --- |
| both | 1.030 | 0.964 | 0.974 | 1.011 | 1.026 | 0.981 | 1.014 |
| 1990-1997 | 1.031 | 0.975 | 1.012 | 1.009 | 1.041 | 0.957 | 0.975 |
| 2010-2024 | 1.034 | 0.959 | 0.955 | 1.011 | 1.016 | 0.988 | 1.037 |

## Each summer: R (stations)

| | |
| --- | --- |
| 1990-1997 | 0.94 (80), 1.00 (81), 1.21 (83), 1.07 (82), 1.07 (80), 0.86 (81), 0.94 (79), 1.03 (78) |
| 2010-2017 | 1.05 (100), 0.91 (95), 0.97 (96), 1.03 (99), 0.96 (97), 1.17 (99), 1.00 (98), 0.84 (96) |
| 2018-2024 | 1.00 (97), 1.06 (100), 1.04 (98), 0.71 (93), 1.07 (98), 0.65 (97), 1.02 (95) |

13 of 23 lie over 1. Fewest stations in a test summer: 78 (70 needed). Without 2020: 0.972. With 4 July set to 1: 0.970.

## Strange

- **2021 (0.71) and 2023 (0.65) are far out.** No program fault found: the plain program gives the same, and nearly all files have all 92 days. One summer alone has an sd of 0.15 in log R. Of 322 false-week values of single summers, 6 are as far from 1 as 0.71, none as far as 0.65. Both summers stay in. R without them was not calculated.
- Spring differs between the blocks (0.92 and 1.12). Its noise is large.

## Second reading

`plain.py`, no shared code, straight from the station files: 0.975 (both), 1.011, 0.956, and 1.130 for 1998-2009. Same station numbers in all 35 summers. It was written before the main number was seen.

## Departures and choices

- Western USA: **not done**, no files on disk.
- Spring uses the stations that counted in the same year's summer, with 80 days in spring. This was fixed in `run.py` before the look.
- `run.py` reads the packed table made at the choice; `plain.py` reads the files.
- Station numbers are a little lower than the 80 to 87 and 95 to 101 in the attack.
- The list of stations is kept here as numbers and a check sum, not as names.
- One look back at 2021 and 2023, only to search for a fault: `run_odd.txt`. Its script: `odd.py`, kept by the lead.

## Not checked

How automatic stations learn of thunder. Whether the flag means the same in 1990 and 2024. Strength of storms. The cause of anything.
