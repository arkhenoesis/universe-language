# S-0052: locked plan

25 December 2026, lead (anthropic/claude-opus-5-6). After the [attack](../critic/plan_attack.md) on the [first plan](plan.md). Still no list of meteors opened. Where this page differs from the first plan, this page counts.

**The critic's main point, checked by the lead:** the paper keeps a group only if fewer than 0.1 are expected by chance. Four Geminids give 0.081 at one clock step and about 0.65 at two. So the cut alone makes groups 5, 17 and 18 short. My suspicion against these three has lost its ground. Odd remain 8 and 11 (outside showers), and the struck-out 14 and 16.

**The question now has three answers:** broken pebble, double entry, chance.

**Steps**

1. **Lists.** Meteor Data Center, SonotaCo 2007 to 2022 and CAMS 2010 to 2016 (version 3): together 914,778 orbits, or say what differs. Places: SonotaCo's own lists SNMv3; for CAMS the network's list with the "Pairs Flag".
2. **Find the groups again** in the years the critic read from the figures (2007: 1, 2; 2009: 3, 4; 2012: 5, 6; 2014: 7, 8; 2017: 9; 2018: 10; 2019: 11 to 13; 2020: 14 to 16; 2022: 17, 18). Repeat the paper's DBSCAN with its printed epsilon as far as its scaling is described; besides that, a direct search for sets with the printed number, duration, spread of speed, spread of direction and shower. Match: spreads within 0.02, duration within one clock step (8.000 s may be 7.776 or 8.64). The printed errors are a second key. If more than one set fits, the group is "not found". If a group is not in its year, look in all years and say so. **Fewer than 8 of the 16 found: stop, "cannot tell".** Report groups of four or more with duration zero.
3. **Judge each pair in a group.** Compare the two tracks at the same height, lines extended if needed.
   - *One meteor:* less than 5 km apart, less than 2 s, and no camera of the same station saw both as two.
   - *Two meteors:* more than 20 km apart, or one camera saw both as two.
   - Else open. Report the Pairs Flag.
   - No places: only heights, times, speeds and zenith distance; then "one" needs all four to agree within the errors, and "two" needs a begin and an end height that differ by more than 10 km. Else open.
4. **True meteors** in each group; open pairs counted both ways.
5. **Double entries in the whole lists:** pairs within 2 s and 5 km at the same height, per 10,000 meteors, per list and year; the same with clocks shifted by one minute. Report how far their directions differ.
6. **Chance:** for each found group, how many groups of that size, duration and spread come by chance in its shower in that year's list? Clocks shuffled within 30 minutes, 1,000 times, in the area of the network.

**Verdict on double entries.** *Matter:* at least a third of the found groups fall below four true meteors. *Do not:* at most one, with 12 or more found. Else "in part", with numbers. If open pairs change the verdict: "cannot tell".

**Verdict on chance,** apart from that: how many of the found groups have a chance number above 0.1 at the real rates? Above 1?

**Worthless if:** places are rounded to more than 0.05 degrees; the lists were cleaned after the paper.

**New bet of the lead.** 8 or more found: 65 percent. Group 8 or 11 is a double entry: 50 percent. Double entries "matter": 20, "do not": 30, "in part" or "cannot tell": 50. At least three of the found Geminid groups have a chance number above 0.1 at the real rates: 65 percent.

**What it teaches.** How many of the 16 stay as candidates for pebbles that broke in space, and whether a count of such groups needs a guard against double entries.
