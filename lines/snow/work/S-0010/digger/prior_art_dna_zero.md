# Is the zero of the DNA strand kept, or does it just happen? What is in print

25 December 2026, digger. For `../creative/account_or_habit.md`. Marks: [part] = the parts named were read, [abstract], [extract] = a search summary only, [own] = my step, **not attacked**. Two rounds. First: 7 queries. Second: 18 on the subject (12 in Europe PMC, 3 in Crossref, 3 on the web) and 9 by author name. The web search then stopped (usage limit), so the last web query was not run. No data table was opened and no plot was looked at. Two sentences in running text came close to the answer; see "What is in print near the answer".

## Answer

**Not found, also after the deeper search.** I saw nobody who sets the lean of the two arms against their lengths, or who asks whether the shorter arm makes up. The main test on unequal arms is still blind. "Not found" is now fair, not strong: several older works that matter are closed, and I read only their abstracts (Lobry 1996; Tillier and Collins 2000; Necsulea and Lobry 2007), or only their titles (Rocha 1999, 2001 and 2004, Arakawa and Tomita 2007, Mackiewicz and others 2001, Guo and Ning's chapter 2011). A side check inside one of them would have escaped me.

## What is in print near the answer

Whoever locks the plan should **not** open these places before the lock:

- **Two halves of the ring.** "Hidden chromosome symmetry", PLoS One 2009, PMC2712679, figure S4 and table S3: sums of the lean in genes, one half of the ring against the other, 524 bacteria. The caption calls the halves "approximate replichores". So it does not separate habit from account: with equal halves both say the same. But the authors read it as a balance that equal arms alone do not explain. That is close to our "account". It must be cited. I saw the caption with its numbers, not the figure. [part: word search]
- **One arm only.** Arakawa, Suzuki, Tomita, BMC Genomics 10:640 (2009), PMC2804667, introduction: a general sentence on the lean of plasmids that copy one strand the rolling way. It speaks to the extreme case. So **that case is not blind any more**: use it as background, not as a test. [part: word search]

**Added later:** the formula for unequal arms (sum = lean times length difference) follows from Sobottka and Hart, arXiv:1401.3254 (printed 2011). See [who_predicts_zero.md](who_predicts_zero.md).

## Nearest works

| Work | What it has | What it lacks | Read |
| --- | --- | --- | --- |
| SkewDB: Hubert, Sci. Data 9, 92 (2022), PMC8941118 | the lean of each arm (alpha1, alpha2) and the share of the arms (div) for over 30,000 chromosomes and plasmids. One section on unequal leans, one on unequal arms | the text does not compare the two | [part: full text without tables; figures not seen] |
| "Origin, evolution, and maintenance of gene-strand bias in bacteria", Nucleic Acids Res. 2024, PMC11040001 | 2369 genomes, ends found from the lean | **leaves out** every genome whose arms differ by more than 20 percent of the ring, since the ends may be wrong. Just the cases we need | [part: method] |
| Kono, Arakawa, Tomita, BMC Genomics 12:19 (2011), PMC3025954 | end sites (dif) against the turning point of the lean, and against the strength of the lean | strength is one number for the whole ring; nothing on one arm against the other, as far as I read | [part: results, method] |
| "Non-random inversion landscapes ...", Mol. Biol. Evol. 2017, PMC5850607 | quotes for *E. coli*: arms more unequal than 10 percent do harm (Esnault and others 2007) | no lean | [part: word search] |
| Morton and Morton, BMC Genomics 8 (2007), PMC2099444 | nearest in the data. A model puts start and end by the lean itself. Of 326 rings **31 have an arm below 40 percent**; table 2 lists them by name | one shared copying part of the lean for both arms, plus a part that ignores the arms. By my step [own] the second part, in letters between genes, is half the difference between the two arms: so their method could show our effect. The text does not set it against arm length. Suggests that unequal rings are young, or wrongly assembled, or wrongly marked | [part: text around the tables, method, the tables' heads and notes] |
| Kono, Arakawa, Tomita, PLoS One 2012, PMC3317982 | a simulation: which rule for the end of copying gives the lean we see | equal treatment of both arms as far as I read | [part: word search] |
| "Undesigned selection for replication termination ...", J. Mol. Biol. 2014 | experiment in *B. subtilis*: without the stop protein, copying ends exactly opposite the start | no lean | [abstract] |
| Necsulea and Lobry, Mol. Biol. Evol. 2007 | separates the share of copying from the share of genes, all genomes of that time | arms not named in the abstract | [abstract] |
| "Replication rate-information storage trade-off ...", J. Mol. Evol. 2026 | a rival: strong lean makes copying faster, and equal arms follow from speed | no arm against arm in the abstract | [abstract] |
| Sahu and others, arXiv:2502.21125 | a model: the zero follows from arms of equal length | no test on unequal arms in the abstract | [abstract] |
| Gaspard, arXiv:2601.12101 | another model: the zero comes from copying itself, whatever the start | no arms in the abstract | [abstract] |

The two models are real rivals. The first is a habit. The second gives a zero without any arms. Of 16 works listed as citing SkewDB none has a title that points to our question; I read the titles only. In Europe PMC 14 papers have both "unequal arms" (four wordings) and the lean; by their titles most describe single genomes.

## The extreme cases

- **Rings copied one way only.** mBio 2021, PMC7858055: 77 large replicons in the public genomes are predicted to copy one way. But the direction was **read from the shape of the lean**, and checked by experiment only in a few strains. Taking the 77 as a test would go in a circle. Only the few with an experiment count. [part: results, method]
- **Rolling-circle plasmids.** A list of 211 exists (source named in PMC2804667). They are small and full of genes on one strand, so genes explain much. And see above: not blind.
- **Linear chromosomes.** In the five that Morton and Morton had, the start lies near the middle [part]. So these are nearly equal arms and teach little. The work on *Borrelia* plasmids (Genome Res. 2000, PMC310945) gave no open full text by my route: title only.
- **Archaea.** Several starts, and by a 2026 paper (Front. Microbiol., PMC12999951 [abstract]) hardly any lean that belongs to a strand. Leave them out.

## The data

| | SkewDB | End sites found without the lean |
| --- | --- | --- |
| Source | skewdb.org; copy on Dryad, doi 10.5061/dryad.g4f4qrfr6 | BMC Genomics 12:19, additional file 2, table S1 |
| Method | running count of G - C in steps of 4096 letters; a model with four numbers is fitted | pattern models of the 28-letter dif site, trained for each phylum. **578 of 592** genomes with one chromosome; with the others 641 strains, 715 chromosomes |
| Licence | Dryad copy CC0; the paper CC BY 4.0; the website's own terms not seen | paper CC BY; the file itself not checked |
| Size | Dryad: 5.4 GB in the first version, 10.7 GB in the register now. **Above our 50 MB.** The size of the single table results.csv is not stated | **249,344 bytes, an XLS file, openly there** (file header asked, file not opened) |
| Columns | results.csv: alpha1, alpha2, div, shift, error of the fit; the same for other leans; further files: skplot.csv (all steps), genomes.csv, codongc.csv | the paper describes it only as "Complete list of predicted dif sequences". **Whether the place of dnaA or the length of the ring is in it is not stated** |

**Lightest full set, about 1.7 MB a ring:**

1. End: table S1 above, 0.25 MB. A copy lies in the open store of PubMed Central: `https://pmc-oa-opendata.s3.amazonaws.com/PMC3025954.1/1471-2164-12-19-S2.XLS`.
2. Start: the gene dnaA from the NCBI gene list of each genome (lighter way below). For *E. coli* K-12 the packed list (gff) is 0.37 MB, by NCBI's own size note.
3. Letters: the packed sequence, 1.32 MB for *E. coli* K-12.
4. Take step 1 and 2 for all rings first and choose the unequal ones from the marks alone. Load letters only for those. The marks for 578 rings are about 0.2 GB. The letters of 60 rings are about 80 MB [own estimate from *E. coli*]. The gene lists also serve trap 6.

**Only the place of dnaA and the length of the ring: about 1.1 MB for 578 rings.** Tried on one genome, *E. coli* K-12 (NC_000913.3); all three steps answered, no letters loaded.

1. Length, present version, ring or line: E-utilities `esummary`, `db=nuccore`, by accession. 884 bytes a ring. Several accessions can go into one request (known from use, not tried here), so a few requests.
2. From the sequence to its assembly: NCBI Datasets, `/datasets/v2/genome/sequence_accession/<accession with version>/sequence_assemblies`. 34 bytes. Without the version number the answer is empty; step 1 gives the version.
3. Place of dnaA: Datasets, `/datasets/v2/genome/accession/<assembly>/annotation_report?search_text=dnaA`. 988 bytes. For *E. coli*: 3,882,326 to 3,883,729, minus strand; ring 4,641,652.
4. The search also finds other genes that name DnaA (here diaA). Keep only the symbol dnaA or the exact name "chromosomal replication initiator protein DnaA". Fix before the lock what happens with none or with two.
5. Not NCBI Gene: it gives the place too (971 bytes), but has only 2,568 live bacterial entries named dnaA, so gaps are likely.
6. Time: about 1,160 requests. Datasets allows 5 a second without a key, E-utilities 3. At the limit about 4 minutes; one after the other, as tried, 10 to 20 minutes [own estimate].
7. NCBI asks that series of more than 100 requests run at weekends or from 9 pm to 5 am US Eastern time (3 to 11 in the morning in Central Europe).
8. No mail address was demanded, none was sent. NCBI's policy page asks for `email` and `tool` "for distributed software". The longer E-utilities manual sits behind a robot check; I did not go around it, so it is **not read**.
9. Terms: NCBI itself puts no restrictions on use of the sequence data; single submitters may claim rights. It asks to be named as the source.
10. Two cautions. The answers are for the **present** version: if the version number differs from the one in the dif table, drop the ring or find dif again. And dnaA is not the start itself: in *E. coli* it lies about 0.9 percent of the ring away from it.

DoriC (starts) is small too: version 10 is 1.4 MB, 12.1 is 16.6 MB, 14.0 is 98 MB. But its starts come from the running lean (Z-curve) together with gene signs, so it is not independent. It is good only as a check afterwards.

A warning on versions: the 2011 table gives places in the sequence versions of that time. A genome may have been turned or corrected since. Take the exact old version, or look for the 28 letters of dif again in the new one [own].

## Traps for whoever writes the plan

1. **The start of the ring.** In the dif paper the end is found without the lean, but the *start* in its figure comes from the turning point of the lean. Use dnaA. The large list of starts (DoriC) uses the running lean too [part: DoriC 12.0 paper], so it is not independent either.
2. **How wrong are the marks?** The dif paper reports that dif and the turning point of the lean lie within about 3 percent of the ring. So the middle-half rule has much room. SkewDB says that dnaA lies within 5 percent of its own start for over 80 percent of chromosomes. The rest need a rule fixed beforehand.
3. **A second false account [own].** The two copying machines run at about equal speed. With very unequal arms they may meet inside the long arm, not at dif. Then the far part of the long arm is copied the other way round and leans less. This looks like an account. The middle half of the long arm stays clean only if the long arm is at most two thirds of the ring (three quarters of its length must be below half of the ring). Beyond that use a shorter window. **The deeper search makes this trap stronger:** in *B. subtilis* without its stop protein copying ends exactly opposite the start (2014 paper above), wherever the marks lie. In a ring without a stop the two *copied* arms are then always about equal, and dif does not mark their border. Most safe are families with a known stop: relatives of *E. coli* (Tus) and of *B. subtilis* (RTP). Look at them as a group of their own. **Against this (found later):** Hendrickson and Lawrence 2007 (Mol. Microbiol. [abstract]) read from the traces of changes in *E. coli* and *B. subtilis* that copying mostly ended near dif, not at the stops. So where it ends is disputed, and dif may be the better mark after all.
4. **Do not take alpha1 and alpha2 as measured.** They come from one fit together with div. The paper does not say whether the fitted curve must close. If it must, an account is built in. Count the letters afresh.
5. **Few unequal rings.** The paper names about 100 chromosomes with arms of 3 to 1 or more, found by the lean itself; some may be errors. Rings with 60 to 40 are the useful ones. Morton and Morton found 31 of 326, so about 10 percent. Among 578 rings that is perhaps 55, and fewer after counting relatives once [own estimate].
6. **Genes lean too.** Genes sit more on one strand, and they carry their own lean. If a short arm is richer in genes, it leans more for that reason alone. Compare also at the third letters of the code words, or take gene share as a rival [own].
7. **Young unequal rings.** An arm may be short because a piece was turned round or put in lately. The turned piece still has its old lean, with the wrong sign, and pulls the mean of that arm down. If this happens more in one kind of arm, it makes a slope from nothing. Morton and Morton name such cases. Count the lean also step by step and use the median, not only the sum [own].

## What would remain for us

The test of one arm against the other in unequal rings, with marks that do not come from the lean. It is cheap and nature can say no. The number of independent rings is the weak point: compute first, from the marks alone, whether they can tell slope 0 from slope -1. Do not write "first" or "new"; write "not found in 25 queries on the subject and 9 by author", and cite the two works near the answer.
