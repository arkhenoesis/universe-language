# S-0013: has this been done before?

## Answer: partly done

- Done: judging eclipse cooling against a "no eclipse" curve or a reference day. Also linking air temperature to sunlight, with a sensitivity per W/m².
- Not found with these searches: a rule learned on ordinary cloudy days, then used to forecast an eclipse. Nor rule (a) against (b).

Limits: 12 searches, "Not found" does not mean it does not exist.

## Nearest works

1. Aplin and Harrison 2003, "Meteorological effects of the eclipse of 11 August 1999 in cloudy and clear conditions", Proc. R. Soc. A. https://doi.org/10.1098/rspa.2002.1042. Cloudy against clear. Read: reference entry only. **Read this first.**
2. Peñaloza-Murillo and Pasachoff, air temperature against sunlight "calibration curve" (Phillips's method). Cloudy case: Peñaloza-Murillo, Roman, Pasachoff 2020, https://arxiv.org/abs/1905.03613. Read: abstract and summaries. Not confirmed which days train the curve.
3. Kameda et al. 2009, JGR 114 D18, eclipse of 2003 in Antarctica. A review gives its sensitivity: 0.017 °C per W/m². Read: the review's passage only (Aplin, Scott, Gray, https://arxiv.org/pdf/1603.02987).
4. Good 2016, "Satellite observations of surface temperature during the March 2015 total solar eclipse", https://pmc.ncbi.nlm.nih.gov/articles/PMC5004049/. Ground cooling against an estimated no-eclipse curve. Clear pixels only. Read: page, through a summarising tool.
5. Garreaud et al., "Cooling the Coldest Continent", https://par.nsf.gov/servlets/purl/10507334. Simple energy balance and weather model, with and without eclipse. Read: abstract and a few lines.
6. Trees et al. 2024, "Clouds dissipate quickly during solar eclipses as the land surface cools", https://arxiv.org/abs/2402.08510. Eclipse changes the clouds. Read: abstract.
7. Wang, Dai et al., "Characterizing the impacts of 2024 total solar eclipse using New York State Mesonet data", GRL, https://par.nsf.gov/servlets/purl/10610637 (DOI 10.1029/2024GL112684). Surface flux observations. Read: title page only.
8. Basha, Ratnam, Jiang, Pangaluru 2025, Atmosphere 16, 872, https://www.mdpi.com/2073-4433/16/7/872. SURFRAD, 8 April 2024 against neighbour days and month mean. No forecast rule. Read: summary.

Also for 2024, reference-day comparison: Das et al. 2026, https://www.frontiersin.org/journals/environmental-science/articles/10.3389/fenvs.2026.1751718/xml. Read: summary (a number was seen, not noted). No 2023 study found.

## What a specialist would probably expect

**(b) is better.** My own reasoning; no source found states it.

- The ground gets absorbed sunlight plus longwave from the sky. Per absorbed watt, both enter the same balance.
- Clouds take sunlight but usually add longwave. An eclipse adds none.
- So rule (a), learned on clouds, hides this pay-back in its slope. It should forecast **too little** cooling.
- Short clouds and a long eclipse differ. A rule needs a memory (thermal inertia). Lags are reported (Aplin, Scott, Gray).

Not so simple: one reanalysis study of aerosols reports a stronger response to longwave than to shortwave (Chakraborty et al. 2019, https://doi.org/10.1029/2019GL083812; search summary only). One search summary also says longwave differed little between cloudy and clear days; its source is unclear. A possible source (Dai et al. 1999) refused access.

## Data

**SURFRAD** (NOAA). Read: full file description, https://gml.noaa.gov/aftp/g-rad/surfrad/bon/README_SURFRAD.pdf
- Seven stations listed.
- Sunlight down and up, direct, diffuse; longwave down and up; UVB, PAR; air temperature at 10 m, humidity, wind, pressure. Quality flags.
- 1-minute means since 2009 (3-minute before). UTC.
- Text files, one per station per day, `stayyjjj.dat`. NetCDF at NCEI.
- A year of one station: about 120 MB as text. My estimate.
- No ground temperature column. It must be worked out from upward longwave.
- Terms: CC0 1.0. Cite Augustine et al. 2000, BAMS 81, 2341; and Augustine et al. 2005, J. Atmos. Oceanic Technol. 22, 1460. Dataset DOI 10.25921/rjq4-cq67. Data are called provisional.

**NEON:** 1 and 30 minute shortwave and longwave, and infrared surface temperature (search summary); CC BY 4.0, cite the product and its DOI (policy pages, summaries), https://www.neonscience.org/usage-policies

## Against doing the study

- The result is likely textbook physics.
- Upward longwave is the ground temperature itself. It must not be an input.
- Measured downward longwave on eclipse day already reacts to the cooling. This favours (b) unfairly.
- Only two planned events. Clouds or wind changes on the day can blur them.

## Blind test

No 2023 or 2024 values are written here. Works 7, 8 and Frontiers hold such results. Keep them closed until the forecasts are fixed.
