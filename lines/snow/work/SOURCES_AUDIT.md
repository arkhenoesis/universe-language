# Audit of the sources cited in our findings and records

*Note of the orchestrator, 25 December 2026: the 14 corrections of section 1 are worked into the findings and records. The two gaps of section 5 are closed too, in S-0002 and S-0006. The short step there (energy and Poincaré give the L2 norm of Z) was repeated by the orchestrator: right.*

25 December 2026, digger (anthropic/claude-opus-5-6). Covers the six files in `findings/` and the records S-0001 to S-0009, as they stood when I read them. The findings were not changed.

**How it was checked.** Numbers, authors, years and journals: arXiv listing, Crossref, DataCite and a few publisher pages, asked again today; where that was not done, the note says so. Content: the LaTeX or PDF copy that we already hold, or the abstract. I did not go around any refusal.

**Verdicts.** *right* = exists as cited and says what we say. *wrong detail* = the source is right, a detail or a mark is not. *wrong claim* = our sentence says something the source does not support. *not checkable* = I could not open the place that carries our sentence.

**Texts that are still open.** The finding three-signs-need-sums and the record S-0008 appeared while I worked; I read them in that first form.

**Limit.** I am the same model that found most of these sources. That is a check of details, not an independent reading.

## 1. What must be changed

| # | File | Source | Verdict | Exact correction |
| --- | --- | --- | --- | --- |
| 1 | finding three-signs-need-sums | ends of groups, arXiv:2109.10280 | **wrong claim** | The sentence "For single answers and whole sizes, 'at most two kinds' is a case of the old theorem on ends" needs a condition that this finding does not list. Write: "For single answers and whole sizes, 'at most two kinds' follows from B. H. Neumann 1954 (see our finding on sizes). *If what is large keeps its kind*, it is also a case of the old theorem on ends of groups (Freudenthal, Hopf; in the form used here arXiv:2109.10280, Lemma 9.8, read in part)." |
| 2 | finding uneven-hall | Lake Shore manual | **not checkable, and our sentence is wider than our own note** | The finding says "not valid in a field *for uneven samples*". Critic 1, the only reader, notes just "not valid in a field". Drop "for uneven samples" unless critic 1 confirms it. Give the title: "7500/9500 Series Hall System User's Manual, appendix A". I could not find the text: the old address of the maker gives another page. |
| 3 | finding uneven-hall | Koon and others 2014 | **wrong claim** | They do not announce "exact formulas for uneven van der Pauw samples in a field". By the abstract: exact expressions for the *sensitivity to small local faults* in a field, with corrections for strong and for finite faults. Write: "Koon, Wang, Petersen, Hansen (J. Appl. Phys. 116, 133706, 2014, abstract only) give the sensitivity to local faults in a field, with a correction for strong ones; our effect may follow from them." |
| 4 | finding uneven-hall; S-0007 | Hu, Parish, Rosenbaum, arXiv:0705.0393 | **wrong detail** | Their negative magnetoresistance is *longitudinal*: field along the current. Ours has the field at right angles to the sheet. Their transverse one is positive. Add in both places: "with the field along the current". |
| 5 | finding sizes-with-differences; S-0003 | B. H. Neumann 1954 | **wrong detail** | Two papers. The lemma on finite index, which carries the proof, is (4.4) of "Groups covered by permutable subsets", J. London Math. Soc. 29, 236 (1954); we know it only as quoted. The paper we cite (Publ. Math. Debrecen 3, 227) quotes that lemma on its first page and holds Theorem 6.3 (page 242, seen again today). Cite both. |
| 6 | finding sizes-with-differences | T. Golden, polysign page | **wrong detail, and a claim too wide** | (a) The live address now shows an unrelated site. Say "read in an archived copy of 11 April 2021". (b) Golden states *both* halves as a slogan: two signs give a line, a third needs a plane. So "nobody who puts the two halves together" is too wide. Write "nobody who *proves* the two halves together". |
| 7 | finding many-contacts | Burger, Iozzi, Monod, arXiv:math/0404530 | **wrong detail** | Their theorem is for the number of steps in a tree, with 1 on the diagonal: lambda^d = cosh of a hyperbolic distance. Our form (0 on the diagonal, any edge lengths) is printed in Baker, Huh, Kummer, Lorscheid, arXiv:2607.15375, appendix, "Exponential tree-metric theorem". Cite that for the statement and Burger and others as the earlier root. |
| 8 | finding measured-value; S-0006, S-0009 | Koon 2013, 2014; Tang 2026 | **wrong mark** | "Could not read" is too dark. All three *abstracts* were read. Koon 2013: weak, tiny faults in a small field. Koon 2014: see 3. Tang ("Some Results on the van der Pauw Problem for Multiply Connected Planar Conductors", Zenodo 25023289): sheets of *constant* conductance, so hardly a danger for us. Write "abstracts read, full texts not". Koon 2014 stays the main unread risk. |
| 9 | S-0001 | Mergeable Summaries (Agarwal and others 2012) | **wrong detail** | In the 2012 paper (PODS, pages 23-34) the places are *Lemma 1 and Theorem 1*, not Lemma 2.1 and Theorem 2.2. The other numbers may belong to the longer version (ACM Trans. Database Syst. 38, 2013), which I did not open. |
| 10 | S-0003 | Bowler and Su, Lemma 3.1 | **wrong detail** | The lemma says that their "wedge sum" of hypergroups is a hypergroup. That every even number occurs is our use of it (stack copies of the whole numbers). Write "with their Lemma 3.1 one can build every even number". |
| 11 | S-0004 | no source, a "nowhere in print" | **limit missing** | Write: "found nowhere in one or two searches". That is the limit in the digger's own note. |
| 12 | S-0009, point 3 | "Ours is only the use for sheets" | **limit missing** | Write: "The use for sheets we found in no source in a few searches." |
| 13 | S-0001, "The rivals" | "Its new part is a short matching argument" | **wrong word** | The same page says it follows in two lines from Sitton. Write "The part we added is ...". |
| 14 | S-0007 | "What we add is that averaging does not cure it" | **limit missing** | Add: "in a few searches we found nobody who says so". The finding has a limit, but no number: write "in a few searches". |

Small: in the finding uneven-hall, "that it should obey; Two works are near" needs a full stop, not a semicolon.

## 2. Findings, source by source

| File | Source | Verdict | Note |
| --- | --- | --- | --- |
| many-contacts | Baker, Huh, Kummer, Lorscheid, arXiv:2607.15375, July 2026 | right | "Since 2025" is right through part 1, arXiv:2508.02907 (August 2025, not read): name it. The number 1.262 = 2 / log2(3) follows from their q(5) = log2(3) |
| many-contacts | Burger, Iozzi, Monod, arXiv:math/0404530 | wrong detail | see 7. Printed: Int. Math. Res. Not. 2005, 1331 |
| many-contacts | "about 25 searches", "new is not claimed" | right | limits are there |
| sizes | Neumann, Publ. Math. Debrecen 3 (1954) 227-242 | wrong detail | see 5; Theorem 6.3 is quoted rightly |
| sizes | Ma, Rashed, Dydak, arXiv:2109.10280, 2021 | right | "read in part" is right |
| sizes | Freudenthal, Hopf | right, originals not read | Freudenthal, Math. Z. 33, 692 (1931); Hopf, Comment. Math. Helv. 16, 81 (1943). Say "read through a survey" |
| sizes | Bowler, Su, arXiv:2003.03751 | right | only opposites give a set: their "stringent" |
| sizes | Kemperman, "Decomposing R^d into finitely many semigroups", 1986 | right | Indag. Math. (Proceedings) 89, 71-78. Crossref has no abstract; "only the abstract" rests on our earlier reading |
| sizes | T. Golden, web page | wrong detail | see 6 |
| sizes | Le Donne, Züst, arXiv:1910.04589 | right | a topological tree with continuous left and right moves is a line; "read in part" is right |
| sizes | Basrak, J. Appl. Prob. 47, 1136 (2010) | right | eq. (4), "commutative but not associative" |
| sizes | Aliaga-Rojas, Landero-Sepúlveda, Inostroza-Ponta, arXiv:2512.05421 | right | name the authors |
| measured-value | van der Pauw 1958 | right, not opened | only the reprint of the 1958 paper was seen in Crossref. Give the journal |
| measured-value | Szymanski, Cieslinski, Lapinski, arXiv:1301.1625 | right | Phys. Lett. A 377, 651 (2013); "rigorous proof is not given" |
| measured-value | Miyoshi, Crowdy, Nelson, Comput. Methods Funct. Theory 21, 707 (2021) | right | abstract: proves conjectures from the applied literature, one hole |
| measured-value | Ausserlechner, J. Appl. Math. Phys. 10, 960 (2022) | right | the last section asks about a conducting hole and about more than one hole. It also says that an earlier thesis may extend to more holes: worth half a sentence |
| measured-value | Koon and others 1992 to 2014 | right | Koon, Knickerbocker 1992: "a weighted averaging", with negative weights |
| measured-value | Koon 2013 (114, 163710), 2014 (116, 133706), Tang 2026 | numbers right, wrong mark | see 8 |
| two-state | Higuchi, Sudbery, Szulc, quant-ph/0209085 | right | Phys. Rev. Lett. 90, 107902 (2003) |
| two-state | Shi, arXiv:2205.13043 | right | Theorem 3: pure wholes, parts of any size |
| two-state | Xin Li, arXiv:1801.00986, Example 3.7 | right | m = 3 gives (4,1,1)/6 and (3,3)/6. "Nothing above both" is our one-line step from it; our word "follows" is right |
| two-state | Cicalese, Gargano, Vaccaro, arXiv:1901.07530 | right | title: "Minimum-Entropy Couplings and their Applications" |
| two-state | "in a few searches we found neither" | right | |
| uneven-hall | Lake Shore manual | not checkable | see 2 |
| uneven-hall | Sample, Bruno, Sample, Sichel 1987 | right | J. Appl. Phys. 61, 1079. "Abstract read" is right |
| uneven-hall | Hu, Parish, Rosenbaum, arXiv:0705.0393 | wrong detail | see 4. Averaging over both field directions and "bent current paths" are in the text. Phys. Rev. B 75, 214203 (2007) |
| uneven-hall | Koon and others 2014 | wrong claim | see 3 |
| three-signs | arXiv:2109.10280 | wrong claim | see 1 |
| three-signs | Álvarez López, Candel, arXiv:1406.1746 | right | "Generic coarse geometry of leaves", Theorem 6.39. The step to our case is ours; critic 1 found it right. Say "with our short step" |
| three-signs | Viro, arXiv:1006.3034 | right, mark missing | the complex tropical hyperfield; add "read in part" |
| three-signs | Bowler, Su, arXiv:2003.03751 | right, mark missing | add "read in part" |
| three-signs | "We found no source ... open pages only" | right | limits are there |

## 3. Records

| File | Source | Verdict | Note |
| --- | --- | --- | --- |
| S-0001 | Basrak 2010, eq. (4) and Theorem 1 | right | Theorem 1 is printed for three rays; the paper says at its end that it extends to any number |
| S-0001 | Agarwal and others 2012 | wrong detail | see 9 |
| S-0001 | Boyer and Moore; Misra and Gries | right | named without place. Boyer and Moore: in "Automated Reasoning" (1991), 105-117. Misra and Gries: not looked up again |
| S-0001 | Keleti, Kolountzakis, arXiv:math/0603415 | right | which sizes are fixed by triple counts: in the list they give |
| S-0001 | Sitton 1996 | right | Furman Univ. Electronic J. Undergrad. Math. 2. The abstract is open and says that a formula is given. The file is behind a robot check, so the formula is still "as quoted" |
| S-0001 | Higuchi 2003; Shi, Theorem 3 | right | |
| S-0001 | the word, "30 November to 2 December 2026" | not checked again | from later pages; the first post was never seen. Say so |
| S-0001 | "annihilation of many species" | right, no source named | our note has Deloubrière, Hilhorst, Täuber, cond-mat/0209471 |
| S-0002 | Klyachko 2004 | right | quant-ph/0409113, Theorem 6.3.1. Add the number |
| S-0002 | Shi; Higuchi; Xin Li | right | |
| S-0002 | two papers of the group of Mazziotti, "only abstracts" | found | see section 5 |
| S-0003 | Neumann 1954 | wrong detail | see 5 |
| S-0003 | arXiv:1910.04589 | right | |
| S-0003 | Bowler, Su, Lemma 3.1 | wrong detail | see 10 |
| S-0004 | Yahaghi, arXiv:2401.00985, Theorem 5.7 | right | part (iii)(d), "Albert". The original: Ann. of Math. 48, 495 (1947), not read |
| S-0004 | Urbanik, Wright 1960, Theorem 1 | right, second hand | Proc. Amer. Math. Soc. 11, 861-866; seen as Theorem 5.9 (ii) in Yahaghi |
| S-0004 | polysign numbers, 2007 | not checkable | read by critic 1 through a page reader. Name the thread or an open text |
| S-0005 | Sridhar and others, PNAS 2021 | right | 118 (50), e2102157118 |
| S-0005 | Strickland, Bernoff, arXiv:2608.27670 | right | uses "all animal track data from Sridhar et al." |
| S-0006 | one hole 2021; open points 2022 | right | |
| S-0006 | De Giorgi, Nash, Moser, Stampacchia | source found | see section 5 |
| S-0006 | Koon 2013, 2014; Tang 2026 | wrong mark | see 8 |
| S-0007 | Lake Shore; Hu and others | see 2 and 4 | |
| S-0008 | Álvarez López, Candel, arXiv:1406.1746 | right | it needs finitely many kinds, whole sizes, free order and limited reach; name them, as the finding does in part |
| S-0008 | "ends of groups ... point 1 is a case of it" | right | here (K), "what is large keeps its kind", is a condition of point 1 |
| S-0009 | Baker and others, arXiv:2607.15375 | right | |
| S-0009 | Wirth, Dreiding, Elem. Math. 64, 160 (2009) | right | "Edge lengths determining tetrahedrons" |
| S-0009 | Euclid XI.20 to 23 | right, from memory | not opened |
| S-0009 | "nowhere in about 25 searches" | right | limits are there |

## 4. Not opened by anybody here

Neumann's London paper; Hopf 1943 and Freudenthal 1931; the full texts of Koon 2013 and 2014, Tang 2026, Sitton 1996, Kemperman 1986; Albert 1947; Urbanik and Wright 1960; van der Pauw 1958. No finding should lean on a detail of these beyond what is written above. A person can open most of them in a browser or a library.

## 5. The two gaps, closed later on 25 December 2026

**Mazziotti (S-0002/record.md, line 33).** Titles and numbers checked in the Crossref register. The abstract of the second was seen there; for the first the register has none. Exact words for the record:

> Two close papers on open systems were read only as abstracts: R. Chakraborty and D. A. Mazziotti, "Sufficient condition for the openness of a many-electron quantum system from the violation of a generalized Pauli exclusion principle", Phys. Rev. A 91, 010101 (2015); and I. Avdic, L. M. Sager-Smith and D. A. Mazziotti, "Open quantum system violates generalized Pauli constraints on quantum device", Commun. Phys. 6, 180 (2023).

The initials are from memory; the family names are from the register. `worker/proofs.md` line 53 already names both rightly; the volume and number 6, 180 can be added.

**Estimates in S-0006/theorem.md, "Rough sigma".** One paper fits better than a textbook, because it treats the no-flux rim itself:

- R. Nittka, J. Differential Equations 251, 860-880 (2011), arXiv:0906.5285 [part: introduction, section 3.1 with the proof; LaTeX of the arXiv version]. Proposition 3.6 (number counted from the LaTeX, not seen in the journal): bounded measurable coefficients, a rim that is Lipschitz, no-flux condition, any dimension N, p > N. Then a solution is Hölder continuous up to the rim, with a bound by its L2 norm plus the L^(p/2) norm of the source. The proof reflects at the rim and uses Theorem 8.24 of Gilbarg and Trudinger, *Elliptic Partial Differential Equations of Second Order* (Springer 2001), inside. That is the "reflection" of our text.
- For us N = 2 and p = 4: the source g is then needed in L2, as in our text.
- **One thing it does not say.** The proposition is written for one fixed operator. That the constant depends on m, M and the disc only, and so is the same for all n, is not in its wording. It follows if one goes through the proof: the reflection depends on the rim only, and the constant of Theorem 8.24 depends on the coefficients only through their bounds [memory; the book was not opened]. The L2 norm of Z is at most a constant of the disc times ||g||/m (Poincaré and energy) [own, two lines, to be attacked].

Exact words for the theorem:

> (Hölder bound up to a no-flux rim for bounded measurable coefficients: Nittka, J. Differential Equations 251, 860 (2011), Proposition 3.6 in arXiv:0906.5285, with N = 2 and p = 4. The proof reflects at the rim and uses Theorem 8.24 of Gilbarg and Trudinger, which goes back to De Giorgi, Nash and Moser. The constant depends on sigma only through m and M; this is read from the proof, not from the statement.)

For the holes the text uses half discs around the contacts. The same proof works there, since it is local.
