# The gap in a field of one direction: what is in print

25 December 2026, digger, 14 searches and page reads. On form 2 of [the gate](../orchestrator/gate_1.md).

## Short answer

**The main idea is in print, since 2015.** W. Zhou, H. M. Yoo, S. Prabhu-Gaunkar, L. Tiemann, C. Reichl, W. Wegscheider, M. Grayson, "Analyzing Longitudinal Magnetoresistance Asymmetry to Quantify Doping Gradients: Generalization of the van der Pauw Method", Phys. Rev. Lett. 115, 186804. [Accepted manuscript](https://link.aps.org/accepted/10.1103/PhysRevLett.115.186804). **Read: full text** (not the figures)

| Our sentence | The paper | Place |
| --- | --- | --- |
| four contacts on the rim, one resistance at +B and -B | R43,12 and R32,41, square samples; contacts at corners, or at the middle of the sides | p. 1 to 2; p. 4 with Fig. 3 |
| an even sheet gives equal values | "one would expect a perfectly homogeneous sample" to show the same | p. 2, left column |
| a difference shows uneven carrier density | used to **measure** the density gradient, size and angle | abstract, Eqs. (8), (9), (13), (14) |
| it is a test of homogeneity | "a quick and simple evaluation of density gradients"; "quantify uniformity" | end, before the acknowledgment |
| the same by swapping current and voltage contacts | not said in the text; it cites Onsager, Casimir and Sample et al. 1987 (ref. [4]) | p. 1 |
| "without holes" | not discussed | |

## Size and bound

- **Size is given.** Eq. (8): ln[Rxx(+B) / Rxx(-B)] = -W * eta_x * mu * B, with eta = (grad n)/n, W the sample side, mu the mobility. The second pair of contacts gives eta_y the same way.
- My arithmetic: the gap is about (density change across the sample) times (mu B). So 5 to 10 percent unevenness at mu B = 1 gives about 5 to 10 percent.
- Conditions: linear gradient, to first order; Drude regime (no quantum oscillations); a middle window of B (Eq. (10) and Fig. 2). Mobility may follow the density as a power law.
- Measured: gradients of -10 and 22 percent per cm on a 4 mm square (p. 4), about 4 and 9 percent across it. Angle 114 degrees against 117 from a density map (p. 3).
- **Not found in this paper:** a noise floor, a smallest detectable gradient, a bound for any other shape of unevenness, or contacts that are not points. No word on contact misalignment.

## Other works

- Zhou's thesis (2016, "Beyond van der Pauw") and US patent 10215796, on the same method. **Search summaries.**
- Quantum Hall: Pan et al., Phys. Rev. Lett. 95, 066808 (2005); Ilan, Cooper, Stern, Phys. Rev. B 73, 235333 (2006). Density gradient gives different Rxx at the two field signs. Known **through Zhou's introduction and search summaries**.
- Hall bars: [cond-mat/0306063](https://arxiv.org/html/cond-mat/0306063), the two Rxx swap on field reversal, put down to a small density gradient. **Search summary.**
- Bierwagen, Ive, Van de Walle, Speck, Appl. Phys. Lett. 93, 242108 (2008). **Search summary of the abstract:** uneven density can give a wrong carrier type; contacts at the corners avoid it. I did **not** confirm that it says anything about reciprocity. One possible copy (core.ac.uk) answered 403; I left it.
- Films with uneven thickness: Phys. Rev. B 104, 125429 (2021), odd-in-field longitudinal signal, other device shape, cause given as eddy current. **Search summary.** So the cause may differ by material.

## Data

- **None found** that keeps all readings for both field signs with a density map or graded film.
- [4TU M4PP data](https://data.4tu.nl/datasets/b957381c-cbaf-4c49-ab35-f55d13b388ad): micro four-point probe, 2D material; no fit seen. **Search summary.**
- The Zhou paper names no data supplement. Its wafer (density map, seven or more squares) would fit; the authors would have to be asked.

## Not checked

- The thesis, the patent, Bierwagen's text, Sample et al. 1987.
- Work citing Zhou 2015 (no citation list opened).
- Thin magnetic films with domain walls; metrology standards.
- The repositories' own search pages.

## What this means for form 2

The difference as a sign of a density gradient is not ours to offer. Not found: which uneven sheets still read **zero**, limits from noise and wide contacts, the wording with swapped contacts.
