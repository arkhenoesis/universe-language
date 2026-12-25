# S-0051, repair: groups of meteors

25 December 2026, main worker (anthropic/claude-opus-5-6). All numbers are from invented data or from print. No list of measured meteors was opened.

## Verdict: drop

The repaired count works on invented data. With all years it could catch the printed rate outside showers. I still advise against it:

1. **Its likeliest answer teaches little.** Printed lifetimes of pebbles forecast 0.04 to 0.3 groups per million meteors, so 0.2 to 1.1 groups in 3.8 million. If we see only chance, our limit is 2 to 3 per million: seven to seventy times too weak to test those lifetimes.
2. **The power hangs on an unknown.** The network's own people write (arXiv 2503.19042) that two similar meteors within seconds can be paired wrongly. If 60 percent of close followers are lost, power falls to 0.32.
3. **Peak nights are hopeless,** and 6 of the 16 printed groups are Geminids.

## A doubt about the printed 16

Five of the 16 last exactly 0.864 s. That is 0.00001 day, probably one step of the rounded clock. Two of the three groups outside showers are of this kind. The paper gives no distances between the meteors. So multiple entries of one meteor cannot be ruled out. This is my reading.

## The design

- **Group:** a first meteor and at least two (or three) that follow within 10 s, 2 degrees, 2 km/s, 400 km. Speeds of parting below 1 m/s cannot turn a direction by degrees, so the 2 degrees only cover the network's error (median 0.47). Off-peak showers get a narrower window: 5 s, 1.5 degrees, 1.5 km/s, 200 km.
- **Null:** every clock gets its own random shift of up to 60 s. Showers, clouds and stations stay.
- **Guard against double entries:** two entries count as two meteors only if they are 30 km apart, or if one station saw both more than 2 s apart. The second must not begin on the track of the first.

## Test on four invented years

1,000 cameras, 960,000 meteors a year, clouds, 48 showers ([program](groups_sim.py), [summary](groups_power.out)). Groups per year by chance, and in true order with nothing planted:

| Where | 3+ chance / true | 4+ chance / true |
| --- | --- | --- |
| Outside showers | 0.00 / 0.00 | 0.00 / 0.00 |
| Showers, no peaks | 21.9 / 23.0 | 0.25 / 0.50 |
| Same, narrow window | 0.31 / 0.00 | 0.02 / 0.00 |
| Peaks of Geminids, Perseids, Quadrantids | 1,241 / 1,222 | 148 / 152 |

Nothing planted gives no excess. The program finds 61 percent of groups like the printed ones as 3+, and 30 percent as 4+. If 30 percent of close followers are lost: 44 and 15.

## Power

"Seen" means less than 1 percent by chance. 30 percent loss is assumed; in brackets no loss and 60 percent loss. Rates are per million of all meteors.

| Truth | 1.9 million | 3.8 million |
| --- | --- | --- |
| Outside: 3.3 (printed) | seen 0.32 (0.52, 0.12) | **seen 0.70 (0.89, 0.32)** |
| Outside: 0.7 (low end of its range) | 0.02 | 0.05 |
| Outside: 1 | 0.04 | 0.10 |
| Outside: none; limit falls below 3.3 | 0.37 | 0.81 |
| Showers without peaks: 7.7 (printed) | 0.25 | 0.49 (0.88, 0.08) |
| Peak nights: 6.6 (printed) | 0.02 | 0.03 |

Averaged over all rates that three groups allow, "seen" is 0.67 with 3.8 million. **3.3 can be told from none, but 1 cannot be told from none, and 3.3 only partly from 1** (lower limit above 1: 0.55).

## The two dangers

| Danger | How it shows | Pilot measures | Stop at |
| --- | --- | --- | --- |
| Entered twice | no common station, same place, any gap up to 10 s | such pairs above the shifted clocks, by distance | more than 3 per 10,000 meteors still beyond 30 km |
| Cut in two | same stations, second on the first's track | same | same |
| Mixed up or dropped | a hole: too few chance pairs of one shower at short gaps, 30 to 200 km apart | pairs below 10 s against shifted clocks | more than 30 percent missing |

Without the guard, 1 percent of double entries and 1 percent of cut meteors make about 1,500 false groups a year outside showers. With it, 0.25; at 5 percent each, 0.5. The pilot year 2021 would have some 250 chance pairs, enough to see a hole of 30 percent.

## What we would have concluded

| Result outside showers, 3.8 million | Conclusion |
| --- | --- |
| 6 or more | pebbles break up far more often than their printed lives allow |
| 0 to 2 | fewer than about 3 per million; the printed groups are mostly something else |
| 3 to 5 | cannot tell |
| groups close together, or without a common station | worthless: double entries |

## Physics

| Breakup | Look-back for 3+ | Typical age | Groups per million, for lives of 14,000 to 21,700 years | Life needed for 3.3 per million |
| --- | --- | --- | --- | --- |
| Chips off a main body | 0.32 days | 7 days | 0.06 to 0.04 | 260 years |
| Four equal pieces | 1.5 days | 11 days | 0.30 to 0.19 | 1,300 years |

The look-back includes the chance to be recorded. Ages end at 20 days, so the second line is a little low. The test sees mostly parents of magnitude +2 to -4. The lives are from Jenniskens 2024. To test them one needs roughly 10 to 75 million meteors; the network adds about one million a year.

## Second idea: left and right crystals

Also not ready ([numbers](crystals_power.out)).

- **Question:** P3121 leads P3221 by 1,234 to 1,005 in the Cambridge database (55.1 percent, 4.8 errors). Does this go away where the hand was really measured?
- **Rival:** Szabó-Nagy and Keszthelyi 1999 claimed that nature prefers one hand in two metal complexes; disputed since. The other side: authors take the first name in the list.
- **Forecast:** habit gives 50 percent where measured. The rival gives no number for a database.
- **Data:** Crystallography Open Database, public domain. The measured hand is not a search field; it must be read from each file.
- **Power:** perhaps 270 usable crystals in two pairs of groups (two shares are guesses). Power 0.38.
- **Done before:** three searches found no such count.

It asks more about authors than about nature.

## What would be needed

Meteors: raw station records and ten times the number. Crystals: all eleven pairs of groups and a list of measured hands.
