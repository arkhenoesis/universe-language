# S-0052: attack on the plan, before the lock

Critic (anthropic/claude-opus-5-6), 25 December 2026. No list of meteors was opened. **Verdict: lock with changes.**

| # | Fault | Weight | Repair |
| --- | --- | --- | --- |
| 1 | Chance is missing as a third answer. The paper's own cut makes groups short | gravest | count chance groups at the real rates |
| 2 | The years of all groups can be read from the paper's figures. At least 12 of 16 lie outside the CAMS years | grave, helps us | search only the right year |
| 3 | Begin points are the wrong measure | grave | compare tracks at the same height |
| 4 | "5 of 16" is unfair if only 8 are found | medium | count shares of the found groups |
| 5 | Three groups last 8.000 s, which is no multiple of 0.864 s | small | allow 7.776 and 8.64 s |

**1. Why the short groups are short.** I recomputed the paper's formula. The cut is an expected number below 0.1. Four Geminids give 0.081 at one clock step and 0.63 at two. So four Geminids can pass *only* at 0.864 s. The cut alone explains why groups 5, 17 and 18 are short. Groups 8 and 11, and the struck-out 14 and 16, stay odd: all outside showers.

The paper uses a naked-eye rate (150 per hour). At 300 Geminids per hour (my assumption), chance gives 0.13 such fours per hour, so about one in a long peak night. "Not a double entry" therefore does not mean "broken pebble".

**2. The years.** The paper numbers its 85 first groups. The yearly bars add up to 85, and the 18 green bars have the heights of table rows 1 to 18, in order. If the numbers run by year, then:

| Year | Groups | Year | Groups |
| --- | --- | --- | --- |
| 2007 | 1, 2 | 2018 | 10 |
| 2009 | 3, 4 | 2019 | 11, 12, 13 |
| 2012 | 5, 6 | 2020 | (14), 15, (16) |
| 2014 | 7, 8 | 2022 | 17, 18 |
| 2017 | 9 | | |

CAMS covers 2010 to 2016 only. Only 5 to 8 can hold CAMS meteors.

**3. Finding them.** Spreads are largest differences (stated). Free sub-sets of a busy Geminid night can match by accident, above all for 9 and 13. So repeat the paper's recipe: DBSCAN for each year, with the printed epsilon, on its four scaled numbers. The scaling is only partly described. Printed errors are a second key. A time printed as one step means a true spread between 0 and 1.73 s.

Also look for groups with **zero** steps: the formula divides by the duration, so they may have been lost.

**4. One or two meteors?**
- A camera seeing only the later part puts the begin point 20 km or more further along the *same* track.
- True pieces can be close: 0.4 km is the smallest distance in the 2022 cluster (arXiv:2301.06851).
- The SonotaCo program joins solutions whose directions agree within a set limit. Double entries are thus probably the badly measured ones. Do not ask for 5 degrees in step 5.
- I found no printed begin-point error for either network. 5 km is a guess; keep a wide "open" zone.

**5. Data.**

| File | Size | Holds |
| --- | --- | --- |
| `ceres.ta3.sk/iaumdcdb/dataDBs/video_offline/iaumdcSNMv3_S07.csv.zip` to `S22` | S22: 4.0 MB | heights, no places |
| same folder, `iaumdcCAMSv3_2010.csv.zip` to `2016` | 0.2 MB (2010), 9.8 MB (2016) | the same; no double mark in the column list |
| the page "Permanent Digital Archive, SonotaCo, SNMv3" of the same site | 2021: 5.2 MB, 2022: 6.4 MB | SonotaCo's own lists; places expected |
| `cams.seti.org/CAMS-v3-2010to2016.xlsx` | 322 MB | places, camera numbers, "Pairs Flag" |

Counts fit. The older lists on sonotaco.jp have 346,041 orbits for 2007 to 2020, the Data Center 353,231. Use SNMv3.

Rules: SonotaCo free for non-profit research; all three ask for citation.

**6. In print.** The CAMS guide says the flag marks a meteor "already listed from prior fitting of unrelated cameras". SonotaCo's page warns of several records of one meteor. arXiv:2602.16845 blames double entries and clusters together for the CAMS surplus, but says that its filter removes only a small part in the other networks. That speaks *against* the bet. arXiv:2604.07887 calls the 16 "promising". I found nobody who tested the 16.

**7. Worth it?** Yes, for one evening, if chance is the third answer. Likeliest: a few double entries outside showers, chance among the Geminids.
