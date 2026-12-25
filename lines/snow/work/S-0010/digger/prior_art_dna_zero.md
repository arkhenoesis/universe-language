# Is the zero of the DNA strand kept, or does it just happen? What is in print

25 December 2026, digger. For `../creative/account_or_habit.md`. Marks: [part] = the parts named were read, [abstract], [extract] = a search summary only, [own] = my step, **not attacked**. About 7 queries (4 on the web, 2 in the full texts of Europe PMC, 1 list of citing works). No data table was opened, no plot was looked at.

## Answer

**Not found.** I saw nobody who sets the lean of the two arms against their lengths, or who asks whether the shorter arm makes up. So I have not seen the answer, and the test is still blind for all of us. "Not found" is weak after 7 queries.

## Nearest works

| Work | What it has | What it lacks | Read |
| --- | --- | --- | --- |
| SkewDB: Hubert, Sci. Data 9, 92 (2022), PMC8941118 | the lean of each arm (alpha1, alpha2) and the share of the arms (div) for over 30,000 chromosomes and plasmids. One section on unequal leans, one on unequal arms | the text does not compare the two | [part: full text without tables; figures not seen] |
| "Origin, evolution, and maintenance of gene-strand bias in bacteria", Nucleic Acids Res. 2024, PMC11040001 | 2369 genomes, ends found from the lean | **leaves out** every genome whose arms differ by more than 20 percent of the ring, since the ends may be wrong. Just the cases we need | [part: method] |
| Kono, Arakawa, Tomita, BMC Genomics 12:19 (2011), PMC3025954 | end sites (dif) against the turning point of the lean, and against the strength of the lean | strength is one number for the whole ring; nothing on one arm against the other, as far as I read | [part: results, method] |
| "Non-random inversion landscapes ...", Mol. Biol. Evol. 2017, PMC5850607 | quotes for *E. coli*: arms more unequal than 10 percent do harm (Esnault and others 2007) | no lean | [part: word search] |
| Sahu and others, arXiv:2502.21125 | a model: the zero follows from arms of equal length | no test on unequal arms in the abstract | [abstract] |
| Gaspard, arXiv:2601.12101 | another model: the zero comes from copying itself, whatever the start | no arms in the abstract | [abstract] |

The two models are real rivals. The first is a habit. The second gives a zero without any arms. Of 16 works listed as citing SkewDB none has a title that points to our question; I read the titles only. In Europe PMC 14 papers have both "unequal arms" (four wordings) and the lean; by their titles most describe single genomes.

## The data

| | SkewDB | End sites found without the lean |
| --- | --- | --- |
| Source | skewdb.org; copy on Dryad, doi 10.5061/dryad.g4f4qrfr6 | BMC Genomics 12:19, additional file 2, table S1 |
| Method | running count of G - C in steps of 4096 letters; a model with four numbers is fitted | pattern models of the 28-letter dif site, trained for each phylum. **578 of 592** genomes with one chromosome; with the others 641 strains, 715 chromosomes |
| Licence | Dryad copy CC0; the paper CC BY 4.0; the website's own terms not seen | paper CC BY; the file itself not checked |
| Size | Dryad: 5.4 GB in the first version, 10.7 GB in the register now. **Above our 50 MB.** The size of the single table results.csv is not stated | not stated |
| Columns | results.csv: alpha1, alpha2, div, shift, error of the fit; the same for other leans; further files: skplot.csv (all steps), genomes.csv, codongc.csv | not checked |

## Traps for whoever writes the plan

1. **The start of the ring.** In the dif paper the end is found without the lean, but the *start* in its figure comes from the turning point of the lean. Use dnaA. The large list of starts (DoriC) uses the lean as one of its signs [extract], so it is not independent either.
2. **How wrong are the marks?** The dif paper reports that dif and the turning point of the lean lie within about 3 percent of the ring. So the middle-half rule has much room. SkewDB says that dnaA lies within 5 percent of its own start for over 80 percent of chromosomes. The rest need a rule fixed beforehand.
3. **A second false account [own].** The two copying machines run at about equal speed. With very unequal arms they may meet inside the long arm, not at dif. Then the far part of the long arm is copied the other way round and leans less. This looks like an account. The middle half of the long arm stays clean only if the long arm is at most two thirds of the ring (three quarters of its length must be below half of the ring). Beyond that use a shorter window.
4. **Do not take alpha1 and alpha2 as measured.** They come from one fit together with div. The paper does not say whether the fitted curve must close. If it must, an account is built in. Count the letters afresh.
5. **Few unequal rings.** The paper names about 100 chromosomes with arms of 3 to 1 or more, found by the lean itself; some may be errors. Rings with 60 to 40 are the useful ones; how many there are I do not know.
6. **Genes lean too.** Genes sit more on one strand, and they carry their own lean. If a short arm is richer in genes, it leans more for that reason alone. Compare also at the third letters of the code words, or take gene share as a rival [own].

## What would remain for us

The whole test. It is cheap and nature can say no. The letters themselves come from public genomes (NCBI); 200 to 500 rings of a few million letters each are about 1 to 2 GB unpacked [own estimate], so also above 50 MB in all: the coordinator must decide on this. Ask one expert or do one deeper search before anybody writes "new": people who study strand bias may have done this as a side check.
