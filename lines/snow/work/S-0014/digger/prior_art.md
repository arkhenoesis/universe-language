# S-0014: prior work (digger, 25 December 2026)

Read marks: [full], [parts], [abstract], [summary] (search snippet or second-hand). No list opened.

## 1. Has it been tested? PARTLY DONE

The planned test (mothers of M 3.5–5 only, outside California) was **not found with these searches**.

**Outside California: yes, for correlation in general**
- Japan, JMA list: Zhuang and others 2004 say child magnitude depends on the direct parent [abstract: no numbers].
- World, CMT list: Nichols and Schoenberg 2014 report dependence [summary].
- Italy: Spassiani and Sebastiani 2016 report it (Italian lists 2005–2012, Mc 1.5–2.5) [parts]. Petrillo and Zhuang 2023 reject it (below).
- Italy, California, Japan: Stallone and Marzocchi (printed 2018/2019) say no [summary, from a meta-analysis].

I found no fit of the **two-slope (kinked) law** itself outside California.

**Small mothers: yes, in California**
Sornette and Petrillo, arXiv 2611.41350, 30 Nov 2026 [parts]. Southern California, relocated, ML ≥ 1.5, candidate mothers ≥ 1.5 (so mostly small). Fit before 2019. Gain of the kinked law over a smooth mother-dependent law: 24.8 nats on 9,568 quakes (2019–2022; standard error 10.5); 8.8 ± 4.6 on 5,986 (2023–2025); 22.8 ± 7.7 on 15,841 (2008–2015). Moving the kink by 0.25 loses 14–16 nats.

**Machine-made lists: partly**
- Petrillo and Zhuang 2023: Amatrice–Norcia, Italy, 2016, one year, 885,616 quakes. Used only M > 3. 706,266 weighted combinations (not real pairs). No correlation; no slope or uncertainty given. Below 3 it appears.
- Zhan and others 2026: several California lists; no significant dependence. Submitted manuscript; not found [summary, via the review].

## 2. The four works

**Nandan, Ouillon, Sornette 2019** (arXiv 1901.03901) [parts]. ComCat California, 1981–May 2017, M ≥ 3, 24,972 quakes. Mothers: ETAS probabilities, fitted together with the law. Slopes 1.6 below and 3.1 above (β 2.35, δ 0.74; no uncertainty seen; its second table shows δ 0.35). Simulated short-term incompleteness and long faults did not reproduce the effect. The 2022 work (1975–2020, about 1.2 million listed M ≥ 1, fit M ≥ 3) keeps the kink and forecasts better.

**Taroni 2024** [abstract]. Southern California, incompleteness removed. Tests **successive** magnitudes, not mother and child. Answer: no. The review says it does not refute the parent–child law.

**Zhan 2026**: neural probability model; no dependence (above).

**Berman and others 2026** (Sci. Rep. 16, 21076; read as arXiv 2408.02129) [parts]. Neural net predicts each magnitude from the past. Southern California 1981–2019 (mc 2.4), New Zealand 1989–2022 (mc 2.5), Japan 1965–2017 (mc 1.6). Gain about 0.07 bit per quake. No mothers chosen, so not a mother–child test.

Also: Lippiello and others 2024 (California relocated) find correlated successive positive differences [parts]. Mikami and Hatano, Dec 2026, find successive-magnitude clustering [parts].

## 3. Choosing the mother

- Nandan: ETAS probability for every earlier quake.
- Petrillo and Zhuang: ETAS stochastic declustering; weighted.
- Sornette and Petrillo: space–time ETAS weights, child's magnitude not used. They say this does not identify single pairs.
- Nearest neighbour (Zaliapin and Ben-Zion) picks one parent.

**How often is it wrong?** I found no printed rate for the wrong mother. Zaliapin and Ben-Zion 2020 [parts] report about 87% of triggered quakes correctly called *triggered* in a simulation. That is not the right-parent rate.

## 4. The missing test (review, arXiv 2607.26918, Section 6) [parts]

Compare methods on the same lists. Treat short-term and ordinary incompleteness and doubt about parentage the same way. Run forward forecasts to see if past magnitudes add anything beyond Gutenberg–Richter and standard ETAS. It also asks for a parent–child likelihood with conservative incompleteness cuts, and for a check whether Taroni's method can detect the kink in simulated lists. The two authors disagree whether Nandan's treatment was strict enough.

## 5. Lists (description pages only)

| List | Complete from | Magnitudes, changes | Terms | Numbers |
|---|---|---|---|---|
| GeoNet NZ | not on pages opened; Berman uses mc 2.5 | ML (Richter form, 1987 station formula); change dates **not found** | CC BY 3.0 NZ | "about 20,000" a year. Last 365 days: <2: 11,176; 2–3: 8,215; 3–4: 1,931; 4–5: 587; 5–6: 80; ≥6: 2 |
| ComCat (Alaska, California) | not stated | Ml, Md, mb, Ms, Mwr, Mww and others; Mwr is authoritative below 5; change history not found | USGS-made data public domain; other networks not checked | none seen |
| Alaska centre | not found (catalogue page gave 404) | – | – | – |
| Hauksson relocated, S. California, 1981–2025 | not on page; papers use 2.4–2.6 | ML used by users | citation asked | not on page |
| QTM, S. California, 2008–2017, template-matched | not stated | type not stated | citation asked | 1.81 million; 0.9 million strict |

From memory, unchecked: GeoNet changed its processing system around 2012. Check it.

## Against the planned study
1. The kink has a recent out-of-sample test with small mothers (not regional replication).
2. Power. In that paper the signal is tiny (0.0026 nats per quake). With scored quakes M ≥ 2.5 (1,110) or ≥ 3 (386) it cannot tell the laws apart. A list complete only from about 2.5 may decide nothing.
3. The same gain leans on two swarms (60%) and on the first hour after M ≥ 4 (40%).
4. Older work already saw dependence in Japan and worldwide, so novelty is only the kink, the region and the small-mother limit.
