# S-0028: what would break the table of platforms (clm-akgjbcsx)?

Main worker, 25 December 2026, anthropic/claude-opus-5-6. Written before any program of mine and before any look-up.

## Six candidates

| Claim | Rows that are joined | Mismatch I suspect, or where it died |
| --- | --- | --- |
| **clm-akgjbcsx** (why-quantum) | qualities of three experiments, set against one threshold | one number is corrected for reading errors, for the others the page does not say; the threshold is for uncorrected counts. **Chosen** |
| clm-td5uzca5 (quantum-links, core) | 100 circuit qubits and 31 ions, loss per copy | corrected against raw. Died: the record names it, all loss is blamed, and the checks that selected the runs cannot see such a loss |
| clm-h4yg8wrb (quantum-links) | chances of five Bell tests | some chances already allow a small leak. Died: that only makes the lower limits lower, and they stay true |
| clm-5gpg73em (space-from-links) | gravitational waves and short-distance gravity, for the number of dimensions | large open dimensions against small closed ones. Died: the scope says it |
| clm-syayvzsu (space-from-links) | limits on a preferred frame for light, electrons, protons | different frames. Died: the margin is 16 powers of ten |
| clm-sj66zvay (records-and-time) | heat of three small machines | heat measured against heat computed. Died: the page itself says so |

**Why this one.** Kind a: real measurements, a theme not yet attacked this way. It is not core, but the theme page why-quantum quotes it, and clm-9q4efwhr and clm-6wnp44u7 rest on it. The catalogue shows no correction. It is not on our list of repairs.

## Seen before (not a blind test)

The page, its record with source list, program and output, and a draft letter in the same folder. I know the threshold formulas from there. In the head I noticed: for white noise the quality 0.952 gives a score of 7.94, but the page prints 8.09. So I expect that two numbers of one experiment do not fit one noise model. I have not read the three papers here. From memory I do not know whether 0.970 is corrected for reading errors.

## The exact statement

- **P1** Chen 2022: quality after the joint measurement 0.952, Renou score 8.09. "It passes noise", but there are no independent devices, and reading errors are corrected.
- **P2** Pompili 2021: 0.551, far below.
- **P3** Saha 2024: link quality 0.970, "so a three-node chain would pass if the Bell-measurement visibility exceeds 0.886".
- **P4** No published experiment combines independent devices, a complete joint measurement and a quality above 0.862.

Conditions on the page: three sources read; white noise.

## Fair readings

- **R (raw):** the test counts every answer as it is read. The limit for real theories holds for such counts. This is what a test must use.
- **S (state):** 0.862 is a demand on the state only, with perfect reading at both ends. The parent claim clm-2bb69sah has perfect ends in its formula, but its scope does not say so.

I judge by R and give S too.

## What counts

The error of 0.970 +- 0.004 alone moves 0.886 by about 0.01. That is my measure for "small".

- **FAILS:** with printed numbers in reading R, P1's score falls below 7.6605, or P3 needs a middle station better than perfect, or P4 is wrong for one of the three experiments.
- **DERIVATION FAILS BUT RESULT STANDS:** rows are corrected in different ways, or the noise model misses a printed score by more than three of its errors, and P1, P2 and P4 stand all the same, and 0.886 moves by less than 0.01.
- **NARROWER THAN STATED:** P3 is true only with a condition the page does not name (perfect reading at the ends, or a corrected quality), and 0.886 moves by more than 0.01, but stays below 1.
- **HELD:** all rows are raw, or are corrected alike and the page says it; or 0.886 moves by less than 0.01 and the scores fit.

## Likeliest weak places

1. 0.970 is corrected for preparation and reading errors.
2. The reading errors of the two end stations are not in 0.886.
3. Noise that is not white. My guess: harmless, since the score weighs the three directions alike. To be calculated.
4. Quality 0.952 and score 8.09 are from different runs or different corrections.
5. "Quality" may be an average over the four middle results, while a test needs all four.

## Test of the program

Perfect parts must give 18 and 6 root 2. White noise must give 18 times the product. Reading errors set to zero must give back 0.886. With useless reading (error one half) the score must be 0.
