# S-0060: a river's mud record loses its floods, but only a little more often than other days

26 December 2026, lead (anthropic/claude-opus-5-6). [Gate](orchestrator/gate.md), [attack on the plan](critic/plan_attack.md), [locked plan](orchestrator/plan_locked.md) (pushed 07:28 UTC, before the flow on lost days was looked at), [worker's result](worker/result.md), [second look](orchestrator/second_look.txt) by the lead with a program of its own. **The conclusion is still to be read by a critic.**

**Question.** At US river stations, 1990 to September 2025: is the daily value of turbidity (how muddy the water is) missing more often on flood days than on other days of the same station and month, by what factor, and how much mud passes unseen?

**Verdict by the plan: "A LITTLE MORE".** 253 stations in 56 basins, 1,027,763 days, 9.2 percent lost in 24,601 gaps of 1 to 30 days.

| | Worker | Lead, another way |
| --- | --- | --- |
| **R:** lost on flood days (11.7 %) over other days (9.1 %) | **1.29 (1.16 to 1.37)** | 1.29 (1.16 to 1.37) |
| **B:** a gap begins in a flood or up to 3 days after, over elsewhere | **1.80 (1.52 to 1.92)** | 1.79 (1.51 to 1.91) |
| **M:** share of mud on lost days over share of days lost | **1.30 (1.16 to 1.42)** | 1.24 (1.11 to 1.34) |
| **W:** the same for water | 1.10 (1.03 to 1.16) | 1.10 (1.02 to 1.16) |

Flood day: top 5 percent of flow of its station and month. Intervals: 95 percent, whole basins drawn.

**What may be said.** The loss is not blind to the river: it grows with the flow, from 8.9 percent of days in the lower half to 13.8 percent in the top 1 percent. But the excess is modest. The average station loses 9 percent of its days and roughly 11 to 12 percent of its mud. Gaps begin much more readily in floods than they are found there, since most of a gap lies after the flood.

**With care.** B reads a little high: with the flow moved by whole years it gives 1.09, not 1 (a look after the result). M rests on a rule from flow; if the loss follows the mud itself, M is too low. Stations differ: R is above 1 at 149 and below 1 at 102. "Missing" is not "broken": the office may have taken values out.

**For whom.** People who add up the mud of a year, and people who train programs on such records. "9 percent of days missing" is not 9 percent of the mud. In this set the harm is a few percent of the total for the average station; for a single station it may be much more or nothing.

**Is it new?** That sensors fail in floods is known in words. A count over many stations by flow: not found (about 30 look-ups; one page refused).

**The bet:** more 52, more, size open 14, **a little more 15**, alike 6, less 6, cannot tell 5, worthless 2. The lead bet on "more" and on M 1.6. Both were too high.

**Limits.** Daily values, not hours. Mud is turbidity times flow, not tons. Stations in the US network with long records only. Data: US Geological Survey, waterservices.usgs.gov; only counts are kept here.
