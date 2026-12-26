# S-0058: attack on the plan

26 December 2026, critic (anthropic/claude-opus-5-6). No thunder by weekday outside 1998-2009 was looked at.

**Verdict: lock with changes.** The hardest fault is what "not seen" may say: the authors wrote in 2013 that dirt changes how strong storms get, not whether a day has one.

## 1. The worker's numbers

Own program: R 1.131; sd 0.024 and 0.036; power within 0.03. All good.

## 2. Print

| Paper | Claim | Read |
| --- | --- | --- |
| Bell 2008 | rain, satellite, 1998-2005, June-August; whole day: amplitude 14 %, p 0.10; noon to midnight: peak Tuesday, p 0.001. Gauges: 11 %, p 0.09. Radar: rainy area Tue-Thu over Sat-Mon **1.16 whole day, 1.40 after noon, 0.82 before**. | early version |
| Bell 2009 | lightning 1998-2009, after noon, midweek peak; west weak | abstract; **no size found** |
| Rosenfeld, Bell 2011 | tornados, hail 1995-2009, east of 100 W, about 10 % | early version |
| Yuter 2013 | tornados and tornado days: no steady cycle, 1965-1994 differs | catalogue text |
| Reply 2013 | cycle fades before 1995 (air too dirty); 1995-2012 amplitude 0.18 and 0.23, p 0.11 and 0.14; storm days: "is not a function of aerosol concentration" | catalogue text |
| Schultz 2007 | 219 stations, 1951-1992: neither rain days nor amounts | abstract |
| Daniel 2012 | common tests too kind | abstract |
| Yang 2016 | China 1983-2005: south-east more on work days, centre more Saturday to Monday | abstract; no size |

**Forecast for our R:**

| From | R |
| --- | --- |
| radar area, whole day | 1.16; about 1.14 after the clock of the files |
| satellite: a third of 14 % is area | 1.07 |
| reply of 2013 | 1.00 |

**Done before?** US lightning or thunder by weekday after 2009: **not found**. Holle 2016 (2005-2014, "weekly") seems to mean weeks of the year; not readable.

**"Years nobody used" is too strong.** Rain gauges before 1998, tornados 1995-1997 and 2010-2012 are in print. True only for *lightning and satellite rain*.

## 3. The day in the files

Readme not reachable (one path barred, one gone). So measured: hourly records of 10 stations against the daily flag.

| Year | agreement, Greenwich day | best other start (2 hours off) |
| --- | --- | --- |
| 1992 | 1.000 | 0.947 |
| 2004, 2007 | 0.988 | 0.950 |
| 2020 | 0.909 | 0.889 |

**Greenwich day.** 15 to 19 % of thunder days hold only thunder of the local evening before. 73 to 82 % of local thunder days have thunder after noon.

**Repair tried:** both sides a quarter day later. Printed years 1.126 against 1.131; power the same. **Not worth it. Keep Tuesday-Thursday and Saturday-Monday.**

## 4. The watcher's week

Hours reported differ between weekdays by at most 0.3 of 22 (1990-1997) and 0.04 of 24 (2010-2024). Station-days: at most 1 %. Too small to make 1.06. Yet single stations have a watcher's week (one: 5 hours fewer at weekends, in most years to 2006).

**Rule:** a station-summer counts with 80 days, 5 thunder days, **at least 20 hours a day on average, and at most 1 hour between Monday-Friday and Saturday-Sunday**. Leaves 80 to 87 stations in 1990-1997, 95 to 101 in 2010-2024. Printed years: 1.130.

**Control:** thunder in **March to May**, same stations, same flag. The authors saw no cycle in spring. Sd 0.046 to 0.058: it sees only 1.10 or more. Winter is too thin. Fog is bad: dirt changes it.

## 5. Cleaner air

Fine dust in the south-east fell about 20 % from 2001 to 2010; in the east it is half of the 1990s (search answers only).

| Years | What the authors' words forecast |
| --- | --- |
| 1990-1997 | **two things:** detectable from the 1980s (2008); fading before 1995 (2013). The gate's "more" is wrong |
| 2010-2024 | not said. Less dirt could mean less, or less saturation and more |

**One main number for both blocks.** 2010-2024 alone finds 1.13 in 75 % only. Blocks serve as a guard.

## 6. Chance and power

| Noise, sd of log R | both | 1990-1997 | 2010-2024 |
| --- | --- | --- | --- |
| false week 6 / 8 days | 0.024 / 0.036 | 0.046 / 0.054 | 0.028 / 0.048 |
| 10 days | 0.044 | 0.066 | 0.055 |
| whole weeks shuffled | 0.033 | 0.058 | 0.040 |

In 1998-2009 the noise of 7 lies between 6 and 8. At border 1.06, chance says "seen" in 1 to 5 of 100: **honest**.

| Truth | seen | cannot tell | not seen |
| --- | --- | --- | --- |
| 1.00 | 0.01-0.05 | 0.11-0.18 | 0.77-0.88 |
| 1.03 | 0.07-0.20 | 0.30-0.35 | 0.50-0.58 |
| 1.06 | 0.36-0.46 | 0.30-0.44 | 0.20-0.24 |
| **1.07 (printed, low)** | 0.47-0.54 | 0.29-0.40 | **0.13-0.17** |
| 1.09 | 0.70 | 0.21-0.25 | 0.04-0.08 |
| 1.13 | 0.94-0.97 | 0.03-0.06 | 0.00-0.01 |
| 1.18 | 1.00 | 0.00 | 0.00 |
| 1.13 after noon only | 0.80 | 0.17 | 0.02-0.05 |
| **1.13 in 1990-1997 only** | 0.19-0.33 | 0.45-0.52 | **0.22-0.28** |
| 1.13 in 2010-2024 only | 0.65 | 0.25-0.32 | 0.03-0.08 |
| **1.13 a day late** | 0.06-0.53 | 0.30-0.34 | **0.18-0.60** |

Summer 2020 and 4 July stay **in**: they move log R by 0.007 and 0.003.

## 7. For the lock

- **Data:** daily files on disk; 32.5-40 N, 100-80 W; station rule of part 4; June to August; Greenwich day.
- **Years:** 1990-1997 and 2010-2024 together.
- **Season:** 27-day smooth, times the summer's mean.
- **Main number R:** thunder over expected, Tuesday-Thursday, divided by Saturday-Monday.
- **Error:** false weeks of 6 and 8 days; give both.

| Word | Border | What may be said |
| --- | --- | --- |
| seen again | R at least 1.06 | "More stations have thunder in midweek, also in years not used for the printed lightning and satellite rain." Cause open |
| not seen again | R under 1.03, and 1990-1997 under 1.10, and 2010-2024 under 1.06 | "The midweek gain in *thunder days* is not there at the size of the printed years (1.13)." Add: "a gain of 7 % could be missed; stronger storms were not tested" |
| cannot tell | all else | nothing for or against |

Never: "refuted", or a word on storm strength.

**Second numbers, no word on the whole:** each block; March to May; days moved one later; the western USA.

**If spring also gives 1.06 or more:** "seen" gets the addition "watchers not excluded".

**Worthless if:** the final program does not give 1.130 (within 0.01) for 1998-2009, or fewer than 70 stations count in any test summer.

**Order:** 1998-2009; false weeks; lock; main number with blocks; spring; the rest.

## Not checked

Full text of Bell 2009, Schultz, Daniel, Yang. Fine-dust numbers at their source. How automatic stations learn of thunder. Three sites refused; I stopped. Robots page of the data bucket. One slip: my first program set Friday-Sunday as the other side (1.091); mended.
