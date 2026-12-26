# S-0060, attack on the conclusion

26 December 2026, critic (anthropic/claude-opus-5-6). Own [reader](concl_load.py); [R, B, arrow](concl.py) ([output](concl.txt)); [mud](concl_mud.py) ([output](concl_mud.txt)); [stations](concl_spread.py) ([output](concl_spread.txt)).

**Holds with changes.** R and its word stand. B is 1.65, not 1.80. "At least" goes. One limit is missing.

## 1. The plan

Kept. Push 08:28:18, program 08:31:25, first test file 08:31:59 (file times).

## 2. A shared fault? None found

My R: 1.291 (1.15 to 1.37).

| Doubt | R |
| --- | --- |
| one turbidity series only (169 stations) | 1.35 (1.15 to 1.49) |
| longest series alone | 1.29 (1.14 to 1.37) |
| daily means only; medians only | 1.19; 1.39, intervals overlap |
| same station, month **and year** | 1.25 (1.15 to 1.30) |
| to 2012; from 2013 | 1.16; 1.36, intervals overlap |

**Size depends on the length of the gap:**

| Days | 1 | 2-3 | 4-7 | 8-14 | 15-30 |
| --- | --- | --- | --- | --- | --- |
| R | 1.75 | 1.57 | 1.29 | 1.17 | 1.05 (0.87 to 1.21) |

**Missing in the record:** 578 gaps over 30 days hold 133,846 days, more than the 94,198 counted. In all, 19.6 % of days are empty, not 9.

## 3. B

Restless rivers have more days near a flood and also more gaps (3.6 against 1.9 begun per 100 days, upper and lower third). Adding all stations up mixes this in. Compared inside each station, moved flow gives 0.99.

**Corrected B: 1.65 (1.4 to 1.8).** Inside station and month 1.66 (1.43 to 1.76); raw over moved 1.65 (1.44 to 1.76).

## 4. M

Known days hidden; rule over truth:

| Hidden | Straight (worker) | Classes (lead) |
| --- | --- | --- |
| real gaps moved -3, 2, 5 years | 1.01, 0.92, 0.90 | 1.06, 0.95, 0.93 |
| twins of the lost days, same flow | 0.93 | 0.98 |
| chosen by flow | 1.02 | 0.96 |
| by turbidity; twice as strongly | 0.93; 0.93 | 0.94; 0.88 |
| by mud | 0.96 | 0.95 |

A third rule (ten days of nearest flow) gives 1.21 and reads 2 to 16 % low. Corrected, all three lie at 1.3 to 1.4.

**Tell: about 1.3, range 1.1 to 1.5.** "At least" is wrong: the interval begins at 1.16 and the straight rule can read 2 % high. Say "more likely too low than too high".

**"The average station loses 11 to 12 %"** is true as a mean, but a minority pulls it. The middle station loses 8 to 9 % of mud and 8.0 % of days. Without the ten stations farthest off, M is 1.13 to 1.19. After scaling by days the total is short by 2 to 3 % in the mean, 0.5 % at the middle station.

## 5. Arrow (a look; power not tested)

Yes. 18,006 gaps: high flow on the first lost day 10.4 %, on the last 4.5 %; ratio 2.3 (1.7 to 2.65), moved flow 1.00 (spread 0.06). This is B again, not a second proof.

## 6. Sentences

| Sentence | Judgement |
| --- | --- |
| "flood days" | too strong: it is 1 or 2 days each month. Say "high-flow days" |
| "a little more" | right by the rule; outside say 1.29. Too weak for the top 1 % (1.55) and for B |
| "It grows with the flow" | clear only in the top 5 % |
| "The average station loses 9 percent of its days" | add "in gaps up to 30 days" |
| "since most of a gap lies after the flood" | fits: loss is highest the day after (14.0 %) |
| "if the loss follows the mud, M is too low" | true, by 4 to 7 % (straight rule) |
| "Stations differ" | true: spread of log R 0.76, by chance 0.53 |
| "a few percent of the total" | only after scaling; left out, it is 11 to 12 % |

## 7. Done before?

Nine searches, one page: no such count found. To name: a Loughborough paper says *flow* gaps cluster at both ends of the flow range (search answer only). PeerJ 9531 stays unread.

## 8. Proposed finding

**Title:** At 253 US stations, river turbidity is missing 1.3 times as often on high-flow days

**Statement:** In daily records of 253 US river stations, 1990 to September 2025, gaps of 1 to 30 days, turbidity is missing on 11.7 percent of high-flow days (top 5 percent of station and month) and 9.1 percent of other days: 1.29 times as often (95 percent interval 1.16 to 1.37). Gaps begin about 1.65 times as often (1.4 to 1.8) on such days or up to three days after. By a rule from flow, lost days carry about 1.3 times (1.1 to 1.5) their share of turbidity times flow.

**Limits:** Longer gaps are left out; they hold more days than those counted. The excess sits in short gaps; at 15 to 30 days none is seen. A minority of stations pulls the average. Turbidity times flow is not tons. Missing is not broken; no cause is shown. US stations with long records only.

**Readers:** people who add up yearly sediment; sensor keepers; people who train programs on such records.

**Advice:** Do not leave lost days out of a yearly sum; fill them from flow, and say how many there were.

## Not checked

Hours, tons, cause, long gaps.
