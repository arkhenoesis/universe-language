# S-0061: attack on the plan

26 December 2026, critic (anthropic/claude-opus-5-6). No test file was opened; only number, place and years were used.

**Verdict: lock with changes.** The link in practice is real. The words of the choice are not safe: a link that lives only in changed reading hours would be called "knows" in 92 of 100 worlds.

## 1. Practice numbers, own program

| | Worker | Critic |
| --- | --- | --- |
| K, change 25 or more, 264 stations | 1.39 (1.26 to 1.53) | 1.39 (1.29 to 1.52) |
| K, 40 or more, 165 stations | 1.52 (1.36 to 1.67) | 1.52 (1.38 to 1.68) |
| Over 1 °C, marked against other years | 16 against 6 | 15.7 against 6.4 |

Shuffled years: 1.00 ± 0.05, both. The middle jump is also 1.37 times as large. 334 stations are marked; 70 fall out for missing temperatures.

## 2. Worlds without a link (100 each, practice size)

| Fault | K | Lower limit over 1 |
| --- | --- | --- |
| Digits of another station, own gaps | 0.98 | 0 |
| Years with few values are noisier | 1.05 | 19 |
| Network changes 1984-1989 and 1995-2010 | 1.02 | 6 |
| Steps only when the hour of reading changes | **1.11** | **52** |
| Steps only after a gap of a year | **1.10** | **52** |
| All six neighbours break in the marked year | **1.32** | 100 |

- The last is not what happens: in practice the three nearest neighbours, judged without the station, give K 1.01 (0.95 to 1.08). Keep this check.
- Comparison years 4, 6, 8 or 10 years away: 1.39 each time. Take 8: no year is used twice.

## 3. Cause

| Part of practice | Stations | K |
| --- | --- | --- |
| Only source flag 0 | 261 | 1.39 |
| Hour of reading moved | 41 | 1.87 |
| Hour the same | 210 | 1.30 |
| Digit 0 on over half the days | 40 | 1.43 |
| 1984 to 1989 | 27 | 2.06 |
| All other years | 237 | 1.32 |
| **The rest:** hour the same, eight full years, not 1984-1989 | 181 | **1.26 (1.17 to 1.37)** |

- **The source flag is an empty check:** 99.7 percent of rain days carry flag 0.
- The hour moved at 17 percent of the marks, at 9 percent of all borders.
- **May be said:** "something at the station changed". **Not:** "hand", "observer", "place", "gauge".

## 4. Chosen after seeing

| | K |
| --- | --- |
| 12 forms (window 3 to 6 years, cut 15, 25, 40) | 1.21 to 1.52, all above 1 |
| Best form on one half of the map; same form on the other half | 1.55; 1.48 |
| The proposed form on a half that did not choose | 1.39 ± 0.06 |
| 3 to 15 neighbours | 1.38 to 1.45 |

The best of 12 loses 0.07; the proposed form was not the best. Test neighbours are nearer (56 km, not 98); distance did not move K in practice. **Expected K in the test: 1.35, likely 1.25 to 1.45.**

## 5. Error

Spread of log K: single stations 0.046, squares of 5 degrees 0.041, 10 degrees 0.051, calendar years 0.045. **Draw squares of 5 and of 10 degrees; the wider limits count.** In made worlds they held the truth in 89 to 96 of 100.

## 6. For users (practice)

| | Marked | Other years, same stations |
| --- | --- | --- |
| Jump over 0.5 °C, of 100 | 51 | 33 |
| Jump over 1 °C, of 100 | 16 | 6 |

- **Found:** the marks hit 5 of 100 jumps over 1 °C (chance: 2.4). A hint, not a search tool.
- **With neighbours together:** of jumps over 1 °C, 84 of 100 still show over 0.5 °C in years 5 to 10 with a mark, 69 without (only 32 marked cases; 4 to 26 more). For smaller jumps no gain is shown.

**Second number: marked years with a jump over 1 °C minus other years, per 100.** Practice: 9.6 more (6.1 to 13.5).

## 7. Worlds at test size (100 each)

| True K | knows | only with known changes | a little | does not | cannot tell |
| --- | --- | --- | --- | --- | --- |
| no link (1.02) | 0 | 0 | 0 | 99 | 1 |
| 1.12 | 0 | 1 | 61 | 24 | 14 |
| 1.20 | 43 | 0 | 57 | 0 | 0 |
| 1.39 | 100 | 0 | 0 | 0 | 0 |
| only 1984-1989 (1.22) | 4 | 93 | 1 | 0 | 2 |
| only where the hour moved (1.29) | 6 | 94 | 0 | 0 | 0 |

With the words of the choice: no link "a little" in 14; only 1984-1989 "knows" in 39; only the hour "knows" in 92.

## 8. Wording for the lock

- **Stations:** the 2,431 test stations of the rule. Neighbours: the 6 nearest test stations.
- **Years** 1950 to 2010; values with a quality flag out.
- **Digits:** last digit of hundredths of an inch, days of 0.10 to 1.99 inch.
- **Mark:** border with the largest G (ten digits, 4 years before against 4 after, 100 days each side), if G - 9 is 25 or more. One per station.
- **Jump:** station minus neighbours, mean of 4 years after minus 4 before, 3 years needed each side; year needs 9 months of 20 days; size of maximum and of minimum, averaged.
- **Main number K:** mean jump at the marks over mean jump at borders 8 or more years away (5 needed).
- **Error:** 1,000 draws of squares, 5 and 10 degrees, wider counts.
- **The rest:** hour known, under 10 percent of days moved to another; no rain year in the window under half the station's usual number of days; border not 1984 to 1989.

| Word, in this order | Border |
| --- | --- |
| does not | upper limit under 1.15 |
| cannot tell | lower limit 1.05 or less |
| only with known changes | the rest has a lower limit of 1 or less |
| knows | lower limit over 1.15 |
| knows a little | else |

- **Worthless if:** shuffled years give a mean outside 0.95 to 1.05; the neighbour check has a lower limit over 1.05; under 500 usable stations; over 5 percent of files missing.
- **Beside it, no word:** cut 40, three periods, tenths, over 0.5 °C, share found.
- **Order:** program gives 1.39 on practice; lock; load; run once. About 1.7 GB passes through; keep counts only.

**Title, if "knows":** "When the last digits of a US rain record change, its temperature record jumps more often in the same year." Say beside it: most marked years hold no large jump; few large jumps are found.

**Not checked:** print; the network's own station history (moves, instruments); changes of typing inside flag 0.
