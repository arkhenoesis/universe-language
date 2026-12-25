**Partly known, and the clean pair of records does not exist in public.** Time symmetry of channel records has been tested since 1985. Nobody I found turns "no arrow" of an open/shut record into a limit on the heat. For a channel with *three* visible levels one paper comes close. By S-0011 such a limit cannot exist without an extra assumption.

25 December 2026, digger, for the proposed S-0012. Marks: [part] = parts named were read, [tool] = read through a web reading tool, [abstract], [extract] = search summary only, [own] = my step, **not attacked**. 24 queries: 12 at Europe PMC, 6 in the DataCite register, 4 at arXiv, 2 on the web. No measured record was opened. Data rows come from descriptions and from our own old records.

## 1. What we have done already

| Records | Source | Size | Tested | Result | Left open |
| --- | --- | --- | --- | --- | --- |
| Glycine receptor, U-0139, clm-h6k5b3ja | example files of the program DCPYPS on GitHub, no licence note | one record at each of 4 concentrations | bracket for the hidden states; eight pairs of time symmetry tests | no arrow. **Largest deviation 2.9 errors, at 100 micromolar**; the limit was three | "not a sign, but not comfortable either". No fuel is known |
| SK potassium channel, U-0145, U-0151, clm-rm9j4wmr, clm-a8mcdktf | Zenodo 10.5281/zenodo.7658934, CC BY 4.0 (by our record; the register did not answer today) | 37 records, 31 with at least 200 openings | one sign of a hidden arrow, by looks at fixed times | none of 31 | half a percent of misread looks would hide a sign of 0.013 nats; the misreading rate is not known |
| **BK potassium channel**, clue K-0287 (**a clue in the old folder; our claim search did not show it**) | Zenodo 10.5281/zenodo.6340407, CC BY 4.0, 1.1 MB | 30 cell membrane records, 216,716 pairs of stays, six voltages; also 26 from mitochondria | D = difference between "open, then shut" and "shut, then open" | **D = -0.0015 +- 0.0029** | about heat: nothing. The mitochondrial records are ten near-copies each, so only about 5,000 to 10,000 stays there count |
| F1 motor, U-0145 (driven) | Zenodo 10.5281/zenodo.5567245, CC0 | see U-0145 | same sign as SK | arrow seen | the driven partner so far, but no channel |

Also there: K-0294 gives the size rule. The error of D is about the square root of 2/N: 0.014 for 10,000 pairs, 0.003 for 217,000. **To see an arrow D at four errors one needs 32/D^2 pairs.** K-0286 says that D = 0 never proves balance. clm-za8wfhar warns that a dead time can *fake* the sign used in U-0145.

**So BK is no longer a blind data set for D.** A new plan on it needs a new measure, fixed before looking.

## 2. Who found an arrow, who found none

| Channel | Drive known? | Arrow? | How much data | Read |
| --- | --- | --- | --- | --- |
| BK (Song, Magleby 1994, doi 10.1016/s0006-3495(94)80458-8) | none known | no significant difference, tables of neighbouring stays both ways | not in the abstract | [abstract]; the file was refused |
| Nicotinic receptor of muscle (Colquhoun, Sakmann 1985); NMDA with NR2A, 2B, 2C (Stern 1992); native NMDA (Gibb, Colquhoun 1992) | none known | none | not stated there | [tool], as cited by Colquhoun and others 2004, PMC1304255 |
| KATP (Choi, Tantama, Licht 2008, doi 10.1021/jp712088v) | **a part of it burns ATP** | **none**; read as "not tightly coupled", "close to equilibrium" | patches with exactly one channel; number not in the abstract | [abstract] |
| TRPM2 (Toth, Iordanov, Csanady 2014, doi 10.1073/pnas.1412449111) | an enzyme part was suspected | equilibrium model fits | not in the abstract | [abstract] |
| **CFTR** (Csanady, Vergani, Gadsby 2010, PMC2824283) | **ATP** | **yes, from the shape of the open bursts alone** (peak). Mutant that cannot burn ATP: none | 1,441 bursts; mutant 530 | [tool] |
| **CFTR mutant R352C with two open levels** (Jih, Sohma, Hwang 2012, PMC3457689) | **ATP** | **yes, by eye**: small level first, then large. With 2.75 mM ATP 720 bursts of the most common kind against 42 of the rarest; I take these as the two directions, the column heads are pictures | 1,176 to 2,185 bursts per setting | [part] text and table 1 |
| **ClC-0** (Richard, Miller 1990, doi 10.1126/science.2156338) | salt gradient | **yes**, grows with the gradient | not in the abstract | [abstract] |
| **ClC-0 again** (Lisal, Maduke 2008, PMC2559860) | **proton gradient**, set by hand | **yes and no**, see below | 11 to 113 loops per setting | [part] text, methods, table 1 |
| NMDA with NR2D (Wyllie 1996); an NMDA mutant (Schneggenburger, Ascher 1997) | ion flow suspected | **yes** between two open levels (35 to 17 pS more often than back) | not stated there | [tool], as cited in PMC1304255 |

**Pattern [own reading]:** apart from CFTR's burst shape, every arrow in this table was seen between *three or more visible levels*. In plain open/shut records with no known fuel I found only "none".

**Best single case: ClC-0.** The channel shows 0, 1 or 2 open pores, so loops can be counted in both directions, J+ and J-. The drive was dialled by acidity and voltage.

| Proton drive (kJ/mol) | Ratio allowed by the drive | Loops counted | Ratio found (95 percent range) |
| --- | --- | --- | --- |
| -6.7 | 15 | 106 : 7 | 15 (7.2 to 32) |
| 0 | 1 | 15 : 8 | 1.9 (0.8 to 4.3) |
| **+4.6** | 0.15 | 9 : 8 | **1.1 (0.4 to 2.8)** |

- At zero proton drive but with a chloride drive of 5.6 kJ/mol the ratio "should" be 9.7. The range excludes that. So the authors exclude chloride as the main source. **This is "silence limits the drive" in print**, for a visible loop.
- At +4.6 kJ/mol a real drive is there and **no arrow is seen**. A real channel, a drive set by hand, a silent record. The law gives only the largest ratio, so this contradicts nothing. But only 17 loops were seen.

**Does anybody say how strong a drive the silence excludes?** For open/shut records: not found. Csanady gives a share of coupled bursts (at least 95 percent), no energy. Colquhoun and others 2004 give no sensitivity. Rothberg and Magleby 2001 and the full Song and Magleby may say something. **These two and Wagner and Timmer 2000 are scans whose files were refused, so I could not check.** The known statement on weakness is Wagner and Timmer: the test loses power when stay times are nearly equal [abstract].

**Missed events:** Lisal and Maduke left out part of their data because missed events made the ratio uncertain. I found no paper that says what a dead time does to an arrow of an open/shut record; one query only.

## 3. Public records

| Set | Object | Drive? | At least 10,000 jumps? | Licence, size |
| --- | --- | --- | --- | --- |
| Zenodo 6340407 | BK, stays in order | none known | **yes**, 217,000 pairs | CC BY 4.0, 1.1 MB; stays below 0.1 ms lost. **Used by us** |
| Zenodo 7658934 | SK, 37 records | none known | not known from our text; many are short | CC BY 4.0. **Used by us** |
| DCPYPS examples | glycine receptor | none known | not checked | no licence note. **Used by us** |
| **Zenodo 10.5281/zenodo.21828244** (2026) | AMPA receptor, single channel, full and partial agonists | none known | not stated, no description | CC BY 4.0, size not stated. **Not used yet** |
| Zenodo 10.5281/zenodo.7817601 | sodium channel Nav1.5, raw records with software | voltage steps, so not at rest | not stated | CC BY 4.0, 521 MB |
| Dryad 10.5061/dryad.x69p8d00j | BK with a drug, mixed source data | none known | not stated | CC0, 88 MB |
| **CFTR, ClC-0, KATP, NMDA NR2D** | **driven or suspected** | **yes** | - | **no public set found** (3 queries here, more in clues K-0115 and K-0118) |

Zenodo refuses our direct access. The owner would have to fetch a file.

**There is no public pair "driven channel beside undriven channel".** The nearest things are printed tables: ClC-0 (8 settings of the proton drive) and CFTR R352C (6 settings). They are small, but they are what we need, and they are already open.

## 4. Is "no arrow, so how much heat can hide?" in print?

**Not found for open/shut records.** Near it:
- Lower bounds on heat from a record are a large field (for example Martinez and others, arXiv:1809.02084). A silent record gives the bound 0.
- Ehrich 2021 (arXiv:2105.08803) finds the *smallest* heat that fits. The *largest* is not asked.
- Nishiyama and Hasegawa 2023 (arXiv:2306.15251) bound heat **from above** by the number of all jumps per time and the largest ratio of rates. Both must be known for the hidden part too [abstract].
- Lisal and Maduke: for a visible loop, see above.

**Why no upper limit can come from the record alone [follows from S-0011].** Split one hidden state into copies and let a loop run through them: same record, any heat. This holds for an endless record too. So a longer record does not help. What a longer record does limit is the *arrow*, not the heat.

## 5. What an honest S-0012 could say

1. "The arrow of this record is below x" is always allowed. For BK: |D| below about 0.007 (two errors).
2. "So the heat is below y" needs an assumption, said aloud. Three candidates:
   - *all hidden states differ in the product of the rates* (statement 0 of S-0011), and by how much. With products only slightly different the limit becomes useless; this can be computed;
   - *one hidden bit*: the exact formula of K-0286 ties D to the loop current times the difference of the products;
   - *the drive goes through visible levels*, as in ClC-0. Then the ratio of loops limits the drive directly.
3. **The table I would want:** for each assumption, how many jumps are needed to exclude 1, 5 and 20 kT per loop. I did not find this in print. It needs no measured data.
4. As a check on nature: use the printed ClC-0 table, not a new download. It has a dialled drive, one setting where the arrow is seen and one where a known drive stays silent.

My advice: the title question has a short answer, "very little without an assumption". The useful part is the price list in point 3. A new test for an arrow in BK or SK would mostly repeat what we have.
