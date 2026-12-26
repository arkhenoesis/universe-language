# S-0061: has the idea been printed?

26 December 2026, digger. 35 look-ups.

**Verdict: partly.** The parts are in print. I did not find the link itself: a change in a station's rain digits used to date a temperature break, then tested against neighbours.

| Work (as seen) | Read | What it has | What is missing |
| --- | --- | --- | --- |
| Rhines and others 2015, Decoding the precision of historical temperature observations (QJRMS) | abstract | Recorded values reveal precision and units; this can help find temperature inhomogeneities | Temperature's own digits; rain is named only as another possible use; the abstract reports no rain-to-temperature test |
| Daly and others 2007, Observer bias in daily precipitation measurements at US cooperative network stations (BAMS) | abstract | 5/10 bias and lost light rain; varies strongly in space and time | Nothing on dating breaks. Full text unread, so this is the main gap |
| Hunziker and others 2018, Effects of undetected data quality issues on climatological analyses (Clim. Past) | in part (searched by key words) | Uneven decimals in temperature and rain used as quality flags; break detection too | In the parts seen: flags remove segments; they do not date temperature breaks |
| Hunziker and others 2017, Identifying, attributing, and overcoming common data quality issues of manned station observations | abstract | Many faults come from observers | No dating of breaks |
| Fowler, Tollerud, Brown, Inhomogeneity Detection for COOP Network Precipitation Measurements (conference; Iowa) | search answer only | Breaks in rain records from reporting or surroundings | Rain only, as far as shown |
| Conference paper on precipitation frequency and gauge-site monitoring, 2004 (Iowa) | search answer only | Rain checked against neighbours | Uses neighbours; no temperature seen |
| European daily series work (title seen: Homogeneity of 20th Century European Daily Temperature and Precipitation Series) | search answer only | Wet-day counts tested with temperature-range series for breaks | Statistical tests, not digits |

**Titles only:** 93 works citing Daly, 23 citing Rhines (OpenAlex). None announces this idea. A title cannot rule out a passage inside a paper.

The main worker's "Iowa paper": the two Iowa rows are the nearest I met; I cannot say either is meant.

## Station history (US)

- **Door:** HOMR, the NCEI station history database. A search answer says it has a JSON web service (`date=all` gives the whole history). Report files (Master Station History Report, standard and enhanced) are listed too.
- **Robots:** `www.ncei.noaa.gov` does not bar `/access/homr`; it bars paths starting `/data`. Check the file's path before any download.
- **Terms** (dataset page, read in part): cite the source; no warranty; electronic downloads free in most cases. The API page timed out twice, so **API terms are unread**.
- **Changes of observer:** **not established**. The reports make a new record when a reported field changes; I did not see the field list. A search answer says forms with observer names are not public.
- No single station's data was loaded.

## Could not read

- Daly full text: PRISM's copy gave "not found" (two tries); the journal site refused (403).
- Rhines full text: the Harvard and eScholarship hosts refused their robots page; DASH gave an empty 202. Not used.
- Confex (conference abstracts): its robots page bars AI programs. Not used.
- HOMR API page: timeouts.
