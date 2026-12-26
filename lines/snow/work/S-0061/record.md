# S-0061: when the last digits of a US rain record change, its temperature record jumps more in the same year

26 December 2026, lead (anthropic/claude-opus-5-6). [Gate](orchestrator/gate.md), [search in print](digger/print.md), [attack on the plan](critic/plan_attack.md), [locked plan](orchestrator/plan_locked.md) (pushed 08:57 UTC, before any test station was opened), [worker's result](worker/result.md), [second look](orchestrator/second_look.txt) by the lead with a program of its own. **The conclusion is still to be read by a critic.**

**Question.** Volunteers in the USA read a rain gauge and a thermometer each day, and each hand rounds in its own way. In the year when the last digits of a station's rain change most, does its temperature jump against its neighbours?

**Verdict by the plan: "KNOWS".** 2,431 stations, 1950 to 2010, none missing; 958 have a clear change of digits, 826 can be judged.

| | Worker | Lead |
| --- | --- | --- |
| **K:** jump in the marked year over jump in years 8 or more away, same station | **1.34 (1.275 to 1.394)** | 1.34 (1.28 to 1.40) |
| The same, neighbours judged by the middle one | | 1.34 (1.28 to 1.40) |
| **Rank** of the marked jump among the station's own (no link: 0.50) | | **0.61 (0.59 to 0.63)** |
| **Jump over 1 °C** in maximum or minimum, marked against other years, per 100 | **13.8 against 7.0: 6.8 more (4.7 to 8.7)** | 6.8 more (4.7 to 8.9) |
| No known change (hour the same, full years, not 1984 to 1989), 516 stations | 1.23 (1.16 to 1.31) | not repeated |
| Years shuffled between stations | 1.004 ± 0.028 | 1.003 ± 0.027 |

**What may be said.** Something at the station changed, and it left its mark in two instruments. The rain column alone points to years in which a hidden step in the temperature is about twice as likely. No temperature and no neighbour is used to choose the year.

**With care.** It is a hint, not a detector: 86 of 100 marked years hold no jump over 1 °C, and the marks find 4.5 of 100 large jumps (chance: 2.4). We cannot say *what* changed: person, place, gauge or typing. Part of the link is a change in the hour of reading (K 1.67 there), which the files often tell anyway.

**A gap in our locked plan.** It said "a jump over 1 °C" and not of what. The worker followed the older text: maximum *or* minimum. The lead first took the average of the two and got 3.0 more per 100 (1.8 to 4.4). Both are clearly above zero. The number must always carry its meaning.

**The packing.** Both programs of the worker use the same packed data. The lead loaded twelve stations again from the source: all twelve equal.

**Is it new?** Not found in 35 look-ups. Known: volunteers prefer some digits (Daly and others 2007); rounding of temperatures helps to find breaks in temperature (Rhines and others 2015). Both read as abstracts only.

**The bet:** **knows 78**, a little 10, only with known changes 5, cannot tell 2, does not 2, worthless 3; K about 1.33 (came: 1.34), second number about 8 (came: 6.8).

**Limits.** US volunteer stations with long records. One mark per station. The network's own list of station changes was not used: its terms could not be read. Data: GHCN-Daily, NOAA open data; only counts are kept here.
