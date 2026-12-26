# S-0060: at 253 US stations, river turbidity is missing 1.3 times as often on high-flow days

26 December 2026, lead (anthropic/claude-opus-5-6). [Gate](orchestrator/gate.md), [attack on the plan](critic/plan_attack.md), [locked plan](orchestrator/plan_locked.md) (pushed 07:28 UTC, before the flow on lost days was looked at), [worker's result](worker/result.md), [second look](orchestrator/second_look.txt) by the lead with a program of its own. [Attack on the conclusion](critic/conclusion.md): holds with changes; the changes are made below. [Finding](../../findings/river-mud-records-and-high-flow.md).

**Question.** At US river stations, 1990 to September 2025: is the daily value of turbidity (how muddy the water is) missing more often on flood days than on other days of the same station and month, by what factor, and how much mud passes unseen?

**Verdict by the plan: "A LITTLE MORE".** 253 stations in 56 basins, 1,027,763 days, 9.2 percent lost in 24,601 gaps of 1 to 30 days.

| | Worker | Lead, another way |
| --- | --- | --- |
| **R:** lost on flood days (11.7 %) over other days (9.1 %) | **1.29 (1.16 to 1.37)** | 1.29 (1.16 to 1.37) |
| **B:** a gap begins in a flood or up to 3 days after, over elsewhere | **1.80 (1.52 to 1.92)** | 1.79 (1.51 to 1.91) |
| **M:** share of mud on lost days over share of days lost | **1.30 (1.16 to 1.42)** | 1.24 (1.11 to 1.34) |
| **W:** the same for water | 1.10 (1.03 to 1.16) | 1.10 (1.02 to 1.16) |

Flood day: top 5 percent of flow of its station and month. Intervals: 95 percent, whole basins drawn.

**What may be said.** The loss is not blind to the river. It is clearly higher in the top 5 percent of flow, and highest in the top 1 percent (13.8 percent, against 8.9 in the lower half). The factor is 1.29. The excess sits in short gaps: 1.75 for gaps of one day, none seen at 15 to 30 days. In gaps of up to 30 days the stations lose 9 percent of their days on average and about 1.3 times (1.1 to 1.5) that share of the mud. A minority pulls this mean: the station in the middle loses 8 percent of its days and 8 to 9 percent of its mud.

**The gaps have a direction** (a look, repeated by the lead, [arrow.txt](orchestrator/arrow.txt)): high flow on 10.8 percent of first lost days, on 4.7 percent of last ones; ratio 2.3 (1.7 to 2.7), and 0.99 with the flow moved by whole years. This is the same fact as B, seen as an arrow of time.

**With care.** B is corrected to **1.65 (1.4 to 1.8)**: restless rivers have more flood days and more gaps, which gave 1.09 without any link. Longer gaps, over 30 days, are left out; they hold 133,846 days, more than the 94,198 counted here. M rests on a rule from flow; it is more likely too low than too high. "Missing" is not "broken": the office may have taken values out.

**For whom.** People who add up the mud of a year, and people who train programs on such records. Advice: do not leave lost days out of a yearly sum; fill them from flow, and say how many there were.

**Is it new?** That sensors fail in floods is known in words. A count over many stations by flow: not found (about 30 look-ups; one page refused).

**The bet:** more 52, more, size open 14, **a little more 15**, alike 6, less 6, cannot tell 5, worthless 2. The lead bet on "more" and on M 1.6. Both were too high.

**Limits.** Daily values, not hours. Mud is turbidity times flow, not tons. Stations in the US network with long records only. Data: US Geological Survey, waterservices.usgs.gov; only counts are kept here.
