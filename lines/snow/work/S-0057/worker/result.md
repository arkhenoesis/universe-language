# S-0057, the count

26 December 2026, main worker (anthropic/claude-opus-5-6). Plan: [plan_locked](../orchestrator/plan_locked.md).

| | R | 95 of 100 swaps | as high by chance |
| --- | --- | --- | --- |
| 2001-2006, the paper's years (check) | 1.228 | | |
| **1975-2000 and 2007-2024, 44 years** | **0.996** | 0.92 to 1.14 | 0.68 |
| Paper's poles, 15 years | 0.984 | 0.84 to 1.19 | 0.56 |
| Other poles, 23 years | 0.992 | 0.86 to 1.19 | 0.59 |
| 1975-2000 | 0.985 | 0.90 to 1.17 | 0.71 |
| 2007-2024 | 1.022 | 0.85 to 1.21 | 0.45 |
| March to August | 0.950 | 0.89 to 1.18 | 0.84 |
| Daily-mean direction | 0.998 | 0.92 to 1.14 | 0.65 |

**Word by the rule: not seen again.** In 44 years not used by the paper, British thunder is as frequent on days when the Sun's field points toward the Sun (T) as on days when it points away (A): **R = 0.996**. The error is about 6 percent, so 0.89 to 1.11 fits.

The poles differ by 0.06 sd. The rule (R under 1.10, paper's poles under 1.15, poles within 1.96 sd) holds in all three parts.

**What may be said:** "Not seen at the printed size in this record." Not "wrong": a link in summer only, or on big days only, would be missed in a quarter to a third of the cases (critic).

## Years and stations

Written down before any field of 1975 to 2000 was loaded: [thunder_alone.txt](thunder_alone.txt). All 44 test years pass, with 44 to 84 stations and 148 to 896 station-days of thunder.

## Program check ([check.txt](check.txt))

- 2001-2006: 1.228 (asked: 1.23 within 0.03); raw 1.285.
- Swapped years, true pairs wiped out: middle of R 1.020, sd of log 0.056. False alarms with no link: 5.8 percent above the 95 percent border; "seen again" in 2.0 percent.
- Planted 1.37: found in 600 of 600 worlds. Planted 1.23: "seen" 91 percent, "not seen" 1.2.

## Told in any case ([looks.txt](looks.txt))

- Days: T 6075, A 6046, neither 2199, unknown 1752 (all but 3 before 1995).
- Single years go from 0.35 (1996) to 1.70 (1988). 24 of 44 lie above 1.
- Raw ratio without season: **0.944**.
- Single days shuffled, as the paper did: sd 0.048, as high 0.53. Our swaps: sd 0.057, as high 0.68. Day shuffling makes the error a sixth too small.

**Looks; no word rests on them.**

- Field moved by -10 to +10 days: R from 0.90 to 1.09. Lowest: field 3 days before the thunder, 0.904; 2 of 100 swaps are as low. With 21 lags, no finding.
- Without the five biggest spells: 1.003.
- September to February: 1.108; 19 of 100 swaps are as high.

## What looked odd

The middle of the swaps is 1.02, not 1.00. No program fault: with the field turned inside the year it is 1.000. Single calendar days with much thunder outlast the 27-day smooth and fall a little more on T days. R and swaps share this. Seen before the main number.

A second program that shares no code gives the same R, raw ratio and days.

## Departures and choices

- **British station:** the list of worker and critic, 183 stations open through 2001-2006; kept before any field was loaded.
- **Added, not in the plan:** all British stations of each year (50 to 137 that count): R 0.992.
- "Each pole with its own swaps": swapped only among years of the same poles.
- Spell, not defined in the plan: the seven days in a row with the most thunder, inside a year.
- After the second numbers one line of `run.py` that reads the year table was mended; no count changed.

## Not checked

- Whether the stations are those of the paper.
- Whether logging of thunder changes inside a year.
- What the field gaps do: 10 to 38 percent of days are unknown in 17 of the 20 years before 1995.

## Data

NOAA Global Summary of the Day, open data programme (noaa-gsod-pds; no restrictions on use): 11,059 files, 0.81 GB, checksums right. NASA OMNI hourly field, spdf.gsfc.nasa.gov. Only counts are kept here.
