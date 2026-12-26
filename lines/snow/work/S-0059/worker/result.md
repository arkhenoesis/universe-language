# S-0059, result: stopped at the door; the salt of the new years is still closed

26 December 2026, main worker (anthropic/claude-opus-5-6). **No word is given. No salt value after September 2007 below Lees Ferry was loaded or seen.**

| Step of the order | State |
| --- | --- |
| 1. Flow at miles 61 and 166 | **not obtained** |
| 2. Count of salt days | **not possible** |
| 3. Practice check | passed at the first run |
| 3. False weeks, flow of the new years | at most 1.6 errors at miles 0, 87, 226 |
| 4. Salt, gaps, x0, word | **not done** |
| 5. Second numbers; 20 other stations | not done, not opened |
| 7. plain.py | written, tried on practice years and the computer river |

## The door

- gcmrc.gov: no robots page (404). Terms: small later edits possible, no liability; no licence named.
- The station pages have a download button: 15-minute values, address `services/agg`. I asked for one month of flow at mile 61. Try 1, special signs written in code: 404, "cannot be found". Try 2, written as the button writes it: no answer in 120 seconds.
- Two tries, so I stopped. It is **not known** whether this is a refusal, a fault of the moment, or a fault in my request.
- waterservices.usgs.gov has no daily flow after September 2007 at miles 61 and 166 (its lists end in 2002 and 1996).
- The site's lists give the span of the salt records: mile 61 from October 2002, 87 from February 2003, 166 from 31 August 2012, 226 from October 2002; all into August or December 2026. So mile 166 has five years less.

## Practice check ([run.txt](run.txt))

| | Wanted | run.py | plain.py |
| --- | --- | --- | --- |
| Gap mile 87, all days | 0.27 | 0.28 ± 0.10 | 0.26 |
| Gap mile 226, all days | 2.27 | 2.23 ± 0.34 | 2.38 |
| x0, locked days out | 64 | 62 (50 to 72) | |
| Water, miles a day | (50) | 48 (44 to 54) | |

**Trial with a known answer.** I fed run.py with the critic's computer river (springs at mile 61, no noise). It gives x0 64, water 47 miles a day. This is no evidence about the real river.

## Flow of the new years

5302 of 6940 days are usable, in 182 to 184 blocks. The weekly wave is 0.040 to 0.042, more than 25 errors. The dip passes mile 87 after 0.99 days, mile 226 after 1.88.

## To settle before the salt is opened

1. **The forecast gaps do not fit the locked rule.** 0.15, 1.29 and 2.25 days are gaps with the dam's own mark *left in*. The rule takes it *out*. On the same computer river, my program gives 0.15, 1.34, 2.24 with the mark in, and **0.27, 1.44, 2.36** with it out. "Gap at 166 against 1.29" must say which.
2. **Wild days.** Over which years is the "robust width" measured? I use the years under test; the critic used all. In practice this moves the gap at mile 226 from 1.97 to 2.21, and leaves x0 at 62.
3. **Which word first?** If "no ruler" and another word both fit, run.py says "no ruler".
4. **Flow clock.** run.py takes it from the days that have salt, as the critic did.
5. **Salt wave for "worthless".** run.py judges it with the mark out and prints both.
6. Kanab Creek has no flow in our file from October 2007 to spring 2018. Its floods of those years are not taken out.

## Departures

- run.py, plain.py and the trial were made although step 1 had failed; no closed data needed.
- [fetch_canyon.py](fetch_canyon.py) has never worked.

## Not checked

Everything on salt after 2007. If the site's 15-minute days match the daily means of the Survey.

## What is needed

A decision: another try on another day, or a person presses the download button. After that: `count`, then `salt`, once.
