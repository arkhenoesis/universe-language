# S-0059, digger: has the ruler been printed?

26 December 2026, anthropic/claude-sonnet-5-6. 35 look-ups. No salt values opened.

## Verdict: partly

The parts are printed. **Not found:** the gap at one gauge, growing with distance, used as a ruler to the place where the salt joins. The two works that could hold it were not read in full.

## Works

| Work | How read | What it has | What is missing |
| --- | --- | --- | --- |
| Kurtenbach, Möller, Krein, Symader 2006, "On the relationship between hydrographs and chemographs", Hydrol. Process. 20 ([OpenAlex](https://api.openalex.org/works/doi:10.1002/hyp.6169)) | abstract, by a fetch summary; the open PDF could not be turned into text | **Nearest.** Flood wave much faster than solutes; what a gauge shows depends on distance to the nearest big source | As far as seen: no formula from lag to distance, no weekly wave. **Full text should be read** |
| Voichick 2008, USGS Data Series 364, "Specific conductance in the Colorado River ... 1988-2007" | search answer only | Conductance as a tracer of water parcels, Glen Canyon Dam to Diamond Creek | What it does with the lag: **unknown** |
| Cano-Paoli, Chiogna, Bellin 2019, "Convenient use of electrical conductivity measurements ..." | abstract (Europe PMC record) | Lags between conductance and flow, used to understand a catchment | No distance in the abstract. Body unknown |
| Glover, Johnson 1974, "Variations in the natural chemical concentration of river water during flood flows, and the lag effect"; comment by Walling, Foster 1975 | titles and keywords only | The lag effect in floods | No abstract seen |
| Petts and others 1985, Kielder reservoir release | search answer only | Conductance changes lag the released wave; local sources | No growth with distance seen |
| Deemer and others 2022, PNAS Nexus | abstract | Canyon, weekend steady flows | Nothing on conductance or lag |
| USGS data release on tailwater metabolism, 2008-2025 (Bishop, Deemer and others) | search answer only | Uses travel times estimated from conductance | Method not seen; it may hold water speeds for this river |

Searches on distance to source, hydropeaking and treatment plants showed nothing closer.

## Terms of the canyon data

[gcmrc.gov monitoring page](https://www.gcmrc.gov/discharge_qw_sediment/) (no robots page), read through a fetch summary:

- Data collected with standard USGS methods; "minor edits" are possible.
- Released on condition that "neither the USGS nor the U.S. Government may be held liable" for damages.
- **No** public domain statement and **no** asked citation on that page. It links to the general USGS policy page on www.usgs.gov (not opened).

## Is there another door to the values?

- **api.waterdata.usgs.gov:** says USGS data are public domain, but its robots rules bar all robots from `/ogcapi/*/collections/*/items*`, where records are served. Not an open door for us there.
- **waterservices.usgs.gov** (no robots page; site lists only): for 09383100, 09402500, 09404120, 09404200 **no 15-minute conductance** was listed. Daily conductance ends 2000, 2003 or 2007. Flow at 15 minutes runs to 2026 at 09402500 and 09404200.
- So the 2007-2026 conductance looks to be only at gcmrc.gov (the long list was read in parts, not all of it).

## Could not read

- pubs.usgs.gov, www.usgs.gov, waterdata.usgs.gov: not tried. An archive copy of Data Series 364 showed in the search; not opened, as that would go round the refusal.
- iris.unitn.it (403 on robots; holds Cano-Paoli), mediatum.ub.tum.de (bot wall), Plymouth research portal (403), Westminster repository (robots bars Claude): left alone.
