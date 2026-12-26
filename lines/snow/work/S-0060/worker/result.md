# S-0060, result: a river's mud record loses its floods a little more often

26 December 2026, main worker (anthropic/claude-opus-5-6). Rule unchanged; R computed once.

| | Test stations | Practice |
| --- | --- | --- |
| Stations, basins | 253, 56 | 27, 14 |
| Lost days | 94,198 of 1,027,763 = 9.2 % | 10.1 % |
| Gaps, 1 to 30 days | 24,601 | 3,070 |
| Flow missing on lost days | 1.5 % (limit 5) | 1.3 % |
| **R**, lost on flood days / on other days | **1.29 (1.16 to 1.37)** | 1.07 (0.87 to 1.42) |
| **Word by the rule** | **a little more** | cannot tell |
| B, gap begins in a flood or up to 3 days after / elsewhere | 1.80 (1.52 to 1.92) | 1.76 (1.31 to 2.03) |
| **M**, share of mud unseen / share of days lost | **at least 1.30 (1.16 to 1.42)** | 1.30 (0.90 to 1.94) |
| M with the error of its rule added | 1.14 to 1.46 | 0.77 to 1.83 |
| W, the same for water | 1.10 (1.03 to 1.16) | 1.10 (0.88 to 1.45) |

Intervals: 95 %, basins drawn 2,000 times.

**In words.** At 253 US river stations, 1990 to September 2025, the daily turbidity value is missing on 11.7 % of flood days and on 9.1 % of other days. A flood day is one of the top 5 % of flow for that station and month. The average station loses 9.1 % of days, 10.0 % of water and about 11.9 % of mud (turbidity times flow, by a rule, not tons).

## Checks

| R again | |
| --- | --- |
| Median station | 1.20 (1.07 to 1.32) |
| Without the ten largest stations | 1.26 (1.13 to 1.38) |
| Without the largest basin (25 stations) | 1.25 (1.12 to 1.34) |
| Without estimated flow | 1.27 (1.14 to 1.37) |
| Without December to February | 1.24 (1.10 to 1.32) |
| Gaps to 7 days | 1.44 (1.30 to 1.51) |
| Gaps to 90 days | 1.28 (1.14 to 1.37) |
| Without 73 stations near practice | 1.25 (1.12 to 1.37) |

None crosses 1. [plain.py](plain.py) shares no code and gives the same counts, R 1.291 and B 1.797.

## Looks, not tests

| Flow class of station and month | Lost | Over the lowest half |
| --- | --- | --- |
| lowest half | 8.9 % | 1 |
| 50 to 80 | 9.1 % | 1.02 (0.95 to 1.07) |
| 80 to 95 | 9.7 % | 1.09 (0.97 to 1.17) |
| 95 to 99 | 11.2 % | 1.26 (1.10 to 1.37) |
| top 1 % | 13.8 % | 1.55 (1.30 to 1.71) |

- **Stations differ much.** R is above 1 at 149, below 1 at 102.
- **Temperature** is there on 75 % of lost flood days and 79 % of other lost days. R is 1.23 (1.08 to 1.32) where temperature is there, 1.50 (1.28 to 1.71) where both are lost.

## Search for faults of the program

- Practice, flow moved by whole years: counts equal the critic's engine; its means come back.
- Test stations, flow moved by 1 to 6 years, made **after** the result: R 1.00 (spread 0.02). B is 1.09 (spread 0.04), not 1. So B reads a little too high; its interval still begins above that.
- Gaps begin on 5.3 of 100 days at risk on a flood day, 4.3 the day after, 2.4 more than 8 days after.
- M and W are nearly equal in practice and test. The lists share no station; I take it as chance.

## Departures and limits

- 265 stations were loaded, none failed. 12 fall out with under 1,000 turbidity days before October 2025.
- M and W use 251 stations; two have no flow in their window.
- Open readings (ties, small months, several series) stand in [run.py](run.py), written before loading. One program fault was mended after practice: a check with no station left.
- The test look with moved flow was not planned; its program: `after.py`, kept by the lead.
- "Missing" is not "broken"; no cause is shown.
- **Not checked:** M by a second program; hours; sampled sediment.
