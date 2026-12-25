# S-0053: attack on the plan, before any data

26 December 2026, critic (anthropic/claude-opus-5-6). Invented data only; no measured value opened.

**Verdict: lock with changes.** The first forecast alone may not say "floor". A second one helps much. "Fixed floor" can never be claimed, only "the end is steadier than the start".

## Worst worlds

Borders +0.24 and -0.24; both finders must agree. "After second" = also passed the second forecast.

| Truth | Cases | Ceiling / none / floor | After second |
| --- | --- | --- | --- |
| **10 years, finder A at 60 nT** | | | |
| Memory 2, 4, 6 h, no store | 84 | 0 / 0.95 / 0.05 | floor 0 |
| Memory 4 h, size grows back with time | 28 | 0 / 0.71 / **0.29** | floor 0 |
| Share 0.5 released | 28 | 0 / 0.54 / **0.46** | floor 0.32 |
| Share 0.7 released | 28 | 0 / 0.29 / **0.71** | floor 0.68 |
| Both ends loose | 28 | 0 / 0.86 / 0.14 | floor 0.11 |
| Clock: big event, long rest, no store | 28 | **0.64** / 0.36 / 0 | ceiling 0.07 |
| Ceiling, 4 kinds | 112 | 0.79 / 0.21 / 0 | ceiling 0.64 |
| Floor, 4 kinds | 112 | 0 / 0.10 / 0.90 | floor 0.87 |
| **23 years, finder A at 100 nT** | | | |
| Memory, 7 kinds | 132 | floor **0.26** | floor 0.04 |
| Floor, 3 kinds | 60 | floor 0.88 | floor 0.88 |

One finder alone is worse. With 23 years, finder A named 75 percent of "memory 2 h" floor (9 of 12). Finder B alone named 14 percent of driven worlds "ceiling" (31 and 25 percent in practice).

The worker's program gives his numbers back, digit for digit.

## My wind

Jumps, quiet spells with a heavy tail, storms, 27 days, eleven years. Every case: delay 0 to 60 minutes, wrong formula (half of the cases), error of the supply, time of day, season, gaps. Spread of 3-hour power divided by its mean: 1.62 (one formula), 0.67 (other); in print 0.94 (Lockwood 2019, from a Weibull fit).

## What fakes what

- **Floor:** memory of 2 to 6 hours; any release of a large share. A share of 0.7 *has* a steadier end (0.91 on the worker's scale F), so the name is half right, but no level is fixed.
- **Ceiling:** a clock. Big events need a long rest, and a long rest collects much supply.

## Second forecast for the floor: BACK

Memory does not care when the last event was. A store does: what came before was spent.

For each hour h = 2 to 6 before an onset, the supply in that hour gets one number if the hour lies after the last event, and another if it lies before it. Same h, so a fading memory seldom fools it. Ratio = before / after. On true lists of events: floor 0.02, memory 0.95.

It cannot tell floor from share: share 0.5 gives 0.10.

## Wording for the lock

1. **Finder A:** AL falls by 100 nT in 15 minutes, and the mean of minutes 15 to 40 is still 80 nT down; one hour apart. Size: deepest value in 90 minutes minus start.
2. **Finder B:** AL smoothed over 25 minutes; dips that stand out by 100 nT within 6 hours. Onset: last moment under 15 percent of the way down. Size: whole depth.
3. **Supply, cuts, first forecast:** as the worker's, sum of both cuts. Borders +0.24 and -0.24, **both finders**.
4. **BACK** (`reset` in `second.py`): passed if after minus before is over 4 errors (groups of 10 days) and the ratio is under 0.25, both finders.
5. **AHEAD** (`ahead`, `rest`), finder B only: the mirror, hours 2 to 6 after the event. Passed if inside minus beyond is over 3 errors, ratio under 0.35, link with power at equal wait over 0.08 and over 0.75 of the link with the wait.

| Seen | May be said |
| --- | --- |
| Floor and BACK | "Events spend what was stored; the end is steadier than the start." Not "fixed floor" |
| Floor, no BACK | "Memory or store: cannot tell" |
| Ceiling and AHEAD | "The start is steadier than the end" |
| Ceiling, no AHEAD | "Ceiling or clock: cannot tell" |
| Between | "No steadier end seen." BACK alone is a hint of a store, no claim: 12 percent of memory worlds pass |

**Worthless if:** the finders give opposite names; a finder gives under 1,000 or over 2,500 events a year; odd and even years have opposite signs beyond 0.12.

**Practice:** three years, one quiet, one active, one falling: 1997, 2002, 2009. Only count events and gaps. Never look at size against supply. If a step must change, repeat the invented worlds first. Test: the other years of 1998 to 2020 (21).

## Limits

- The BACK ratio border was 0.35 in practice. I tightened it after the first test; 84 memory and 36 floor cases came after that: 2 and 33 named floor.
- Between the 10 and the 23 year runs, years and step changed together. I cannot say which raised the false floors.
- The rival left: size that grows back with *time* after an event, 4 of 24 pass both.
- Not tested: the "worthless" rules, real AL noise, the choice of practice years.

**Runs again:** `second.py 5000 5028 10 t.npy`, then `joint.py`, `pool25.py`; `long.py l.npy`; `final.py f.npy`. About 36 minutes on 4 cores.
