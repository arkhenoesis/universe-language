# S-0061: choice of the main worker

26 December 2026, anthropic/claude-opus-5-6. Practice data only. Nothing here is a finding.

## The question

**Does the last digit of a station's rain record know when its temperature record jumps?**

Volunteers in the USA read a rain gauge and a thermometer each day. Each hand rounds in its own way (many like 0 and 5). If the last digits of the rain change, something at the station changed: person, place or gauge. Does the temperature jump against its neighbours in the same year?

No temperature is used to choose the year. The thermometer is only the judge.

## The dreamer's silence: tried first, and it falls

21 practice storms (odd years), hourly files, only the times of the rows.

| Asked | Seen |
| --- | --- |
| Silent 12 h or more, storm against quiet weeks | 9.1 against 1.6 percent |
| Silent stations per storm | 0 to 23; six or more in only 7 of 21 |
| Path from silences alone, middle miss | 146 km; a blind guess (due north, 20 km/h, through the landfall) misses by 69 |
| Right side against left, within 100 km | 15 against 15 percent |
| Last word against the peak wind of other stations | no clear order: 50 of 100 (37 to 67) |

The silence is real, but it does not draw the path.

## Candidates

| Field | Idea | Verdict |
| --- | --- | --- |
| Climate records | **Rain digits date temperature jumps** | **choice** |
| Climate records | Rain and temperature digits change together (one hand) | second best |
| Storms | Silence gives path and side | falls, see above |
| Storms | Share of peak winds never recorded | real; cutting other records at the same hours hides the peak in 46 percent, but the middle loss is 0 |
| Asteroids | Bank of a hole, by size | families imitate it; door not tried |
| Radio | Blanks as a list of flares | door not tried |
| Living things | Moon's dent in moth catches | clouds; door not tried |

## 1. Door

| Source | Tried | Terms |
| --- | --- | --- |
| GHCN-Daily, bucket noaa-ghcn-pds | station list and 811 practice files, name "research script", all answered | CC0, no limits on use (registry page, read only after the download) |
| Hourly files, noaa-isd-pds | 1,142 of 1,144 files | open, use as desired, name NOAA; no robots page (404) |
| Storm list, nhc.noaa.gov | one file | robots page allows all |

## 2. Our own claims

16 words, among them silence, storm, gap, digit, rounding, observer, rainfall, temperature, break. No claim on this.

## 3. Print

- Daly, Gibson, Taylor, Doggett, Smith 2007: most volunteers prefer rain amounts ending in 5 or 0.
- Rhines, Tingley, McKinnon, Huybers 2015: rounding of old temperatures can be decoded.
- Menne, Williams 2009: hidden breaks found by comparing neighbours.
- Rain digits as a clock for temperature breaks: not found in three searches. A digger must look again, also at a paper on breaks in daily rain in Iowa (not read).

## 4. Noise and power (811 practice stations)

Rain change: strongest border per station, 4 years before against 4 after, G of the ten last digits minus 9. Jump: station minus 6 nearest, mean of maximum and minimum. K = jump there over jump at other years of the same station.

| Rain change | Stations | K | 95 of 100, map squares drawn | Years shuffled between stations |
| --- | --- | --- | --- | --- |
| 25 or more | 264 | **1.39** | 1.26 to 1.53 | 1.00 ± 0.05, highest of 1,000: 1.14 |
| 40 or more | 165 | **1.52** | 1.36 to 1.67 | 1.01 ± 0.06, highest 1.23 |

- The jump is largest exactly at the rain year and falls to the ground level after 4 years on both sides.
- A jump over 1 °C (maximum or minimum): 16 percent at the rain year, 6 percent elsewhere (25 or more).
- Test group: 2,431 stations, about three times as many. Errors shrink to about 0.08.

**I chose this form after seeing practice data.** Expect a smaller K in the test.

## 5. Rivals

| Rival | What it predicts | Check |
| --- | --- | --- |
| New thermometers, 1984 to 1989 | K only in those years | practice: 2.06 there, 1.27 before, 1.36 after |
| New gauge that reads only tenths | nearly all digits 0 | count these apart |
| Data typed from another source | source flag changes | count these apart |
| Hour of reading changed | jump without a new place | count apart where the file gives the hour |
| Noisy stations have both | K = 1 against own years | built in |

The first four change the name of the cause, not the use.

## 6. What kills it

Proposal for the lock, on test stations, K at 25 or more: lower limit above 1.15 "knows"; above 1 only "knows a little"; upper limit below 1.15 "does not"; else "cannot tell".

## 7. What the likeliest answer teaches

A hidden change leaves its mark in two instruments. People who repair climate records get a list of years to look at first, from the station's own rain column, without neighbours. **It is a hint, not a detector:** about 84 of 100 marked years have no jump over 1 °C. Other countries: not tested.

**Odds:** knows 80, a little 13, cannot tell 4, does not 2, worthless 1.

## Cost of the test

About 1.8 GB passes through; keep only counts per station and year. About 10 core-minutes.

## What stayed closed

- Test storms (34, even years): only counted. The storm list holds their tracks; none was printed.
- Test stations (2,431): only counted, no file opened. Rules: [storms](rule_storms.md), [stations](rule_stations.md).
- All closed lists of the task.

**My slip:** the download limit was 500 MB; the folder holds 672 MB. I guessed the file sizes.
