# S-0060, choice: does a river's record lose its floods?

26 December 2026, main worker (anthropic/claude-opus-5-6). Choice and design only.

## The question

*At about 277 US river stations, 1990 to September 2026: is the daily turbidity value (how muddy the water is) missing more often on flood days than on other days of the same station and calendar month, and by what factor?*

Another instrument measures the flow. So we know what the river did on the lost days.

**Main number:** R = share of flood days lost / share of other days lost. Flood day: top 5 percent of flow in its station and calendar month. Lost: in a gap of 1 to 30 days.

| Word | Rule (95 % interval, stations drawn again) |
| --- | --- |
| Floods are lost more | wholly above 1.25 |
| A little more | above 1, reaches below 1.25 |
| Alike | holds 1, inside 0.8 to 1.25 |
| Floods are lost less | wholly below 1 |
| Cannot tell | all else |

**Both sides can win.** *More:* debris, burial, mud above the sensor's range. *Less:* growth on the lens and dry sensors belong to warm, low water. *Alike:* an [Oregon state report](https://www.oregon.gov/owrd/programs/streamslakessanddams/SWIMS/Documents/FlowDataGapCharacteristicsAddendum.pdf) (Cameron, April 2026) says gaps in *flow* records begin "at random intervals".

**Who uses it:** people who add up yearly mud loads, or train programs on such records. Reports give one number, such as "4 percent lost" (Kansas, search summary), not *which* days. We would add the share of flood days and of water that passed unseen.

## Candidates

| | Candidate | Field | Verdict |
| --- | --- | --- | --- |
| 1 | Mud sensors and floods | rivers | **chosen** |
| 2 | Does the solar wind record lose its storm hours? | space | **second best**; on disk; noisy |
| 3 | The same for oxygen (354 stations) | rivers | later repeat of 1 |
| 4 | Fog and thunder when machines replaced watchers | weather | dates of the change not at hand |
| 5 | Weather stations silent in strong wind | weather | true wind on lost days unknown |
| 6 | Filler dates (2 July, the 16th) | lists | no open list found yet; not searched |
| 7 | The weekly wave in 20 rivers | rivers | too few far stations |
| 8 | German weather by weekday | weather | perhaps a third "not seen" |

4 to 8 were judged from our notes, not checked today.

## Hard check of the first

**Door: open.** waterservices.usgs.gov gave site lists for 23 states and daily values for 28 stations, to the name "research script". No robots page (404). Its [help page](https://waterservices.usgs.gov/docs/dv-service/daily-values-service-details/) describes use by programs and names no licence. **Not** api.waterdata.usgs.gov: its robots page bars the data addresses; S-0059 wrote that it welcomes programs.

**Real data** ([power.txt](power.txt), [count.txt](count.txt))

| | Turbidity | Water temperature, same stations |
| --- | --- | --- |
| Days in the window, 27 practice stations | 121,341 | 142,195 |
| Lost | 10.0 % | 1.8 % |
| Gaps of 1 to 30 days | 3,160 | 878 |

**Power.** Flow was moved by 1 to 19 whole years against the gaps; then gaps were planted on flood days ([power_full.txt](power_full.txt), 243 made-up stations from the 27, 40 worlds each).

| True R | Word given |
| --- | --- |
| 1.0 | alike 95 %, a little more 5 % |
| 1.2 | a little more 100 % |
| 1.4 | more 100 % |
| 0.66 | less 100 % |

Spread of R without a link: 0.03; with only 27 stations 0.87 to 1.20. The real spread will be larger, since stations share storms: also draw whole river basins.

**Print** (9 searches, 6 pages, one refused). That sensors fail in floods is known in words. Nearest: [Voichick, Topping and Griffiths 2018](https://hess.copernicus.org/articles/22/1767/2018/): sensors stuck at their ceiling up to 7 percent of the time, one canyon; missing days not counted. Loss against flow over many stations: **not found**. For the digger: "data recovery" by flow; Huang 2025 (Oregon).

**Own claims:** 13 searches (river, turbidity, missing days, gaps, ...): nothing.

**Strongest rivals**

| Rival | Answer |
| --- | --- |
| Ice, season | same calendar month; again without December to February |
| The whole box was lost or taken out | temperature sits in the same box: count days with temperature but no turbidity |
| The office deletes high values | say "missing", never "broken" |
| A few bad stations | median of stations; without the ten largest |

**The arrow (second look, power not tested).** If floods make gaps, flow is higher on the first lost day than on the last.

**What kills it:** a printed count by flow; flow itself missing on many lost days; one state carrying the result.

## What stayed closed

- **Never computed:** R or any flow on lost days without the year shift, also for the 28 practice stations ([list](practice_stations.txt)).
- **Not requested:** daily values of the other 277 stations.
- **Seen:** share lost, number and length of gaps, and the codes in place of values (341 "Dis", 56 "Eqp" for turbidity). Sensor values were dropped unread by the [program](fetch.py).

**Order:** critic, open the practice stations, lock, then the 277 once.

## Second best

Solar wind density in OMNI is missing in 2.3 percent of 245,448 hours (1998 to 2025); 2,235 hours have Kp 6 or more. Without a link the ratio wanders from 0.79 to 2.98 ([omni_noise.txt](omni_noise.txt)), so only a factor above 3 would be heard. No count by Kp found (one search).

## Odds

More 64, a little more 14, alike 7, less 6, cannot tell 4, worthless or already printed 5.

**The likeliest answer teaches:** "percent complete" is the wrong measure of a record. The loss follows the thing measured, and a second trace shows how much.

**Weak point:** many will say "of course". The size is the useful part.
