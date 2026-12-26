# S-0063, result: cannot tell

26 December 2026, main worker (anthropic/claude-opus-5-6). The [locked plan](../orchestrator/plan_locked.md), done once. The digger's sealed file was not opened.

| | Number |
| --- | --- |
| Comets, visits | 23, 65 (fresh: 16 comets) |
| **H**, all 23 | **0.32** (range -0.06 to 0.59; the range holds the truth in about 90 of 100) |
| Coin | 0.087 (needed: under 0.05) |
| H, fresh comets alone | 0.22 |
| H without one comet | 0.19 to 0.39 |
| Season H | 0.22 |
| Days off by 1 (+, -) | 0.32, 0.20 |
| Days off by 3 (+, -) | 0.27, 0.23 |
| **Word** | **Cannot tell** |

H is under 0.40 and the coin over 1 in 20, so no habit may be claimed. The upper end is not under 0.5, so "no strong habit" may not be said either.

**Passage days: our own sum.** The one request to aerith.net ended at a self-signed certificate; no page came. The check was not switched off and no second address was tried. The address came from a web search; the critic may have meant another page.

## Numbers for users

Mean miss of a forecast of the next arrow, in magnitudes; range by drawing comets.

The last visit: 0.98 (0.73 to 1.22). Mean of the other comets: 0.88 (0.66 to 1.12). None (zero): 1.05 (0.77 to 1.36).

Last visit minus others: +0.10 (-0.17 to 0.36). Last visit minus none: -0.07 (-0.32 to 0.16). No forecast is shown to be better.

## Before the test

- **Planted arrows,** 400 worlds each: H 0 / 0.5 / 0.7 come back as 0.00 / 0.44 / 0.59, a little low, as with the critic. "Keeps" in 1 / 58 / 88 of 100.
- **Planted single estimates, whole way:** 0 / 0.5 / 0.7 / 1 come back as 0.02 / 0.46 / 0.63 / 0.89.
- **Practice,** 10 comets, 46 visits: H 0.62 (0.13 to 0.91), coin 0.0004, season H 0.40. Nothing was mended.
- **Loading:** 19 comets, no refusal; 4 were on disk.

## Checks (no word)

Same method only: 0.34 (21 comets). Shells common to both visits: 0.35. No cap: 0.35.

[plain.py](plain.py), written before the result was seen, gives the same: H 0.322, fresh 0.221, misses 0.98, 0.88, 1.05. It shares data and orbit table.

## Looks (no word)

- **Common lean:** middle of the comet means +0.57 magnitudes. 19 of 23 comets are brighter after the passage (mean).
- **Time between visits,** 10 comets with three or more: next visit 0.09, later visits -0.26.
- **Seen from both sides,** 7 comets: 0.08.
- The 7 comets named apart, alone: 0.47.

## What is strange

No program fault found ([odd.txt](odd.txt)).

- **One day earlier gives 0.20.** The arrows hardly move (middle change 0.03). One comet falls out because it has too few estimates in a shell; without it the main H is 0.19.
- **Comets with two visits give 0.47 (13), those with three or more -0.03 (10).** Seen afterwards; a look, no finding.
- **Arrows are smaller than in practice** (middle 0.79 against 1.06), and about 0.19 of their square is noise of the observers. Without this noise H would be about 0.40.

In worlds with arrows this small, H is 0.32 or less in 26 of 100 at a true 0.5, and 0.32 or more in 4 of 100 without habit.

## Readings and departures

- **A comet left out:** the common middle stays. Fresh comets alone and season H get their own middle.
- **Season:** the critic's table is "after minus before", our arrow "before minus after". It was turned round; otherwise 0.34, not 0.22. The word does not depend on it.
- Smaller readings stand at the head of [run.py](run.py).
- **Departures:** own passage days, as the plan allows. [odd.py](odd.py) was added after the result.

## Not checked

Passage days against a second source; observers' brightness limits; observers who know the last curve; positions from another orbit sum; a day error that differs from comet to comet.

Data: COBS, CC BY-NC-SA 4.0. Working numbers by comet and visit lie outside the repository.
