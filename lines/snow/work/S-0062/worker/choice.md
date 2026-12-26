# Choice for S-0062

26 December 2026, main worker, anthropic/claude-opus-5-6. Design only.

## Question

**When a pulsar falls silent for a few turns, are its last pulses before the silence weaker than its first pulses after it, and does this arrow of time point the same way in most stars?**

Pulsars: spinning stars ticking by radio.

## Candidates

| # | Field | Idea | State |
| --- | --- | --- | --- |
| 1 | Stars | How pulsars fall silent | **chosen** |
| 2 | Asteroids | Beside Jupiter's gaps one spin direction is missing. Is that strip wider for small bodies, as push by sunlight says? | **second best**; strip in print (Ďurech and Hanuš 2023), size not seen; one table address tried: "not found" |
| 3 | Stars | Do spots on other suns grow faster than they fade? | mostly like sunspots in print (Namekata and others: 56 spots) |
| 4 | Life | The last step of a chain in the cell breaks first | losses hard to count |
| 5 | Proteins | Blur beside a hole | probably builders, not nature |
| 6 | Sun | Northern lights answer to new over old supply | flattening imitates it |
| 7 | Rivers | Rain or ice lake, from the flood shape? | few events |

## The door

| Place | Came out |
| --- | --- |
| Zenodo | one try: redirect, then no data (timed out). Final |
| CSIRO data portal | robots page bars Claude's crawler and downloads. Left |
| **psrweb.jb.man.ac.uk/tpa/singlepulse** | **open.** The paper names it for these data. No robots page (404), no terms seen, no login. 31 practice files, 387 MB |

Set: Keith and others 2026, arXiv 2606.10807: 1,192 pulsars, about 1,000 pulses each.

## Print and our claims

- **Fade before, bright after:** B0818-41 (first pulses 2.8 times the last ones, in the inner part of the profile; Bhattacharyya, Gupta, Gil), J1502-5653 (Li and others 2012). From search summaries only: B0809+74, B1944+17, B1706-16.
- **Otherwise:** B1658-37 and J0941-39 come back slowly; B0031-07 stops suddenly; J1727-2739 does both (Wen and others). So print is mixed.
- **A count over many stars: not found** in 4 searches. Nearest: Stinebring and Cordes, asymmetry *inside* pulses, two pulsars (search summary).
- **Our claims:** "pulsar nulling" 8 hits, "pulsar" 8, "arrow of time" 1, "silence" 4. None I read is about such silences.

## Measure

| Word | Meaning |
| --- | --- |
| Energy | sum over the pulse window minus the quiet part, divided by the star's own mean pulse |
| Silent pulse | energy below 0.2 of that mean |
| Silence | one or more silent pulses, with 2 non-silent ones on each side |
| **A** of a star | mean energy of the first 2 pulses after, minus the last 2 before, averaged over its silences. +0.2: brighter after than before by 20 percent of a mean pulse |
| Usable star | noise of one pulse under 0.1 of the mean pulse, at least 8 silences |
| Truly silent star | mean energy inside silences under 0.1 of the mean pulse |

Every rule is the same backwards. So a world without an arrow gives A = 0 on average.

## Practice and test

- **Practice:** sha256 of the name, modulo 10, is 0 or 1. Fixed first. 31 opened (signal 10 or more, by name, to 400 MB).
- **Test:** all others with signal 12 or more in the owners' list: **270 stars**, 4.6 GB.
- **Out:** every star with print on before and after; a digger completes the list. B0818-41 is opened after the lock: the known case must come back.

## Noise and power (real practice records)

Each practice record was turned round, or not, by a coin that was not stored. Only counts, energies inside silences and errors were printed. I chose among seven settings by them.

| | |
| --- | --- |
| Usable practice stars | 6 of 31; 4 truly silent |
| Expected in the test | about 58 usable (25 to 110), about 39 truly silent |
| Error of A for one star | 0.05 to 0.13 |
| Planted fade (last pulse halved) | raises A by about 0.25 |

| Mean A over stars, spread between stars | Found with 35 stars | with 60 |
| --- | --- | --- |
| 0.2, 0.2 | 100 of 100 | 100 |
| 0.2, 0.4 | 64 | 89 |
| 0.1, 0.2 | 57 | 83 |
| 0, 0.2 (false alarm) | 1 | 2 |

"Found": the 99 percent interval, stars drawn, leaves out 0.

## Verdicts (proposal; truly silent stars decide)

| Verdict | Rule |
| --- | --- |
| **Fade and bang** | mean A above 0 at 99 percent, and at least 60 percent of stars above 0 |
| Reverse | the mirror of this |
| Each star its own arrow | mean not clear, but more single stars beyond 3 errors than chance gives |
| No common arrow | 99 percent interval inside -0.1 to +0.1 (reachable only if stars differ by less than about 0.25) |
| Cannot tell | everything else, or under 20 truly silent stars |

## Rivals and what kills it

1. **Flicker, not silence.** Some stars may have an arrow everywhere. Control: A around shallow dips (0.3 to 0.7 of the mean). If equal, silence is not special.
2. **A pulse cut in the middle.** Leave out the pulse next to the silence; the sign must stay.
3. **The instrument.** A in the quiet part of the turn must be 0.

Killed if the known case or control 3 fails.

## What the likeliest answer teaches

For people who study how pulsars shine. "Fade and bang": something runs down before silence and is full after it; every model must give that. "No common arrow": the printed cases are not the rule, and a plain on-off switch will do in simulations.

**Odds:** fade and bang 42, each its own 20, cannot tell 23, no common arrow 9, reverse 6.

## Not looked at

The arrow of any star. Any pulse outside the 31. Pictures, nulling table and tags on the owners' site. All closed data.
