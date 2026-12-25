# Cassini 2002 and photon-only extra terms: what is in print

14 searches or reads, 25 Dec 2026. No data tables opened.

## Sources and how far read

- [B] Bertotti, Iess, Tortora, Nature 425, 374 (2003): read in full (text; no figure graphics, no Supplement). Copy at lorentz.leidenuniv.nl.
- [A] Anderson, Lau, arXiv gr-qc/0308010v1: parts (method, fit, errors).
- [J] Jaekel, Reynaud, arXiv 0806.2603: parts (searched text).
- [R] arXiv 1105.6269: parts, through a page summariser.
- [T] arXiv 1908.00973 (VLBI near the Sun): parts.
- [T2] Titov, arXiv 1702.06647: search summary.
- [S] arXiv 2305.06752 (scalar-tensor, Yukawa): search summary.

## 1. Facts

| Item | Value | Where |
|---|---|---|
| Smallest impact parameter | 1.6 Sun radii, no occultation | B, Fig. 1 caption, p.374 |
| Conjunction | 21 June 2002 | same |
| Span | 6 June to 7 July: about -15 to +16 days (my subtraction) | B, p.374 |
| Passes | B: 18, about 8 h each. A: 17, over 27 days | B, Fig. 2 caption; A, around eq. 6 |
| Gaps | no data for 3 days just before conjunction (transmitter failure); data near closest approach noisy. A dropped one pass nearest conjunction after it | B, Fig. 2 caption; A |
| Distance | 8.43 AU from Earth | B, Fig. 1 caption |
| Change of b | not stated as a number. B: db/dt is not very different from Earth's 30 km/s. That is about 3.7 Sun radii a day (my figure) | B, below eq. 2 |
| Signal | peak frequency shift 6e-10 | B, p.374 |
| Noise | rms 1.2e-4 Hz at 8.4 GHz = 2.2e-6 m/s one-way, 300 s points, 1,094 points | B, Fig. 3 caption |

By my figure, the 3-day hole spans roughly b = 11 to near 1.6 radii on the way in. Check against Fig. 2.

**Fit (B, Method, p.376).** Up to 12 solved parameters: 6 for the starting position and velocity; 3 for the generator (RTG) thrust; 2 reflectivities of the big antenna (sunlight push); gamma. The main fit has 9: the three poorly known ones are taken from a fit to the 2002-03 opposition data. Station position, polar motion, dry troposphere and Earth tides are "consider" parameters.

| Fit | gamma - 1, in 1e-5 |
|---|---|
| main, 9 parameters | 2.1 ± 2.3 |
| all 12 | 1.35 ± 2.47 |
| state, gamma, one radial push | 0.21 ± 2.43 |
| A, other software, closed-loop data, 8 parameters | -4.8 ± 5.7 |

**Correlation.** I saw no coefficient in B or A. A says the "correlation of γ with the spacecraft trajectory is negligible" for Doppler. B fitted before and after conjunction apart as a trial, but prints no numbers.

A: ranging alone gives only gamma = 1 ± 0.03; one Doppler point fixes gamma to about 50e-5 near conjunction and 350e-5 far from it.

## 2. Has anybody used the change with impact parameter as a limit?

**Proposed: yes.** J (near eqs. 28-30) lets the anomaly in gamma depend on the impact parameter and says: "This aim might be attainable through a reanalysis of existing data". They name Cassini there, and GAIA for later. R also treats gamma as depending on distance, and fits nothing.

**Carried out with Cassini: not found.**

**VLBI against elongation: partly.** T reports that earlier authors (Shapiro et al. 2004; Lambert and Le Poncin-Lafitte 2009) saw the gamma estimates degrade with elongation, and treats it as a systematic effect. T2 reports no dependence of gamma on elongation in 58 sessions. Consistency checks, with no Yukawa or photon-only limit seen. The earlier two were not opened.

**Yukawa with Cassini: only for other couplings.** S has a distance-dependent gamma from a scalar that also acts on matter, and uses Cassini as one value at one distance (0.00744 AU, which is 1.6 radii). A Yukawa term acting on light only: not found.

## 3. Two opposite terms that cancel at one impact parameter

**Not found**, neither "can" nor "cannot".

## Searched and not found, or not checked

- Searched: Yukawa or gamma(r) with light; a Cassini refit; VLBI against elongation; photon-only scalar; cancelling Yukawa terms; Gaia.
- Not opened: Will's Living Review, theses, Iess et al. 2003 proceedings, Kopeikin's papers, B's Supplement, papers citing J. A later reanalysis could be in any of these.
