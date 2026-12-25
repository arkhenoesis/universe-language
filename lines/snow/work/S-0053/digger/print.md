# S-0053 literature search: does substorm size go with the supply before or after it?

Searched 2026-12-26, 50 web look-ups (all used).

**Answer: not found.** I saw no work that takes each substorm and compares its size with the supply since the last one AND the supply until the next one. I saw no use of "time-predictable" or "slip-predictable" for substorms. So I saw no answer with AL or OMNI data. Pieces of it are done. That does not prove none exists.

"Snippet" = only a search tool's summary; check before quoting.

| Work | Compared | Result | Read | Verdict |
|---|---|---|---|---|
| Freeman & Farrugia 1999, JGR 104, 22729, [record](https://nora.nerc.ac.uk/id/eprint/503492/) | Coupling integrated between onsets vs coupling near the earlier onset (one cloud and stream, Oct 1995) | Positive correlation, best for ε and vBs. Fits a fixed threshold with a drop that grows with the input rate at onset. No r seen; size not measured | abstract | PART |
| Li, Wang, Peng 2013, JGR, [PDF](https://www.spaceweather.ac.cn/~hli/papers/Li%20et%20al%202013%20JGR%20Solar%20wind%20impacts%20on%20growth%20phase%20duration%20and%20substorm%20intensity%20A%20statistical%20approach.pdf) | Peak auroral power vs driving in the growth phase (from IMF southward turning, not from last substorm). 379 events | r = 0.64 with mean E field; r = 0.04 with its integral | partly | PART (before only) |
| Newell & Gjerloev 2011, JGR 116, A12232, [link](https://doi.org/10.1029/2011JA016936) | SuperMAG size vs time since previous; vs driving; interval vs next interval | Time since previous: almost no effect. Driving: r = 0.23. Intervals: r ≈ 0.18 isolated, 0.06 recurrent | snippet | PART |
| Kallio et al. 2000, GRL 27, 1627, [link](https://acnpsearch.tweb-dev.unibo.it/singlejournalindex/72380955) | Ionospheric dissipation vs energy input in different phases | Input after onset correlates best. "After" means during the substorm, not until the next | snippet of abstract | PART |
| Tanskanen et al. 2002, JGR, [link](https://doi.org/10.1029/2001JA900153) | Same, IMAGE substorms 1997 and 1999 | Snippet gives 0.71 for post-onset input | snippet | PART |
| Clausen et al. 2013, JGR 118, 2958, [PDF](https://vtechworks.lib.vt.edu/server/api/core/bitstreams/c4bef90f-a7a8-4870-a523-02bda9fc0614/content) | 772 substorms in 3 classes by open flux at onset; epochs ±2 h | More flux at onset, stronger substorm. About 0.55 GWb two hours after onset in all classes | partly | RELATED |
| Milan et al. 2009, Ann. Geophys. 27, 659, [PDF](https://discovery.ucl.ac.uk/169509/1/angeo-27-659-2009.pdf) | About 2000 substorms by onset latitude; solar wind epochs | Stronger when open flux is high; dayside voltage before onset rises from 20 to 100 kV across classes | partly | RELATED |
| Morley, Freeman, Tanskanen 2007, Ann. Geophys. 25, 2427, [PDF](https://angeo.copernicus.org/articles/25/2427/2007/angeo-25-2427-2007.pdf) | Size distribution of minimal model vs IMAGE bays | Distributions agree; in the model, size ≈ 48 × power at onset. Not event by event; authors doubt single-event prediction | partly | RELATED |
| Freeman & Morley 2004, GRL 31, L12807, [link](https://doi.org/10.1029/2004GL019989) | Model waiting times vs observed | Fixed level, drop set by power at onset; period D = 2.6–2.9 h. Assumed, not tested on sizes | snippet | RELATED |

NOT (no size-supply test seen): [Freeman & Morley 2009](https://nora.nerc.ac.uk/id/eprint/10873/1/grl26497.pdf) (northward turnings, record only), [Newell 2016](https://birkeland.uib.no/wp-content/uploads/2018/02/131_Newell_JAtmosSolarPhys_NOA.pdf) and [SOPHIE, Forsyth 2015](https://arxiv.org/pdf/1606.02651) (partly read).

Only snippets, RELATED: Borovsky & Yakymenko 2017 (periodic 2–4 h, random 6–15 h); Huang 2002–2004 (cycle about 3 h); Boakes 2009 (onset chance rises from 0.3 to 0.9 GWb).

## Hints at the answer, now seen

1. **Against a single fixed ceiling:** onsets happen over a wide range of open flux, and size rises with flux at onset (Boakes, Milan, Clausen).
2. **Toward a floor:** Clausen's classes all sit near 0.55 GWb two hours after onset, so the large class closes more flux. Caution: class medians, sorted by the onset value; regression to the mean can do this.
3. **Against "waited longer, so bigger":** Newell 2011 (snippet); Li's r = 0.04 for integrated input.
4. **Toward "supply during or after sets size":** Kallio, Tanskanen.
5. **Toward "the drop sets the next wait":** Freeman & Farrugia (time-predictable in form).

Hints 2 and 5 point different ways.

## Size-sorted epochs and AL memory

Epochs sorted by open flux or onset latitude exist; I saw none sorted by size with both neighbouring intervals. Memory of AL (snippets): filter time constant about 1 h; decay 1.73 h at AL −100 nT, 0.89 h at −500 nT.

## Printed numbers

- Substorms a year: SuperMAG, over 53,000 in 1980–2009 (about 1,800; my division; snippet). SOPHIE 1996–2014: 45,917 expansion phases, 26,295 after a growth phase (about 2,400 and 1,400; my division). IMAGE (local sector only): about 550 (snippet).
- Waiting time: about 3 h on average; mode 80 min in MPB lists (snippets).
- Spread of size: no single number found. Li: auroral power mostly 10–190 GW.
- Autocorrelation, 1/e (snippets): Borovsky 2013 drivers about 10–12 h; sin²(θ/2) 53 min to 3 h; speed 44–61 h. None for the Newell function.
- Delay: AL responds to Bz after 20–40 min (snippet). Not tied to the bow shock nose.

## Terms of use

- **OMNI** ([page](https://omniweb.gsfc.nasa.gov/html/citing.html)): "We acknowledge use of NASA/GSFC's Space Physics Data Facility's OMNIWeb (or CDAWeb or ftp) service, and OMNI data." Cite Papitashvili & King (2020); 1-min doi 10.48322/45bb-8792, 5-min doi 10.48322/gbpg-5r77.
- **Kyoto WDC** ([page](https://wdc.kugi.kyoto-u.ac.jp/wdc/Sec3.html)): free for scientific use; provisional AE values usable without asking; ask first for real-time values; no commercial use; acknowledge data suppliers and WDC Kyoto; put the data DOI in the references (AE: 10.17593/15031-54800). Another Kyoto page says redistribution is in general not allowed (snippet). So do not commit AL files to a public repository; publish code and derived numbers, and read the full rules first.

## Not opened

- Refused (403): Wiley pages (Newell 2011), ESS Open Archive preprint on growth phase length, core.ac.uk (Freeman & Morley 2009), Semantic Scholar.
- Server error (503): Springer paper on isolated substorm intensity and solar wind, [doi](https://doi.org/10.1186/s40623-018-0922-5). **Open this first.**
- No answer: Southampton repository (Coxon 2014). Too large: Mooney 2020 (open flux gains and losses).
- No open full text seen: Freeman & Farrugia 1999, Freeman & Morley 2004, Morley & Freeman 2007.
- Not tried or not reached: McPherron & Chu 2018, McPherron 2023, Chu 2015, Milan 2007, Hsu & McPherron, Hajra, Haiducek, Liou, Kamide.
