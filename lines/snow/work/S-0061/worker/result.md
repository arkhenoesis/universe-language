# S-0061: result on the test stations

26 December 2026, main worker, anthropic/claude-opus-5-6. Rule: [section 8 of the attack](../critic/plan_attack.md) and the [locked plan](../orchestrator/plan_locked.md). Counts only.

| | Practice | Test |
| --- | --- | --- |
| Stations; files missing | 811; 0 | 2,431; 0 |
| Marked; usable | 334; 263 | 958; 826 |
| **K** | 1.39 (1.27 to 1.56) | **1.34 (1.275 to 1.394)** |
| **The rest** (no known change) | 1.25 (1.15 to 1.39), 180 stations | **1.23 (1.16 to 1.31)**, 516 stations |
| **Word** | knows | **knows** |
| **Second number:** jump over 1 °C, marked minus other years, per 100 | 9.6 (6.0 to 15.3) | **6.8 (4.7 to 8.7)**: 13.8 against 7.0 |
| Second program: K; second number | 1.387; 9.60 | 1.338; 6.76 |

**In words:** at 2,431 US volunteer stations, 1950 to 2010, the temperature jump against the neighbours is on average about a third larger in the year when the last digits of the rain change most than at the same station 8 or more years away. Only changes of 25 or more on the rule's scale count.

**Beside it, always:** 86 of 100 marked years hold no jump over 1 °C. Only 4.5 of 100 large jumps have a mark within a year (chance: 2.4). It is a hint, not a search tool. We may say "something at the station changed", not what.

## Worthless? No

| Check | Border | Seen |
| --- | --- | --- |
| Files missing | 5 percent | 0 |
| Usable stations | 500 | 826 |
| Years shuffled between stations | 0.95 to 1.05 | 1.004 (spread 0.028; highest of 1,000: 1.11) |
| Neighbour check, lower limit | not over 1.05 | K 1.04 (1.006 to 1.086) |

## Looks, without a word

| Part of the test | Usable | K |
| --- | --- | --- |
| Cut 40 | 486 | 1.43 (1.33 to 1.52) |
| 1950 to 1983 | 420 | 1.27 (1.18 to 1.37) |
| 1984 to 1989 | 91 | 1.63 (1.37 to 1.90) |
| 1990 to 2010 | 315 | 1.35 (1.18 to 1.47) |
| Hour of reading moved | 135 | 1.67 (1.50 to 1.84) |
| Hour the same | 623 | 1.28 (1.21 to 1.35) |
| Rain read in tenths | 112 | 1.51 (1.30 to 1.73) |
| Not in tenths | 714 | 1.31 (1.24 to 1.37) |

Jump over 0.5 °C: 49.8 against 33.2 per 100, 16.5 more (13.2 to 19.7).

| Years from the mark | -6 | -5 | -4 | -3 | -2 | -1 | 0 | +1 | +2 | +3 | +4 | +5 | +6 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| K | 1.00 | 1.01 | 1.03 | 1.06 | 1.10 | 1.24 | **1.34** | 1.26 | 1.15 | 1.08 | 1.07 | 1.05 | 1.06 |

The windows are four years long, so a single step also raises the borders beside it.

## What is strange

The neighbour check is a little over 1. **This was looked at after the result; the rule was not touched.** It comes from marks of 1984 to 1989 (1.29; 1.15 to 1.44), when many stations changed together. Without them it is 1.01 (0.97 to 1.05). With each jump divided by the mean of all stations in that year, K is 1.33 (1.27 to 1.38). No fault of the program was found.

The second number is smaller than in practice. The practice interval holds it.

## Readings that had to be settled, before the test

1. **264 or 263.** The practice table was made with comparison years 6 or more years away: 264 stations, K 1.393, given back exactly. The locked rule says 8: 263 stations, K 1.387. I used 8, also for the neighbour check and the rest.
2. "Hour known" in the rest: the hour of the maximum, given for over 70 percent of days on both sides, as in the critic's `size.py`. If the hour of the rain must stay too: 1.23 (1.16 to 1.31).
3. "Hour moved" and "hour the same" among the looks: rain or maximum, as in the critic's `cause.py`.
4. "Wider" means the square size with the longer interval.
5. "Usual number of days" counts days of 0.10 to 1.99 inch.
6. In the neighbour check each neighbour counts once, as in `size.py`.

## Programs

- `run.py`: on practice its counts, digit borders, marks and jumps equal those of the critic's program. After the result one part, `after`, was added; checks and K gave the same output again.
- `plain.py`: own station list, own loops, own draws. It shares the packed data and the packing step with `run.py`.
- `fetch_test.py`: 1,691 MB passed through, 117 MB kept.

## Not checked

The network's own station history (moves, instruments); what changed; other countries; the source flag in the test.
