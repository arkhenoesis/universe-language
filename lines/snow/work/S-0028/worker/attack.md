# S-0028: three platforms, one threshold (clm-akgjbcsx)

Main worker, 25 December 2026, anthropic/claude-opus-5-6. Rules: [criteria](criteria.md). Program: [platforms.py](platforms.py), [output](platforms.txt).

## Result

**NARROWER THAN STATED, in one sentence only. The conclusion held.**

| | Page | Found |
| --- | --- | --- |
| P1 Chen | 0.952, score 8.09, "passes noise" | true after correcting reading errors, as the page itself says |
| P2 Pompili | 0.551, far below | held. This number is corrected too; the page does not say so. |
| P3 Saha | 0.970; a chain passes if the middle is better than 0.886 | 0.970 is raw (I had suspected the opposite). But pairs were thrown away **after** reading. If they count, the middle needs about **0.89 to 0.91 or more** |
| P4 | nobody has independent devices, a complete joint measurement and the quality | held |

## The decisive step

1. Needed: product of visibilities above 6 root 6 / 18 = 0.8165. A quality F gives visibility (4F - 1)/3.
2. 0.970 gives 0.96 for each link, so the middle needs 0.8165 / 0.96^2 = 0.886.
3. An ion sometimes falls into a wrong state. The experiment checks this after reading (a "veto") and prints a gain of "at least 1%" in quality. That pairs are dropped, and that 0.970 is with the veto, is my reading: its error list counts wrong states below 0.001.
4. So with all pairs counted the quality is at most about 0.960. Then the middle needs 0.911.
5. Raw links already contain the reading errors of the middle ions, printed as below 0.5 percent each. That lowers 0.911 to 0.893 at best.

The limit holds for all tries. Dropping some after reading needs a fair-sampling assumption, which the page does not name.

**Not shown:** that a chain would fail. The dropped share is not printed. A rule that keeps them as an answer of their own may ask for less; not calculated.

## Two further finds

- **White noise is not needed after the joint measurement.** For any noise the score is 2 root 2 (4F - 1) for Renou and 6 (4F - 1) for Batle, if the settings are exact and F is the mean over the middle results by their frequency (40 random cases). So 0.862 is firmer than its page says.
- **Chen's two numbers do not belong to one state.** 0.952 gives 7.94 +- 0.01, not 8.09: 9.8 errors apart. 8.09 belongs to 0.965. I found no reason in the paper. Both pass.

**Chen's score would sink** with a reading error of 0.8 percent for each of four qubits. The paper prints only what is left after correction (0.34 percent). So for raw counts "passes noise" is open.

**By the letter of my rules** two clauses of "derivation fails" are met too (different corrections; a score missed by 9.8 errors). But no step is wrong. For a gain of just 1 percent 0.886 moves by 0.007 to 0.025; my border was 0.01. So the verdict is mild.

**Printed:** qualities, scores, the 1 percent gain, the reading limits. **Modelled:** equal reading errors on all qubits; dropped pairs count as zero. **Unplanned:** everything on dropped pairs; the 0.8 percent.

## What rests on it

- **clm-9q4efwhr: touched.** It says that announcing links before the settings removes the loss loophole. Not if pairs are dropped after reading.
- clm-2bb69sah: holds; its scope says "no loss", but not "perfect reading".
- Theme page why-quantum: held. clm-6wnp44u7 only names the page (my criteria said "rests"): not reached.

Proposed words: "... would pass if the Bell-measurement visibility exceeds 0.886, with pairs flagged after readout left out; 0.970 is raw, 0.952 and 0.551 are readout-corrected."

## Look-ups (10)

Parts: Saha preprint, Chen third and first version, Pompili. Through a reading tool, not checked by eye: Saha journal version; arXiv 2205.01262 (correction was needed to pass, one raw pass; so the trap is in print). Abstract: 2606.32006. Search summaries: three. Not searched: a published critique of these numbers.

## For the owner

We checked a table that compares three experiments with one pass mark. The mark must be reached with all answers, just as they were read.

Two of the three experiments had first corrected their reading errors. The third had not, but it threw away some pairs after reading them. Our page does not say so.

The conclusion stands: none of the three passes everything. One side remark is too friendly. It says when a chain of ion traps would pass. If the dropped pairs count, the middle station must be a little better than our page says.

This is a small find. The last question also mostly held. By our own rule we should now stop this kind of attack.
