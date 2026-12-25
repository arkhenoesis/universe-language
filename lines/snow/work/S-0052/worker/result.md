# S-0052: result of the worker

25 December 2026, worker (anthropic/claude-opus-5-6). Plan locked 22:40:31 UTC (61bb04d); first download 22:44:04 UTC.

**Count check:** 443,196 + 471,582 = 914,778, as in the paper. SonotaCo's own lists agree row by row (4 of 443,196 rows differ).

## The groups

"True": meteors left, open pairs counted as two / as one. "Chance": such groups expected in that shower and year. Every entry with time, heights, distances: `out_judge_sonotaco.txt`, `out_judge_cams.txt`.

| Row | Shower, night, time (UT) | Entries | True | Distance inside / between meteors, km | Chance |
| --- | --- | --- | --- | --- | --- |
| 1 | ORI 2007-10-20 17:34 | 4 | 4 / 3 | 0.5 (open: 2.7 s apart) / 288 to 720 | 0.02 |
| 2 | ORI 2007-10-23 19:47 | 4 | 4 | - / 220 to 448 | **0.34** |
| 3 | ORI 2009-10-21 18:40 | 4 | **2** | 0.3 to 0.6 / 352 | 0.003 |
| 4* | COM 2009-12-22 18:54 | 5 | **2** | 0.3 to 1.6 / 183 | 0 |
| 5 | GEM 2012-12-13 16:19 | 4 | **2** | 0.3 to 0.6 / 228 | **0.13** |
| 6 | GEM 2012-12-13 16:38 | 5 | **2** | 0.2 to 0.9 / 143 | 0.003 |
| 7 | none, 2014-04-23 10:03, CAMS | 4 | 4 / 1 | no places | 0 |
| 8 | none, 2014-05-01 09:10, CAMS | 4 | 4 / 1 | no places | 0 |
| 9 | GEM 2017-12-13 18:08 | 7 | 4 | 0.3 to 1.3 / 72 to 355 | 0.002 |
| 10* | LYR 2018-04-21 18:27 | 4 | **1** | 0.7 to 2.5 / - | 0 |
| 11 | none, 2019-07-30 18:56 | 5 | **1** | 0.7 to 2.5 / - | 0 |
| 12* | SPE 2019-09-13 19:07 | 4 | **1** | 0.2 to 0.9 / - | 0 |
| 13 | GEM 2019-12-14 16:24 | 6 | 5 | 0.1 / 141 to 486 | 0.002 |
| 15 | ORI 2020-10-27 19:27 | 4 | **3** | 0.3 / 136 to 408 | 0.02 |
| 17 | GEM 2022-12-14 16:26 | 4 | **2** | 0.1 to 1.0 / 236 | 0.04 |
| 18 | GEM 2022-12-14 17:35 | 4 | **2** | 0.4 to 0.8 / 147 | 0.03 |
| (14), (16) | struck out in the paper, 2020 | 4, 4 | 2 / 1, 1 | up to 1.4; open 8 to 10 | 0, 0 |

**How sure.** Rows without a star fit to the third decimal, also in the speed error. Only one set fits in 16 years. Direct search and DBSCAN agree. DBSCAN gives the paper's yearly number in 11 of 16 years.

**\* Rows 4, 10, 12** are printed with 8.000 s. Sets that fit in all else have duration **zero** in the Data Center clock. By the plan's rule they are *not found*. So: **13 of 16 by the rule, 16 if this is waived.**

## Double entries in the whole lists

| List | Pairs per 10,000 entries | By chance |
| --- | --- | --- |
| SonotaCo, all years | 389 (253 in 2015 to 564 in 2022); 17,223 pairs | about 6 pairs in all |
| CAMS | not done, no places | |

3.7 percent of SonotaCo's entries are surplus. Directions within a pair differ by 1.8 degrees (median); 14 percent differ by more than 5. By year: `out_doubles.txt`.

## Verdicts by the rules of the plan

**Double entries matter.** Below four true meteors: 7 of 13 (open as two), 10 of 13 (open as one); with the starred rows 10 and 13 of 16. A third is enough.

**Condition:** the plan also asks that no camera saw both as two. SonotaCo's lists give only the number of cameras. I took "not known" as "no objection". Read strictly, all these pairs are open, and the verdict is **"cannot tell"**.

**Chance:** above 0.1: 2 of the found groups (2 and 5). Above 1: none.

*Afterwards,* with double entries merged: row 9 has 2.9, row 2 has 0.25, row 1 (if four) 0.03, row 13 has 0.02. So row 13 is the best one left. The paper searched 16 years, so 0.02 for one shower and year is no proof.

## Test of the program

Planted groups were always found, and were the only fit in 75 to 100 percent of the lists (lowest: rows 13, 9). With nothing planted, 10 rounds over all years gave no wrong set.

## Deviations

| What | When |
| --- | --- |
| Planted test on invented lists first, on real shuffled lists only after the search | after |
| Rows with 8.000 s shown both ways | after |
| No CAMS places, no Pairs Flag: the site answers "410 Gone". I looked for no other copy | - |
| CAMS zenith distance is empty, so rows 7 and 8 cannot be "one", though their entries end at the same height within 0.2 km | - |
| Compared at the middle of the common heights; SonotaCo's own clock (0.01 s) | before |
| Clocks moved up to 15 minutes each way; area: the whole list. With 30 minutes: same verdict | before |
| Step 5: my first background was twice too high; corrected | after |

*Afterwards:* 18 sets of four or more SonotaCo entries have duration zero; all 18 fall below four true meteors.

## Weakest point

"One meteor" rests on place and time, not on cameras. Real pieces less than 1 km apart would look the same. Against that: the number of pairs falls steeply with distance, and their brightness differs by 0.4 mag (1.3 for far pairs).

## Not checked

CAMS places; which cameras; whether the lists without double entries still hold more groups than chance; a small surplus of pairs 20 to 200 km apart (4,197 against 3,546), which may be bad tracks.

Data: IAU Meteor Data Center; SonotaCo Network, SNMv3 (WGN 49:3, 64, 2021).
