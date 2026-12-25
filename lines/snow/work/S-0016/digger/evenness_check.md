# S-0016 digger: which pairs does the 10 percent check compare?

2026-12-25. 14 searches and page reads. R_ij,kl: current i to j, voltage on k, l (sources differ in sign order).

## ASTM F76 (the standard itself: NOT read)

Second-hand: [JSSS 10, 71 (2021)](https://jsss.copernicus.org/articles/10/71/2021/), Eqs. 3 and 4, "per ASTM F76-08" (parts, through a page reader that warned the equations came out unclean).
- rho_A uses U21,34, U12,34, U32,41, U23,41. rho_B uses U43,12, U34,12, U14,23, U41,23.
- So rho_B is rho_A's contacts with current and voltage swapped: **RECIPROCAL PAIR**.
- What F76 says above 10 percent: **not found**. The JSSS page gives no limit for resistivity; its 10 percent is for the two Hall coefficients.

One listing says F76-08(2016)e1 was withdrawn in 2023 (search summary). Store preview address returned 404.

## Instructions

**Lake Shore 7500/9500 manual**, App. A.3.3, pp. A-6, A-7 ([copy](https://sites.science.oregonstate.edu/~tatej/TateLabWiki/lib/exe/fetch.php?media=hall%3Amanual_app_a_hallmeasurementsystem.pdf); parts, text extracted here). **RECIPROCAL PAIR.**
- rho_A: V12,43 and V23,14. rho_B: V34,21 and V41,23.
- The last is probably a slip for 41,32 (sign only; same contacts). My reading.
- A-7: "The two resistivities ρ A and ρ B should agree to within ±10%."
- Else the sample is "too inhomogeneous, or anisotropic, or has some other problem."
- Same words for the two Hall values (31,42 against 42,13; also swapped) and for Hall bars. The bars are another geometry; the claim does not cover them.

**NIST** [Hall page](https://www.nist.gov/engineering-physics-division/hall-effect-measurements-resistivity), resistivity part (parts, through a page reader). **RECIPROCAL PAIR.**
- Its R_A and R_B are the perpendicular ones, and no limit between them was returned.
- The compared sums are swaps: R21,34 + R12,43 = R43,12 + R34,21, and likewise for B. Also single current reversals.
- Limit 5 percent, not 10: "within 5 % (preferably 3 %), investigate the" (sources of error).
- It says data must be checked "for ohmic contact quality, and for sample uniformity."

**Keithley**, "Hall Effect Measurements Essential for Characterizing High Carrier Mobility", Nov. 2011, Fig. 5 ([copy](https://xdevs.com/doc/Keithley/Appnotes/3154_HallEffectArticle.pdf); page 2 read, rest searched as text). **No comparison seen.** It averages eight readings into R_A, R_B (perpendicular) and solves for one sheet resistance. No agreement limit found. The Model 4200 note was not read (the choice file says Tektronix refused; not retried elsewhere).

**Schroder, IEC, DIN 50431: not reached.** One search returned none of them.

## Is the objection in print?

Not found as a criticism of the check. Searched: "reciprocity theorem van der Pauw rho_A rho_B agreement cannot detect inhomogeneity criterion criticism uniformity", and two related searches.

Close, **search summary only**: a Hall study reports carrier concentrations from both diagonals identical, so reciprocity "holds true also for inhomogeneous material". The summary did not say which link; I guess [Bierwagen et al., "Causes of incorrect carrier-type identification..."](https://www.researchgate.net/publication/234896812_Causes_of_incorrect_carrier-type_identification_in_Van_der_Pauw-Hall_measurements), APL 2008 (from memory). **Read this before claiming anything**: it may cover the Hall half of the claim.

## Who uses the agreement as evidence

- [arXiv cond-mat/0502182](https://arxiv.org/pdf/cond-mat/0502182) (search summary) states the rule: otherwise "the sample is not sufficiently uniform to accurately determine its resistivity." Not seen to apply it to a sample.
- JSSS 2021 (parts): with Hall values within 10 percent, "a homogeneous sample can be assumed". I did not confirm the result for their sample.
- **No paper read that uses rho_A/rho_B agreement as proof for its own sample.** Two searches.

## Could not check

F76 text and its wording above 10 percent; Schroder; IEC; DIN; Keithley 4200 note; the Hall study above. A Czech copy of the Lake Shore manual refused the connection; the Oregon copy was used.
