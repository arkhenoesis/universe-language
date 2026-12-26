# S-0062: result of the main worker

26 December 2026, anthropic/claude-opus-5-6. Rule: [plan_locked.md](../orchestrator/plan_locked.md). M was computed once.

**Word: no common arrow of 0.1 or more.** In 37 truly silent pulsars, the first two pulses after a silence are on average as bright as the last two before it. The mean difference is -0.005 of a mean pulse (99 percent: -0.072 to +0.061).

| Step | Result |
| --- | --- |
| Practice (records turned by a coin) | the critic's numbers come back: 7 usable under noise 0.1, 10 under 0.16, 4 truly silent |
| Made-up stars, planted +0.4, 0, -0.4 | +0.42, +0.02, -0.46 |
| Known star B0818-41 | A = +0.57, error 0.14, as in print. But only 4 silences: **not usable** by the rule (8 needed) |
| Files | 177 asked, 177 loaded, 0 failed, 2.14 GB |
| Noise under 0.16; usable; truly silent | 136; 80; **37** |
| Quiet part | -0.004 (-0.024 to +0.015): clean |
| **M** | **-0.005 (99 percent: -0.072 to +0.061)** |
| Stars above 0 | 18 of 37 |
| A minus cut number | -0.003 (-0.071 to +0.065) |
| Dips Q, 29 stars | +0.019 (95 percent: -0.013 to +0.051) |
| A minus Q, 29 stars | -0.039 (95 percent: -0.092 to +0.014) |
| Own arrows (p under 0.01) | 2 of 37, both reverse; so many by chance: 0.053. The word "own" needs under 0.01: does not fit |
| Second program | +0.008 (99 percent: -0.045 to +0.061), 53 stars, 29 above 0 |

One line per star: [stars.txt](stars.txt). Files with SHA-256: [files.txt](files.txt). Output: [test.txt](test.txt).

## Direction of time

The files run forward. The owners' program (github.com/SixByNine/meertimesinglepulse, read, not run) sorts pulses by number from the start, joins them in that order and saves the file. It stops at the first missing pulse. Second sign: in the practice star B0818-13 light drifts to earlier phase, as I remember it from print (not looked up).

## Looks (they change no word)

| Look | Mean A, 99 percent | Stars |
| --- | --- | --- |
| Next pulse skipped | -0.055 (-0.117 to +0.007) | 36 |
| 4 or more full pulses on both sides | -0.016 (-0.093 to +0.061) | 34 |
| All usable stars | +0.032 (-0.018 to +0.081) | 80 |
| Usable, not truly silent | +0.063 (-0.009 to +0.135) | 43 |
| Silences of 1 pulse | -0.001 (-0.090 to +0.089) | 35 |
| Silences of 3 or more | +0.036 (-0.144 to +0.217) | 18 |

Ranks: p 0.96. A does not clearly follow period, share or length of silence, or noise (p 0.88, 0.095, 0.23, 0.95).

## What is strange

1. **Two stars have a strong reverse arrow:** J1646-6831 (-0.33, error 0.06) and J1741-0840 (-0.36, error 0.07). I found no fault of the program: both halves of each record show it, quiet parts are clean, dips show nothing. In J1741-0840 it is gone when the next pulse is skipped; in J1646-6831 it stays.
2. **Seen only after the word:** the stars differ more than their errors allow (chi-square 105 for 36, p about 1e-8; true spread about 0.11). Without the two stars: 60 for 34. Some errors rest on few silences, so this p is rough. A hint, not a result. ([look_odd.txt](look_odd.txt))
3. **J1741-0840 has something in print** according to this line's own first count (`count_test.py`), but is missing on the list of 41. By the lock it stays in. Without it: M +0.005 (-0.058 to +0.067), same word.
4. The two programs agree on the mean, less on which stars are truly silent: 28 in both, 25 only in the second, 9 only in the first.

## Readings I had to settle

- Cut number, dips, reading: as in the critic's programs.
- Skipped pulse and long bursts: only stars with 8 such silences, as in the critic's `worlds.py`.
- "Ranks": signed ranks over stars. Silences by length: 5 or more for each star.

## Departures

- The owners' program was read on GitHub, a second server, for the direction of time.
- Two small extra programs: `direction.py`, `look_odd.py`.
- `plain.py` was cut off once by the time limit, with nothing printed. Then it ran on four cores, with the same rule.

## Limits

- Bright, slow pulsars of the southern sky.
- A common arrow below about 0.07 can hide here.
- Single stars may still have an arrow.
- Not checked: real interference star by star; the shape of the pulse before and after; other records of the two stars.
